"""Plotly histogram of all positive observations on a shared logarithmic axis."""

from itertools import pairwise

import numpy as np
import pandas as pd
import plotly.graph_objects as go

from bh_itbi.config import (
    DISTRIBUTION_BINS,
    DISTRIBUTION_MINIMUM,
    DISTRIBUTION_TICK_LIMIT,
    Lang,
)
from bh_itbi.formatting import compact_number, currency
from bh_itbi.text.overview import distribution_empty_message
from bh_itbi.text.shared import type_labels
from bh_itbi.text.tables import tr
from bh_itbi.theme import TYPE_STYLES, empty_figure, themed


def distribution_figure(frame: pd.DataFrame, column: str, lang: Lang = "pt") -> go.Figure:
    """Shared geometric bins show every positive value without tail trimming."""
    values = frame.loc[frame[column].gt(0), ["property_type", column]]
    if len(values) < DISTRIBUTION_MINIMUM:
        return empty_figure(distribution_empty_message(lang), 330, lang=lang)
    low, high = float(values[column].min()), float(values[column].max())
    if low == high:
        low, high = low * 0.9, high * 1.1
    edges = np.geomspace(low, high, DISTRIBUTION_BINS + 1)
    centres = np.sqrt(edges[:-1] * edges[1:])
    widths = np.diff(edges) * 0.92
    bins = [[currency(a, lang=lang), currency(b, lang=lang)] for a, b in pairwise(edges)]
    fig = go.Figure()
    for property_type, label in type_labels(lang).items():
        subset = values.loc[values["property_type"].eq(property_type), column]
        if subset.empty:
            continue
        counts, _ = np.histogram(subset, bins=edges)
        colour = TYPE_STYLES[property_type]["line"]["color"]
        fig.add_trace(
            go.Bar(
                x=centres,
                y=counts,
                width=widths,
                marker={"color": colour, "line": {"width": 0}},
                opacity=0.75,
                name=label,
                legendgroup=property_type,
                customdata=bins,
                hovertemplate=tr("overview.distribution.hover", lang),
            )
        )
        if len(subset) >= DISTRIBUTION_MINIMUM:
            fig.add_vline(
                x=subset.median(),
                legendgroup=property_type,
                line={"color": colour, "dash": "dot", "width": 1.5},
            )
    themed(fig, height=330, lang=lang)
    fig.update_layout(barmode="overlay", bargap=0, margin={"l": 50, "r": 18, "t": 12})
    ticks = [
        multiplier * 10.0**exponent
        for exponent in range(int(np.floor(np.log10(low))), int(np.ceil(np.log10(high))) + 1)
        for multiplier in (1, 2, 5)
        if low <= multiplier * 10.0**exponent <= high
    ]
    if len(ticks) > DISTRIBUTION_TICK_LIMIT:
        indexes = np.linspace(0, len(ticks) - 1, DISTRIBUTION_TICK_LIMIT, dtype=int)
        ticks = [ticks[i] for i in indexes]
    fig.update_xaxes(
        type="log",
        title_text=tr("overview.distribution.x_axis", lang),
        tickmode="array",
        tickvals=ticks,
        ticktext=[compact_number(tick, lang=lang) for tick in ticks],
    )
    fig.update_yaxes(
        title_text=tr("shared.transactions_axis", lang), rangemode="tozero", tickformat=",.0f"
    )
    return fig
