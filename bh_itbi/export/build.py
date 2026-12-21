"""Write the WebP figures and the manifest into the output directory."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from bh_itbi.config import LANGS
from bh_itbi.export.figures import figure_svgs
from bh_itbi.export.manifest import STEMS, build_manifest, manifest_text
from bh_itbi.export.render import PIXEL_RATIO, pad_svg, svg_size, write_bytes, write_webp
from bh_itbi.export.state import build_export_state
from bh_itbi.models import PreparedModels

MANIFEST_NAME = "figures.json"


def common_sizes(svgs: dict[str, dict[str, str]]) -> dict[str, tuple[int, int]]:
    """Take the largest logical size of each figure across languages."""
    sizes: dict[str, tuple[int, int]] = {}
    for stem in STEMS:
        found = [svg_size(svgs[lang][stem]) for lang in LANGS]
        sizes[stem] = (max(w for w, _ in found), max(h for _, h in found))
    return sizes


def remove_stale(output: Path, keep: set[str]) -> None:
    """Remove obsolete language variants, leaving unrelated images alone."""
    for path in output.iterdir():
        stale = path.name.endswith(tuple(f"_{lang}.webp" for lang in LANGS))
        if path.is_file() and stale and path.name not in keep:
            path.unlink()


def export_figures(
    frame: pd.DataFrame, models: PreparedModels, index: pd.DataFrame, output: Path
) -> dict[str, object]:
    """Export every figure in both languages with its manifest; return the manifest."""
    state = build_export_state(frame, models, index)
    svgs = {lang: figure_svgs(state, lang) for lang in LANGS}
    sizes = common_sizes(svgs)
    output.mkdir(parents=True, exist_ok=True)
    keep = {MANIFEST_NAME}
    for lang in LANGS:
        for stem in STEMS:
            name = f"{stem}_{lang}.webp"
            write_webp(pad_svg(svgs[lang][stem], sizes[stem]), output / name)
            keep.add(name)
    pixels = {stem: (w * PIXEL_RATIO, h * PIXEL_RATIO) for stem, (w, h) in sizes.items()}
    manifest = build_manifest(state, pixels)
    text = manifest_text(manifest)
    write_bytes(text.encode("utf-8"), output / MANIFEST_NAME)
    remove_stale(output, keep)
    return manifest
