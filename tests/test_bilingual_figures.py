"""Verify bilingual figure text tables, absence of middle dots and localised figures."""

from __future__ import annotations

import inspect

import pandas as pd
import pytest

from bh_itbi.age import age_premiums
from bh_itbi.audit_figure import index_comparison_svg
from bh_itbi.config import DEFAULT_NEIGHBOURHOODS, LANGS
from bh_itbi.diagnostics import distance_table, heaping_table, tax_base_table
from bh_itbi.figures import (
    age_chart_data,
    age_chart_svg,
    distance_figure,
    distribution_figure,
    heaping_figure,
    hedonic_figure,
    map_figure,
    neighbourhood_comparison_data,
    neighbourhood_comparison_svg,
    neighbourhood_trajectories_figure,
    pattern_figures,
    tax_base_figure,
    temporal_figure,
)
from bh_itbi.filters import Filters
from bh_itbi.formatting import (
    age_percent,
    compact_number,
    composition_number,
    currency,
    month_label,
    number,
    quarter_label,
    scaled_currency,
)
from bh_itbi.overview import map_points, map_reference_scales, neighbourhood_price_distributions
from bh_itbi.text import (
    diagnostics as diag_text,
    models as models_text,
    overview as overview_text,
    shared as shared_text,
)
from bh_itbi.text.tables import FIGURE_TABLES


def test_language_tables_have_matching_non_empty_keys_and_no_middle_dots() -> None:
    pt_table = FIGURE_TABLES["pt"]
    en_table = FIGURE_TABLES["en"]
    assert set(pt_table) == set(en_table)
    assert pt_table
    for lang in LANGS:
        for key, value in FIGURE_TABLES[lang].items():
            assert isinstance(value, str) and value.strip(), (lang, key)
            assert "·" not in value, (lang, key, value)


def _iter_strings(value: object) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [item for item in value.values() if isinstance(item, str)]
    if isinstance(value, tuple):
        return [item for item in value if isinstance(item, str)]
    return []


def test_text_modules_contain_no_middle_dots() -> None:
    for module in (shared_text, overview_text, models_text, diag_text):
        for name, value in vars(module).items():
            if name.startswith("_"):
                continue
            for text in _iter_strings(value):
                assert "·" not in text, (module.__name__, name, text)


def test_formatters_follow_language_conventions() -> None:
    assert number(5000, lang="pt") == "5.000"
    assert number(5000, lang="en") == "5,000"
    assert number(1.5, 1, lang="pt") == "1,5"
    assert number(1.5, 1, lang="en") == "1.5"
    assert currency(5000, lang="pt") == "R$ 5.000"
    assert currency(5000, lang="en") == "R$ 5,000"
    assert scaled_currency(50_000, lang="pt") == "R$ 50 mil"
    assert scaled_currency(50_000, lang="en") == "R$ 50,000"
    assert scaled_currency(1_000_000, lang="pt") == "R$ 1 milhão"
    assert scaled_currency(1_000_000, lang="en") == "R$ 1 million"
    assert compact_number(5000, lang="pt") == "5 mil"
    assert compact_number(5000, lang="en") == "5k"
    assert compact_number(1_000_000, lang="en") == "1M"
    assert month_label("2016-01-15", lang="pt") == "jan/2016"
    assert month_label("2016-01-15", lang="en") == "Jan 2016"
    assert quarter_label("2016-01-15", lang="pt") == "1º tri. 2016"
    assert quarter_label("2016-01-15", lang="en") == "Q1 2016"
    assert composition_number(0.015, lang="pt") == "+1,5"
    assert composition_number(0.015, lang="en") == "+1.5"
    assert age_percent(0.105, 1, lang="en").endswith("%")


@pytest.mark.parametrize(
    "builder",
    [
        map_figure,
        distribution_figure,
        temporal_figure,
        neighbourhood_comparison_data,
        neighbourhood_comparison_svg,
        neighbourhood_trajectories_figure,
        hedonic_figure,
        pattern_figures,
        index_comparison_svg,
        tax_base_figure,
        heaping_figure,
        age_chart_data,
        age_chart_svg,
        distance_figure,
    ],
)
def test_every_figure_builder_defaults_to_portuguese(builder: object) -> None:
    assert callable(builder)
    param = inspect.signature(builder).parameters["lang"]
    assert param.default == "pt"


def test_overview_and_diagnostics_figures_render_both_languages(
    snapshot_frame: pd.DataFrame, snapshot_models: object
) -> None:
    filters = Filters()
    points, _ = map_points(snapshot_frame)
    scales = map_reference_scales(snapshot_frame)
    comparison = snapshot_frame.loc[
        snapshot_frame["neighbourhood"].isin(DEFAULT_NEIGHBOURHOODS)
    ]
    grid, rows = neighbourhood_price_distributions(comparison)
    tax = tax_base_table(snapshot_frame)
    heap = heaping_table(snapshot_frame)
    age = age_premiums(snapshot_frame)
    dist = distance_table(snapshot_frame)

    for lang, expected_sep in (("pt", ",."), ("en", ".,")):
        mfig = map_figure(points, "white-bg", scales, lang=lang)
        dfig = distribution_figure(snapshot_frame, "price_per_m2_brl_real", lang=lang)
        tfig = temporal_figure(snapshot_frame, snapshot_frame, filters, lang=lang)
        ntfig = neighbourhood_trajectories_figure(
            comparison, snapshot_frame, filters, lang=lang
        )
        txfig = tax_base_figure(tax, filters, lang=lang)
        hpfig = heaping_figure(heap, lang=lang)
        dsfig = distance_figure(dist, lang=lang)
        for fig in (mfig, dfig, tfig, ntfig, txfig, hpfig, dsfig):
            assert fig.layout.separators == expected_sep
            assert "·" not in fig.to_json()
        comp = neighbourhood_comparison_data(grid, rows, snapshot_frame, (), lang=lang)
        comp_svg = neighbourhood_comparison_svg(comp, lang=lang)
        assert "·" not in comp_svg
        age_payload = age_chart_data(age, lang=lang)
        age_svg = age_chart_svg(age_payload, lang=lang)
        assert "·" not in age_svg
        if lang == "en":
            assert dfig.layout.xaxis.title.text == "R$ (log scale)"
            assert tfig.layout.yaxis.title.text == "R$/m² (IPCA)"
            assert "city median" in comp_svg
            assert "Decreto 18.735" in txfig.to_json()
            assert "Near multiples of R$ 50,000" in hpfig.data[1].name
            assert (
                "Straight-line distance from Praça Sete (km)" in dsfig.layout.xaxis.title.text
            )


def test_models_and_robustness_figures_render_both_languages(
    snapshot_models: object,
) -> None:
    assert snapshot_models is not None
    hedonic = snapshot_models.hedonic  # type: ignore[attr-defined]
    index_df = pd.DataFrame(
        [
            {
                "quarter": "2016Q1",
                "spec_id": spec,
                "index": 100.0,
                "lower": 98.0,
                "upper": 102.0,
            }
            for spec in ("baseline", "price_floor_1000", "huber_year", "ratio_floor_050")
        ]
        + [
            {
                "quarter": "2025Q4",
                "spec_id": spec,
                "index": val,
                "lower": val - 2,
                "upper": val + 2,
            }
            for spec, val in (
                ("baseline", 110.0),
                ("price_floor_1000", 106.6),
                ("huber_year", 105.4),
                ("ratio_floor_050", 100.7),
            )
        ]
    )
    en_hedonic = hedonic_figure(hedonic, lang="en")
    assert en_hedonic.layout.separators == ".,"
    assert en_hedonic.data[-1].name == "Hedonic index (95% CI)"
    assert "·" not in en_hedonic.to_json()
    for fig in pattern_figures(snapshot_models, lang="en").values():  # type: ignore[arg-type]
        assert fig.layout.separators == ".,"
        assert "Pattern centre" in fig.data[-1].hovertemplate
        assert "·" not in fig.to_json()
    pt_svg = index_comparison_svg(index_df, lang="pt")
    en_svg = index_comparison_svg(index_df, lang="en")
    assert "Piso R$ 1.000/m²: 106,6" in pt_svg
    assert "Floor R$ 1,000/m²: 106.6" in en_svg
    assert "Declarado/base ≥ 0,50: 100,7" in pt_svg
    assert "Declared/base ≥ 0.50: 100.7" in en_svg
