"""Overview tab Plotly figures and neighbourhood comparison ridgeline payload."""

from __future__ import annotations

from collections.abc import Sequence
from math import ceil, floor, log10
from typing import TypedDict

import numpy as np
import pandas as pd
import plotly.graph_objects as go

from bh_itbi.config import (
    BAND_MINIMUM_POINTS,
    LONG_TIME_AXIS_SPAN_YEARS,
    MAP_CENTRE,
    MAP_ZOOM,
    Lang,
)
from bh_itbi.filters import Filters
from bh_itbi.formatting import currency, month_label, number, quarter_label
from bh_itbi.overview import (
    MapScales,
    NeighbourhoodDistribution,
    city_quarterly_table,
    temporal_table,
)
from bh_itbi.stats import trim_log_density
from bh_itbi.text.overview import (
    comparison_axis_title,
    temporal_empty_message,
)
from bh_itbi.text.shared import type_labels
from bh_itbi.text.tables import tr
from bh_itbi.theme import (
    INK,
    MUTED,
    REFERENCE,
    TRANSPARENT,
    TYPE_STYLES,
    composition_tint,
    empty_figure,
    neighbourhood_styles,
    padded_price_range,
    rgba,
    themed,
)


class ComparisonRow(TypedDict):
    """Preformatted quantiles and visible KDE curve points for one neighbourhood."""

    name: str
    colour: str
    outer_fill: str
    iqr_fill: str
    n: int
    quantiles: tuple[float, float, float, float, float]
    prices: list[float]
    density: list[float]


class ComparisonPlot(TypedDict):
    """Browser payload for the neighbourhood comparison SVG chart."""

    rows: list[ComparisonRow]
    city_median: float | None
    axis_title: str


def _band(fig: go.Figure, rows: pd.DataFrame, group: str) -> list[pd.Series]:
    """Draw each contiguous observed band separately; never fill across a gap."""
    valid = rows["p25"].notna() & rows["p75"].notna()
    segments = (~valid).cumsum()
    fill = rgba(TYPE_STYLES[group]["line"]["color"], 0.09)
    bounds: list[pd.Series] = []
    for _, segment in rows.loc[valid].groupby(segments[valid], sort=False):
        if len(segment) < BAND_MINIMUM_POINTS:
            continue
        bounds.extend((segment["p25"], segment["p75"]))
        fig.add_trace(
            go.Scatter(
                x=segment["month"],
                y=segment["p75"],
                mode="lines",
                line={"color": INK, "width": 0},
                showlegend=False,
                hoverinfo="skip",
                legendgroup=group,
            )
        )
        fig.add_trace(
            go.Scatter(
                x=segment["month"],
                y=segment["p25"],
                mode="lines",
                line={"color": INK, "width": 0},
                fill="tonexty",
                fillcolor=fill,
                showlegend=False,
                hoverinfo="skip",
                legendgroup=group,
            )
        )
    return bounds


def _apply_time_axis(
    fig: go.Figure, filters: Filters, plotted: Sequence[pd.Series], lang: Lang = "pt"
) -> None:
    """Configure the shared date x-axis and real-price y-axis for time series."""
    span = filters.end_year - filters.start_year
    fig.update_xaxes(
        dtick="M24" if span >= LONG_TIME_AXIS_SPAN_YEARS else "M12" if span > 0 else "M3",
        tickformat="%Y" if span > 0 else "%b",
        range=[f"{filters.start_year}-01-01", f"{filters.end_year}-12-31"],
    )
    fig.update_yaxes(title_text=tr("shared.real_price_axis", lang))
    values = pd.concat(plotted).dropna()
    if not values.empty:
        fig.update_yaxes(range=padded_price_range(float(values.min()), float(values.max())))


def _monthly_reference_trace(rows: pd.DataFrame, label: str, lang: Lang = "pt") -> go.Scatter:
    """Label each type's city median while preserving its legend and tooltip."""
    return go.Scatter(
        x=rows["month"],
        y=rows["median"],
        name=tr("overview.trend.reference_name", lang).format(label=label),
        mode="lines",
        line=dict(REFERENCE),
        connectgaps=False,
        customdata=[
            [month_label(month, lang=lang), number(n, lang=lang)]
            for month, n in zip(rows["month"], rows["n"], strict=True)
        ],
        hovertemplate=tr("overview.trend.reference_hover", lang),
    )


def _monthly_median_trace(
    rows: pd.DataFrame, kind: str, label: str, lang: Lang = "pt"
) -> go.Scatter:
    """Draw a solid median with January markers that also identify its legend entry."""
    style = TYPE_STYLES[kind]
    colour = style["line"]["color"]
    return go.Scatter(
        x=rows["month"],
        y=rows["median"],
        name=label,
        mode="lines+markers",
        marker={
            "color": [colour if month.month == 1 else TRANSPARENT for month in rows["month"]],
            "size": 5.5,
            "symbol": style["symbol"],
        },
        line=dict(style["line"]),
        connectgaps=False,
        legendgroup=kind,
        customdata=[
            [
                month_label(month, lang=lang),
                number(n, lang=lang),
                currency(p25, lang=lang),
                currency(p75, lang=lang),
            ]
            for month, n, p25, p75 in rows[["month", "n", "p25", "p75"]].itertuples(
                index=False, name=None
            )
        ],
        hovertemplate=tr("overview.trend.hover", lang),
    )


def temporal_figure(
    selected: pd.DataFrame, city: pd.DataFrame, filters: Filters, lang: Lang = "pt"
) -> go.Figure:
    """Keep transaction dispersion distinct from the city-reference median."""
    monthly = temporal_table(selected, filters)
    reference = (
        temporal_table(city, filters.city_reference()) if filters.neighbourhoods else None
    )
    if not monthly["median"].notna().any() and (
        reference is None or not reference["median"].notna().any()
    ):
        return empty_figure(temporal_empty_message(lang), lang=lang)
    fig = go.Figure()
    plotted = [monthly["median"]]
    if reference is not None:
        plotted.append(reference["median"])
    labels = type_labels(lang)
    series = {kind: monthly.loc[monthly["property_type"].eq(kind)] for kind in labels}
    # Paint both bands before the medians so an overlapping fill cannot wash out a line.
    for property_type, rows in series.items():
        plotted.extend(_band(fig, rows, property_type))
    for property_type, label in labels.items():
        rows = series[property_type]
        if rows.empty:
            continue
        fig.add_trace(_monthly_median_trace(rows, property_type, label, lang=lang))
        if reference is not None:
            ref = reference.loc[reference["property_type"] == property_type]
            fig.add_trace(_monthly_reference_trace(ref, label, lang=lang))
    themed(fig, lang=lang)
    _apply_time_axis(fig, filters, plotted, lang=lang)
    return fig


def _map_hover_data(points: pd.DataFrame, lang: Lang = "pt") -> list[list[str]]:
    """Prepare map hovers and preserve the source neighbourhood for clicks."""
    hover_columns = ["neighbourhood", "property_type", "built_area_m2", "transaction_date"]
    labels = type_labels(lang)
    unknown = tr("shared.unknown_neighbourhood", lang)
    return [
        [
            str(name) if pd.notna(name) else "",
            str(name).title() if pd.notna(name) else unknown,
            labels[property_type],
            number(area, 1, lang=lang),
            month_label(date, lang=lang),
        ]
        for name, property_type, area, date in points[hover_columns].itertuples(
            index=False, name=None
        )
    ]


def _map_colourbar_ticks(
    lower: float, upper: float, lang: Lang = "pt"
) -> tuple[list[float], list[str]]:
    """Place open-ended labels around round interior colour-bar ticks."""
    if lower == upper:
        return [lower], [number(lower, lang=lang)]
    step = 10 ** floor(log10(upper - lower))
    interior = [i * step for i in range(floor(lower / step) + 1, ceil(upper / step))]
    return (
        [lower, *interior, upper],
        [
            f"≤ {number(lower, lang=lang)}",
            *(number(tick, lang=lang) for tick in interior),
            f"≥ {number(upper, lang=lang)}",
        ],
    )


def map_figure(
    points: pd.DataFrame, style: str, scales: MapScales, lang: Lang = "pt"
) -> go.Figure:
    """Draw area-scaled circles coloured by real price per m² on fixed scales."""
    if points.empty:
        return empty_figure(tr("overview.map.empty", lang), 540, lang=lang)
    points = points.sort_values("built_area_m2", ascending=False, kind="stable")
    tickvals, ticktext = _map_colourbar_ticks(
        scales["price_lower"], scales["price_upper"], lang=lang
    )
    fig = go.Figure(
        go.Scattermap(
            lat=points["lat"],
            lon=points["lon"],
            mode="markers",
            marker={
                "size": points["built_area_m2"].clip(upper=scales["area_reference"]),
                "sizemode": "area",
                "sizeref": scales["area_reference"] / 8**2,
                "sizemin": 1.85,  # Plotly applies the minimum to the circle radius.
                "opacity": 0.60,
                "color": points["price_per_m2_brl_real"],
                "colorscale": "Viridis",
                "cmin": scales["price_lower"],
                "cmax": scales["price_upper"],
                "showscale": True,
                "colorbar": {
                    "title": {
                        "text": tr("overview.map.colorbar_title", lang),
                        "font": {"size": 10, "color": INK},
                    },
                    "thickness": 8,
                    "len": 0.82,
                    "outlinewidth": 0,
                    "tickmode": "array",
                    "tickvals": tickvals,
                    "ticktext": ticktext,
                    "tickfont": {"size": 10, "color": MUTED},
                    "xpad": 8,
                },
            },
            customdata=_map_hover_data(points, lang=lang),
            showlegend=False,
            hovertemplate=tr("overview.map.hover", lang),
        )
    )
    themed(fig, height=540, lang=lang)
    fig.update_layout(
        showlegend=False,
        map={
            "style": style,
            "center": {"lat": MAP_CENTRE[0], "lon": MAP_CENTRE[1]},
            "zoom": MAP_ZOOM,
        },
        margin={"l": 0, "r": 12, "t": 0, "b": 0},
        uirevision="bh-point-map",
        clickmode="event",
        dragmode="pan",
    )
    return fig


def neighbourhood_comparison_data(
    grid: np.ndarray,
    rows: Sequence[NeighbourhoodDistribution],
    city: pd.DataFrame,
    names: Sequence[str],
    lang: Lang = "pt",
) -> ComparisonPlot:
    """Send only the visible curves and summaries to the browser."""
    styles = neighbourhood_styles(names)
    visible: list[ComparisonRow] = []
    for row in rows:
        if row.density is None:
            prices: list[float] = []
            density: list[float] = []
        else:
            visible_prices, visible_density = trim_log_density(grid, row.density)
            prices = visible_prices.tolist()
            density = visible_density.tolist()
        colour = styles[row.neighbourhood].colour
        visible.append(
            {
                "name": row.neighbourhood.title(),
                "colour": colour,
                "outer_fill": composition_tint(colour, strength=0.34),
                "iqr_fill": composition_tint(colour, strength=0.68),
                "n": row.n,
                "quantiles": row.quantiles,
                "prices": prices,
                "density": density,
            }
        )
    values = city["price_per_m2_brl_real"]
    city_median = values.loc[values.gt(0) & values.lt(np.inf)].median()
    return {
        "rows": visible,
        "city_median": float(city_median) if pd.notna(city_median) else None,
        "axis_title": comparison_axis_title(lang),
    }


def neighbourhood_trajectories_figure(
    rows: pd.DataFrame, city: pd.DataFrame, filters: Filters, lang: Lang = "pt"
) -> go.Figure:
    """Compare source neighbourhoods with a city median pooled from raw records."""
    quarterly = temporal_table(rows, filters, neighbourhood=True)
    fig = go.Figure()
    plotted: list[pd.Series] = []
    for name, style in neighbourhood_styles(filters.neighbourhoods).items():
        subset = quarterly.loc[quarterly["neighbourhood"].eq(name)]
        plotted.append(subset["median"])
        label = name.title()
        fig.add_trace(
            go.Scatter(
                x=subset["quarter"],
                y=subset["median"],
                mode="lines+markers",
                name=label,
                line={"color": style.colour, "dash": style.dash, "width": 2},
                marker={"size": 4},
                connectgaps=False,
                customdata=[
                    [quarter_label(quarter, lang=lang), number(n, lang=lang)]
                    for quarter, n in zip(subset["quarter"], subset["n"], strict=True)
                ],
                hovertemplate=tr("overview.trajectories.hover", lang),
            )
        )
    # Same type and dates, but no geographical restriction. A pooled city median
    # is recomputed from transactions, never by averaging neighbourhood medians.
    ref = city_quarterly_table(city, filters.city_reference())
    plotted.append(ref["median"])
    fig.add_trace(
        go.Scatter(
            x=ref["quarter"],
            y=ref["median"],
            name=tr("shared.city_name", lang),
            mode="lines",
            line=dict(REFERENCE),
            connectgaps=False,
            customdata=[
                [quarter_label(t, lang=lang), number(n, lang=lang)]
                for t, n in zip(ref["quarter"], ref["n"], strict=True)
            ],
            hovertemplate=tr("overview.trajectories.city_hover", lang),
        )
    )
    themed(fig, height=370, lang=lang)
    _apply_time_axis(fig, filters, plotted, lang=lang)
    # Show up to six rows before scrolling, preserving room for the trajectories.
    fig.update_layout(legend={"maxheight": 124})
    return fig
