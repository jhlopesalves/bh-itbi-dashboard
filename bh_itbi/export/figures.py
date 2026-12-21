"""Build the SVG of every dashboard figure for one language."""

from __future__ import annotations

from html import escape

import plotly.graph_objects as go

from bh_itbi.audit_figure import index_comparison_svg
from bh_itbi.config import PATTERN_ORDER, Lang
from bh_itbi.export.map_svg import map_svg
from bh_itbi.export.render import SVG_FONT_STACK, plotly_svg
from bh_itbi.export.state import ExportState
from bh_itbi.figures import (
    age_chart_data,
    age_chart_svg,
    distance_figure,
    distribution_figure,
    heaping_figure,
    hedonic_figure,
    neighbourhood_comparison_data,
    neighbourhood_comparison_svg,
    neighbourhood_trajectories_figure,
    pattern_figures,
    tax_base_figure,
    temporal_figure,
)
from bh_itbi.text.models import pattern_counts, pattern_labels
from bh_itbi.theme import INK_SOFT, MUTED, PATTERN_FIGURE_HEIGHT

CARD_WIDTH = 760
PATTERN_PANEL_WIDTH = 352
PATTERN_PANEL_X = (16, 388, 760)
PATTERN_HEADING_Y = 24
PATTERN_COUNTS_Y = 44
PATTERN_PANEL_Y = 56
PATTERN_BOTTOM = 11
PATTERN_CANVAS_WIDTH = 1128


def plotly_figures(state: ExportState, lang: Lang) -> dict[str, go.Figure]:
    """Build the Plotly figures exactly as the dashboard's callbacks do."""
    view, filters = state.overview, state.filters
    return {
        "distribution": distribution_figure(view.selected, state.metric, lang=lang),
        "monthly_trend": temporal_figure(view.selected, view.city, filters, lang=lang),
        "trajectories": neighbourhood_trajectories_figure(
            view.comparison, view.city, filters, lang=lang
        ),
        "hedonic_index": hedonic_figure(state.models.hedonic, lang=lang),
        "tax_base": tax_base_figure(state.diagnostics.tax_base, filters, lang=lang),
        "round_values": heaping_figure(state.diagnostics.heaping, lang=lang),
        "distance": distance_figure(state.diagnostics.distance, lang=lang),
    }


def patterns_svg(state: ExportState, lang: Lang) -> str:
    """Place the three pattern panels side by side under their headings."""
    models = state.models
    figures = pattern_figures(models, lang=lang)
    labels = pattern_labels(lang)
    summaries = models.metadata["patterns"]["patterns"]
    height = PATTERN_PANEL_Y + PATTERN_FIGURE_HEIGHT + PATTERN_BOTTOM
    parts = [f'<rect width="{PATTERN_CANVAS_WIDTH}" height="{height}" fill="#ffffff"/>']
    for name, x in zip(PATTERN_ORDER, PATTERN_PANEL_X, strict=True):
        counts = pattern_counts(summaries[name]["size"], summaries[name]["firm"], lang)
        panel = plotly_svg(figures[name], PATTERN_PANEL_WIDTH)
        parts += [
            f'<text x="{x}" y="{PATTERN_HEADING_Y}" font-size="15" font-weight="bold" '
            f'fill="{INK_SOFT}">{escape(labels[name])}</text>',
            f'<text x="{x}" y="{PATTERN_COUNTS_Y}" font-size="12" fill="{MUTED}">'
            f"{escape(counts)}</text>",
            f'<g transform="translate({x} {PATTERN_PANEL_Y})">{panel}</g>',
        ]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{PATTERN_CANVAS_WIDTH}" '
        f'height="{height}" viewBox="0 0 {PATTERN_CANVAS_WIDTH} {height}" '
        f'font-family="{escape(SVG_FONT_STACK)}">\n' + "\n".join(parts) + "\n</svg>\n"
    )


def figure_svgs(state: ExportState, lang: Lang) -> dict[str, str]:
    """Return every figure's SVG for ``lang``, keyed by manifest stem."""
    view = state.overview
    comparison = neighbourhood_comparison_data(
        view.comparison_grid,
        view.comparison_rows,
        view.city,
        state.filters.neighbourhoods,
        lang,
    )
    svgs = {
        stem: plotly_svg(fig, CARD_WIDTH) for stem, fig in plotly_figures(state, lang).items()
    }
    svgs["map"] = map_svg(view.points, state.scales, lang)
    svgs["neighbourhoods"] = neighbourhood_comparison_svg(comparison, lang=lang)
    svgs["robustness"] = index_comparison_svg(state.index, lang=lang)
    svgs["trajectory_patterns"] = patterns_svg(state, lang)
    svgs["building_age"] = age_chart_svg(age_chart_data(state.diagnostics.age, lang), lang)
    return svgs
