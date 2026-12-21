"""Describe the exported figures: sections, labels, captions and the manifest."""

from __future__ import annotations

import json
from collections.abc import Callable

from bh_itbi.config import LANGS, REPO_ID, Lang
from bh_itbi.export import alt_text
from bh_itbi.export.state import ExportState
from bh_itbi.text.diagnostics import (
    age_subtitle,
    distance_subtitle,
    heaping_subtitle,
    tax_base_subtitle,
)
from bh_itbi.text.models import (
    hedonic_subtitle,
    patterns_subtitle,
    robustness_caption,
)
from bh_itbi.text.overview import trajectories_subtitle, trend_subtitle
from bh_itbi.text.tables import tr

SCHEMA = 1
SECTIONS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("overview", ("map", "distribution", "monthly_trend", "neighbourhoods", "trajectories")),
    ("models", ("hedonic_index", "robustness", "trajectory_patterns")),
    ("diagnostics", ("tax_base", "round_values", "building_age", "distance")),
)
STEMS = tuple(stem for _, stems in SECTIONS for stem in stems)
TITLE_KEYS: dict[str, str] = {
    "map": "overview.map.title",
    "distribution": "overview.distribution.title",
    "monthly_trend": "overview.trend.title",
    "neighbourhoods": "overview.comparison.title",
    "trajectories": "overview.trajectories.title",
    "hedonic_index": "models.hedonic.title",
    "robustness": "models.robustness.title",
    "trajectory_patterns": "models.patterns.title",
    "tax_base": "diagnostics.tax.title",
    "round_values": "diagnostics.heaping.title",
    "building_age": "diagnostics.age.title",
    "distance": "diagnostics.distance.title",
}
# Every dcc.Graph and custom SVG host in the layout, with the figure that exports it.
LAYOUT_CHART_STEMS: dict[str, str] = {
    "geo-map": "map",
    "distribution-figure": "distribution",
    "trend-figure": "monthly_trend",
    "comparison-plot": "neighbourhoods",
    "neighbourhood-figure": "trajectories",
    "hedonic-figure": "hedonic_index",
    "pattern-figure-falling": "trajectory_patterns",
    "pattern-figure-stable": "trajectory_patterns",
    "pattern-figure-rising": "trajectory_patterns",
    "tax-figure": "tax_base",
    "heaping-figure": "round_values",
    "age-plot": "building_age",
    "distance-figure": "distance",
}
ALT_BUILDERS: dict[str, Callable[[ExportState, Lang], str]] = {
    "map": alt_text.alt_for_map,
    "distribution": alt_text.alt_for_distribution,
    "monthly_trend": alt_text.alt_for_trend,
    "neighbourhoods": alt_text.alt_for_neighbourhoods,
    "trajectories": alt_text.alt_for_trajectories,
    "hedonic_index": alt_text.alt_for_hedonic,
    "robustness": alt_text.alt_for_robustness,
    "trajectory_patterns": alt_text.alt_for_patterns,
    "tax_base": alt_text.alt_for_tax_base,
    "round_values": alt_text.alt_for_round_values,
    "building_age": alt_text.alt_for_building_age,
    "distance": alt_text.alt_for_distance,
}


def neighbourhoods_caption(state: ExportState, lang: Lang) -> str:
    """Use the interval wording when no neighbourhood has a density curve."""
    rows = state.overview.comparison_rows
    interval_only = bool(rows) and not any(row.density is not None for row in rows)
    return tr(
        "overview.comparison.interval_subtitle"
        if interval_only
        else "overview.comparison.subtitle",
        lang,
    )


def patterns_caption(state: ExportState, lang: Lang) -> str:
    """State the pattern population and period minimum from the model metadata."""
    metadata = state.models.metadata["patterns"]
    return patterns_subtitle(metadata["n_neighbourhoods"], metadata["period_minimum"], lang)


def age_caption(state: ExportState, lang: Lang) -> str:
    """Use the dashboard's age subtitle for the default selection."""
    return age_subtitle(
        state.filters.property_type,
        (state.filters.start_year, state.filters.end_year),
        has_neighbourhoods=bool(state.filters.neighbourhoods),
        adjusted="adjusted" in state.diagnostics.age.table,
        lang=lang,
    )


def captions(state: ExportState, lang: Lang) -> dict[str, str]:
    """Return each figure's static caption, without interactive wording."""
    return {
        "map": tr("overview.map.static_caption", lang),
        "distribution": tr("overview.distribution.subtitle", lang),
        "monthly_trend": trend_subtitle(lang),
        "neighbourhoods": neighbourhoods_caption(state, lang),
        "trajectories": trajectories_subtitle(lang),
        "hedonic_index": hedonic_subtitle(lang),
        "robustness": robustness_caption(lang),
        "trajectory_patterns": patterns_caption(state, lang),
        "tax_base": tax_base_subtitle(lang),
        "round_values": heaping_subtitle(lang, static=True),
        "building_age": age_caption(state, lang),
        "distance": distance_subtitle(lang),
    }


def localised(build: Callable[[Lang], str]) -> dict[str, str]:
    """Build one string per language."""
    return {lang: build(lang) for lang in LANGS}


def figure_source(stem: str, lang: Lang) -> str:
    """Credit the transaction records everywhere and the basemap only on the map."""
    source = tr("source.itbi", lang).format(dataset=REPO_ID)
    if stem == "map":
        source += " " + tr("source.basemap", lang)
    return source


def figure_entry(
    stem: str,
    size: tuple[int, int],
    texts: dict[Lang, dict[str, dict[str, str]]],
) -> dict[str, object]:
    """Assemble one manifest figure from its texts and exported pixel size."""
    return {
        "stem": stem,
        "label": localised(lambda lang: tr(f"figure.{stem}.label", lang)),
        "title": localised(lambda lang: tr(TITLE_KEYS[stem], lang)),
        "caption": {lang: texts[lang]["caption"][stem] for lang in LANGS},
        "alt": {lang: texts[lang]["alt"][stem] for lang in LANGS},
        "source": localised(lambda lang: figure_source(stem, lang)),
        "files": {lang: f"{stem}_{lang}.webp" for lang in LANGS},
        "width": size[0],
        "height": size[1],
    }


def build_manifest(state: ExportState, sizes: dict[str, tuple[int, int]]) -> dict[str, object]:
    """Compute every caption and alt text and assemble manifest schema 1."""
    texts: dict[Lang, dict[str, dict[str, str]]] = {
        lang: {
            "caption": captions(state, lang),
            "alt": {stem: build(state, lang) for stem, build in ALT_BUILDERS.items()},
        }
        for lang in LANGS
    }
    sections = [
        {
            "id": section,
            "label": localised(lambda lang, s=section: tr(f"section.{s}", lang)),
            "figures": [figure_entry(stem, sizes[stem], texts) for stem in stems],
        }
        for section, stems in SECTIONS
    ]
    return {
        "schema": SCHEMA,
        "name": localised(lambda lang: tr("manifest.name", lang)),
        "sections": sections,
    }


def manifest_text(manifest: dict[str, object]) -> str:
    """Serialise deterministically, keeping Portuguese letters readable."""
    return json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
