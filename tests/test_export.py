"""Check the static export: manifest schema, files, completeness and determinism."""

from __future__ import annotations

import json
import re
from collections.abc import Iterator
from pathlib import Path
from xml.etree import ElementTree

import pandas as pd
import pytest
import resvg_py
from dash import dcc
from PIL import Image

from bh_itbi.app import create_app
from bh_itbi.config import LANGS, ROOT
from bh_itbi.export.build import export_figures
from bh_itbi.export.manifest import LAYOUT_CHART_STEMS, SECTIONS, STEMS
from bh_itbi.export.map_svg import load_basemap, load_landmarks, map_svg
from bh_itbi.export.render import FONT_FAMILY, FONT_FILES, svg_size
from bh_itbi.formatting import number
from bh_itbi.overview import map_points, map_reference_scales

WEB = ROOT / "web"
FIGURE_KEYS = ["stem", "label", "title", "caption", "alt", "source", "files", "width", "height"]
TEXT_FIELDS = ("label", "title", "caption", "alt", "source")
SPECS = ("baseline", "price_floor_1000", "huber_year", "ratio_floor_050")
PLACEHOLDER = re.compile(r"[{}]")
UNSPACED_CURRENCY = re.compile(r"R\$\d")


def synthetic_index() -> pd.DataFrame:
    """Four small specifications over the dashboard's forty quarters."""
    quarters = [f"{year}Q{quarter}" for year in range(2016, 2026) for quarter in range(1, 5)]
    rows = [
        {
            "spec_id": spec,
            "quarter": code,
            "index": 100 + (position + 1) * step,
            "lower": 98 + (position + 1) * step,
            "upper": 102 + (position + 1) * step,
        }
        for position, spec in enumerate(SPECS)
        for step, code in ((0.1 * k, quarters[k]) for k in range(len(quarters)))
    ]
    return pd.DataFrame(rows)


def strings(value: object) -> Iterator[str]:
    """Yield every string in a nested manifest."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


def check_schema(manifest: dict) -> None:
    """Assert the exact shape of schema 1."""
    assert list(manifest) == ["schema", "name", "sections"]
    assert type(manifest["schema"]) is int and manifest["schema"] == 1
    assert manifest["name"] == dict.fromkeys(
        LANGS, "Painel do Mercado Residencial de Belo Horizonte"
    )
    assert SECTIONS == (
        (
            "overview",
            ("map", "distribution", "monthly_trend", "neighbourhoods", "trajectories"),
        ),
        ("models", ("hedonic_index", "robustness", "trajectory_patterns")),
        ("diagnostics", ("tax_base", "round_values", "building_age", "distance")),
    )
    assert list(manifest["name"]) == list(LANGS)
    assert [section["id"] for section in manifest["sections"]] == [s for s, _ in SECTIONS]
    for section, (_, stems) in zip(manifest["sections"], SECTIONS, strict=True):
        assert list(section) == ["id", "label", "figures"]
        assert list(section["label"]) == list(LANGS)
        assert all(isinstance(value, str) for value in section["label"].values())
        assert [figure["stem"] for figure in section["figures"]] == list(stems)
        for figure in section["figures"]:
            assert list(figure) == FIGURE_KEYS
            for field in TEXT_FIELDS:
                assert list(figure[field]) == list(LANGS)
                assert all(
                    isinstance(value, str) and value.strip() for value in figure[field].values()
                )
            for source in figure["source"].values():
                assert "Prefeitura de Belo Horizonte" in source
                assert "pracadata/brazil-itbi" in source
                is_map = figure["stem"] == "map"
                assert ("BHMap" in source) == is_map
                assert ("Prodabel" in source) == is_map
                assert source.count("CC BY 4.0") == (2 if is_map else 1)
            assert figure["files"] == {lang: f"{figure['stem']}_{lang}.webp" for lang in LANGS}
            for dimension in ("width", "height"):
                assert type(figure[dimension]) is int and figure[dimension] > 0


def check_files(manifest: dict, directory: Path) -> None:
    """Assert every file exists in both languages at the stated size."""
    expected = {"figures.json"}
    for section in manifest["sections"]:
        for figure in section["figures"]:
            for name in figure["files"].values():
                expected.add(name)
                with Image.open(directory / name) as image:
                    image.load()
                    assert image.format == "WEBP"
                    assert (directory / name).read_bytes()[12:16] == b"VP8L"
                    assert image.size == (figure["width"], figure["height"]), name
    assert {path.name for path in directory.iterdir()} == expected


def check_texts(manifest: dict) -> None:
    """Assert no empty text, middle dot or unformatted placeholder."""
    for text in strings(manifest):
        assert text.strip()
        assert "·" not in text, text
        assert not PLACEHOLDER.search(text), text
        assert not UNSPACED_CURRENCY.search(text), text


@pytest.fixture(scope="module")
def exports(snapshot_frame, snapshot_models, tmp_path_factory):
    """Export the snapshot data twice into separate directories."""
    first = tmp_path_factory.mktemp("export_a")
    second = tmp_path_factory.mktemp("export_b")
    (second / "stale_en.webp").write_bytes(b"old")
    index = synthetic_index()
    rasterise = resvg_py.svg_to_bytes
    sizes = []

    def checked_render(**options):
        assert options["skip_system_fonts"] is True
        assert options["font_files"] == FONT_FILES
        assert options["font_family"] == FONT_FAMILY == "Liberation Sans"
        assert options["zoom"] == 2
        sizes.append(tuple(2 * n for n in svg_size(options["svg_string"])))
        return rasterise(**options)

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(resvg_py, "svg_to_bytes", checked_render)
        manifest = export_figures(snapshot_frame, snapshot_models, index, first)
    assert sizes == [
        (figure["width"], figure["height"])
        for _ in LANGS
        for section in manifest["sections"]
        for figure in section["figures"]
    ]
    export_figures(snapshot_frame, snapshot_models, index, second)
    return first, second


def test_committed_manifest_matches_schema_1() -> None:
    check_schema(json.loads((WEB / "figures.json").read_text(encoding="utf-8")))


def test_committed_files_exist_in_both_languages_at_the_stated_size() -> None:
    manifest = json.loads((WEB / "figures.json").read_text(encoding="utf-8"))
    check_files(manifest, WEB)


def test_committed_manifest_text_is_clean() -> None:
    check_texts(json.loads((WEB / "figures.json").read_text(encoding="utf-8")))


def layout_charts(snapshot_frame, snapshot_models) -> set[str]:
    """Collect every graph and custom SVG host that the layout contains."""
    layout = create_app(frame=snapshot_frame, models=snapshot_models).layout
    found: set[str] = set()
    for component in layout._traverse():
        identifier = getattr(component, "id", None)
        if isinstance(component, dcc.Graph) or str(identifier).endswith("-plot"):
            found.add(str(identifier))
    return found


def test_every_chart_in_the_layout_is_exported(snapshot_frame, snapshot_models) -> None:
    manifest = json.loads((WEB / "figures.json").read_text(encoding="utf-8"))
    listed = {f["stem"] for section in manifest["sections"] for f in section["figures"]}
    found = layout_charts(snapshot_frame, snapshot_models)
    assert found == set(LAYOUT_CHART_STEMS)
    assert {LAYOUT_CHART_STEMS[identifier] for identifier in found} <= listed
    assert listed == set(STEMS)


def test_export_writes_schema_files_and_clean_text(exports) -> None:
    manifest = json.loads((exports[0] / "figures.json").read_text(encoding="utf-8"))
    check_schema(manifest)
    check_files(manifest, exports[0])
    check_texts(manifest)


def test_export_removes_stale_files_and_repeats_exactly(exports) -> None:
    first, second = exports
    assert not (second / "stale_en.webp").exists()
    assert (first / "figures.json").read_bytes() == (second / "figures.json").read_bytes()
    for path in sorted(first.glob("*.webp")):
        assert path.read_bytes() == (second / path.name).read_bytes(), path.name


def test_alt_text_numbers_come_from_the_data(exports, snapshot_frame) -> None:
    manifest = json.loads((exports[0] / "figures.json").read_text(encoding="utf-8"))
    alt = {
        figure["stem"]: figure["alt"]
        for section in manifest["sections"]
        for figure in section["figures"]
    }
    positive = snapshot_frame["price_per_m2_brl_real"].gt(0)
    apartments = int((positive & snapshot_frame["property_type"].eq("apartment")).sum())
    assert number(apartments, lang="en") in alt["distribution"]["en"]
    assert number(apartments, lang="pt") in alt["distribution"]["pt"]
    baseline = synthetic_index().query("spec_id == 'baseline'")["index"].iloc[-1]
    assert number(baseline, 1, lang="en") in alt["robustness"]["en"]
    assert number(baseline, 1, lang="pt") in alt["robustness"]["pt"]


def test_offline_map_includes_roads_lake_and_local_names(snapshot_frame) -> None:
    boundaries = load_basemap()
    assert len(boundaries["exterior"]) == 1
    assert len(boundaries["interior"]) == 1303
    landmarks = load_landmarks()
    assert len(landmarks["roads"]) == 1663
    assert len(landmarks["lake"]) == 1
    assert len(landmarks["labels"]) == 10
    points, _ = map_points(snapshot_frame)
    scales = map_reference_scales(snapshot_frame)
    for lang in LANGS:
        svg = ElementTree.fromstring(map_svg(points, scales, lang))
        assert not svg.findall(".//{*}image")
        assert len(svg.findall(".//{*}circle")) == len(points)
        assert landmarks["labels"].keys() <= {node.text for node in svg.findall(".//{*}text")}
        paths = svg.findall(".//{*}path")
        assert any(path.get("fill") == "#b5dbe8" for path in paths)
        roads = next(path for path in paths if path.get("stroke") == "#c5ac84")
        assert roads.attrib["d"].count("M") == len(landmarks["roads"])
