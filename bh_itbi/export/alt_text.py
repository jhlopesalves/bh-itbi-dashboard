"""Alt texts whose every number is computed from the default-state data."""

from __future__ import annotations

from collections.abc import Iterable

import pandas as pd

from bh_itbi import config as cfg
from bh_itbi.audit_figure import comparison_series
from bh_itbi.config import AGE_REFERENCE, DEFAULT_NEIGHBOURHOODS, Lang
from bh_itbi.diagnostics import heaping_summary
from bh_itbi.export.state import ExportState
from bh_itbi.figures import neighbourhood_comparison_data
from bh_itbi.formatting import (
    COMPOSITION_SCALE,
    age_percent,
    composition_number,
    currency,
    month_label,
    number,
    quarter_label,
    scaled_currency,
)
from bh_itbi.models import COMPOSITION_TERMS
from bh_itbi.overview import city_quarterly_table, temporal_table
from bh_itbi.text.diagnostics import tax_milestone_labels
from bh_itbi.text.models import pattern_labels
from bh_itbi.text.shared import age_labels, composition_labels, period_text, type_labels
from bh_itbi.text.tables import tr

_AND = {"pt": " e ", "en": " and "}


def _per_m2(value: float, lang: Lang) -> str:
    return f"{currency(value, lang=lang)}/m²"


def _percent(value: float, lang: Lang) -> str:
    return f"{number(100 * value, 0, lang=lang)}%"


def _join(items: Iterable[str], lang: Lang) -> str:
    """Join with commas and a final conjunction in the language of the text."""
    listed = list(items)
    if len(listed) < 2:  # noqa: PLR2004
        return "".join(listed)
    return ", ".join(listed[:-1]) + _AND[lang] + listed[-1]


def _span(start: int, end: int, lang: Lang) -> str:
    return f"{start} a {end}" if lang == "pt" else f"{start} to {end}"


def _quarter(code: str, lang: Lang) -> str:
    return quarter_label(pd.Period(code, freq="Q").start_time, lang=lang)


def alt_for_map(state: ExportState, lang: Lang) -> str:
    """Describe the point map with its sample size and colour bounds."""
    return tr("alt.map", lang).format(
        shown=number(len(state.overview.points), lang=lang),
        lower=_per_m2(state.scales["price_lower"], lang),
        upper=_per_m2(state.scales["price_upper"], lang),
    )


def alt_for_distribution(state: ExportState, lang: Lang) -> str:
    """Describe the overlaid histograms with their counts and medians."""
    values = state.overview.selected
    values = values.loc[values[state.metric].gt(0), ["property_type", state.metric]]
    series = []
    for kind, label in type_labels(lang).items():
        subset = values.loc[values["property_type"].eq(kind), state.metric]
        series.append(
            tr("alt.distribution.series", lang).format(
                label=label.lower(),
                count=number(len(subset), lang=lang),
                median=_per_m2(float(subset.median()), lang),
            )
        )
    return tr("alt.distribution", lang).format(
        span=_span(state.filters.start_year, state.filters.end_year, lang),
        series=_join(series, lang),
    )


def alt_for_trend(state: ExportState, lang: Lang) -> str:
    """Describe the monthly medians by their range and last value."""
    monthly = temporal_table(state.overview.selected, state.filters)
    series = []
    for kind, label in type_labels(lang).items():
        rows = monthly.loc[monthly["property_type"].eq(kind)].dropna(subset=["median"])
        last = rows.iloc[-1]
        series.append(
            tr("alt.trend.series", lang).format(
                label=label if not series else label.lower(),
                low=_per_m2(float(rows["median"].min()), lang),
                high=_per_m2(float(rows["median"].max()), lang),
                last=_per_m2(float(last["median"]), lang),
                month=month_label(last["month"], lang=lang),
            )
        )
    return tr("alt.trend", lang).format(
        span=_span(state.filters.start_year, state.filters.end_year, lang),
        series="; ".join(series),
    )


def alt_for_neighbourhoods(state: ExportState, lang: Lang) -> str:
    """List the reference neighbourhoods by median against the city median."""
    view = state.overview
    data = neighbourhood_comparison_data(
        view.comparison_grid, view.comparison_rows, view.city, state.filters.neighbourhoods
    )
    series = [
        tr("alt.neighbourhoods.series", lang).format(
            name=row["name"], median=_per_m2(row["quantiles"][2], lang)
        )
        for row in data["rows"]
    ]
    return tr("alt.neighbourhoods", lang).format(
        period=period_text(state.filters.start_year, state.filters.end_year),
        count=number(len(series), lang=lang),
        city=_per_m2(float(data["city_median"] or 0), lang),
        series=_join(series, lang),
    )


def alt_for_trajectories(state: ExportState, lang: Lang) -> str:
    """Give each neighbourhood's range of quarterly medians, and the city's."""
    view = state.overview
    quarterly = temporal_table(view.comparison, state.filters, neighbourhood=True)
    city = city_quarterly_table(view.city, state.filters.city_reference())
    ranges = {
        name.title(): quarterly.loc[quarterly["neighbourhood"].eq(name), "median"]
        for name in DEFAULT_NEIGHBOURHOODS
    }
    ranges[tr("shared.city_name", lang)] = city["median"]
    series = [
        tr("alt.trajectories.series", lang).format(
            name=name,
            low=_per_m2(float(values.min()), lang),
            high=_per_m2(float(values.max()), lang),
        )
        for name, values in ranges.items()
    ]
    names = _join((name.title() for name in DEFAULT_NEIGHBOURHOODS), lang)
    return tr("alt.trajectories", lang).format(
        span=_span(state.filters.start_year, state.filters.end_year, lang),
        names=names,
        series="; ".join(series),
    )


def alt_for_hedonic(state: ExportState, lang: Lang) -> str:
    """Describe the hedonic index against the raw mean and the largest composition term."""
    table = state.models.hedonic
    first, last = table.iloc[0], table.iloc[-1]
    lowest = table.iloc[int(table["hedonic_index"].to_numpy().argmin())]
    group = max(COMPOSITION_TERMS, key=lambda term: abs(float(last[term])))
    return tr("alt.hedonic", lang).format(
        span=_span(first["date"].year, last["date"].year, lang),
        base_quarter=quarter_label(first["date"], lang=lang),
        base_index=cfg.INDEX_BASE,
        ci=number(cfg.HEDONIC_CONFIDENCE_LEVEL * 100, lang=lang),
        minimum=number(float(lowest["hedonic_index"]), 1, lang=lang),
        minimum_quarter=quarter_label(lowest["date"], lang=lang),
        last=number(float(last["hedonic_index"]), 1, lang=lang),
        last_quarter=quarter_label(last["date"], lang=lang),
        raw=number(float(last["raw_geometric_mean"]), 1, lang=lang),
        group=composition_labels(lang)[group].lower(),
        value=composition_number(float(last[group]), lang=lang),
        scale=COMPOSITION_SCALE,
    )


def alt_for_robustness(state: ExportState, lang: Lang) -> str:
    """Give each specification's value in the last quarter."""
    index = state.index
    first, final = str(index["quarter"].min()), str(index["quarter"].max())
    last_rows = dict(
        index.loc[index["quarter"].eq(final), ["spec_id", "index"]].itertuples(index=False)
    )
    series = [
        tr("alt.robustness.series", lang).format(
            label=item.label,
            value=number(float(last_rows[item.spec_id]), 1, lang=lang),
        )
        for item in comparison_series(lang)
    ]
    return tr("alt.robustness", lang).format(
        span=_span(int(first[:4]), int(final[:4]), lang),
        base_quarter=_quarter(first, lang),
        base_index=cfg.INDEX_BASE,
        last_quarter=_quarter(final, lang),
        series="; ".join(series),
        ci=number(cfg.HEDONIC_CONFIDENCE_LEVEL * 100, lang=lang),
    )


def alt_for_patterns(state: ExportState, lang: Lang) -> str:
    """Describe each pattern's size and the path of its centre."""
    metadata = state.models.metadata["patterns"]
    centres = state.models.pattern_centres
    panels = []
    for name, label in pattern_labels(lang).items():
        rows = centres.loc[centres["pattern"].eq(name)].sort_values("period")
        values = rows["index"]
        panels.append(
            tr("alt.patterns.panel", lang).format(
                label=label,
                size=number(metadata["patterns"][name]["size"], lang=lang),
                first=number(float(values.iloc[0]), 1, lang=lang),
                first_period=rows["period"].iloc[0],
                last=number(float(values.iloc[-1]), 1, lang=lang),
                last_period=rows["period"].iloc[-1],
                low=number(float(values.min()), 1, lang=lang),
                high=number(float(values.max()), 1, lang=lang),
            )
        )
    return tr("alt.patterns", lang).format(
        first_period=cfg.PATTERN_PERIODS[0],
        last_period=cfg.PATTERN_PERIODS[-1],
        start_year=cfg.START_YEAR,
        end_year=cfg.END_YEAR,
        base_index=cfg.INDEX_BASE,
        panels=" ".join(panels),
    )


def alt_for_tax_base(state: ExportState, lang: Lang) -> str:
    """Give each property type's range of shares and the last quarter's share."""
    table = state.diagnostics.tax_base
    series = []
    for kind, label in type_labels(lang).items():
        rows = table.loc[table["property_type"].eq(kind)].dropna(subset=["share"])
        last = rows.sort_values("quarter").iloc[-1]
        series.append(
            tr("alt.tax.series", lang).format(
                label=label if not series else label.lower(),
                low=_percent(float(rows["share"].min()), lang),
                high=_percent(float(rows["share"].max()), lang),
                last=_percent(float(last["share"]), lang),
                quarter=quarter_label(last["quarter"], lang=lang),
            )
        )
    return tr("alt.tax", lang).format(
        span=_span(state.filters.start_year, state.filters.end_year, lang),
        milestones=_join(tax_milestone_labels(lang), lang),
        series="; ".join(series),
    )


def alt_for_round_values(state: ExportState, lang: Lang) -> str:
    """Give the window's total, the share in round bins and how much taller they are."""
    table = state.diagnostics.heaping
    total, share = heaping_summary(table)
    rounded = table.loc[table["is_round_bin"], "n"].mean()
    others = table.loc[~table["is_round_bin"], "n"].mean()
    return tr("alt.round_values", lang).format(
        total=number(total, lang=lang),
        min_value=scaled_currency(cfg.HEAPING_MIN_VALUE, lang=lang),
        max_value=scaled_currency(cfg.HEAPING_MAX_VALUE, lang=lang),
        period=period_text(*cfg.HEAPING_YEARS),
        bin_width=scaled_currency(cfg.HEAPING_BIN_WIDTH, lang=lang),
        multiple=scaled_currency(cfg.HEAPING_ROUND_MULTIPLE, lang=lang),
        share=f"{number(100 * share, 1, lang=lang)}%",
        ratio=number(float(rounded / others), 1, lang=lang),
    )


def alt_for_building_age(state: ExportState, lang: Lang) -> str:
    """Give each age band's observed and adjusted difference from the reference band."""
    table = state.diagnostics.age.table
    labels = age_labels(lang)
    series = []
    for key, row in table.iterrows():
        if key == AGE_REFERENCE:
            continue
        values = {
            "label": labels[str(key)],
            "observed": age_percent(float(row["observed"]), lang=lang),
        }
        if "adjusted" in table:
            values["adjusted"] = age_percent(float(row["adjusted"]), lang=lang)
            series.append(tr("alt.building_age.row_adjusted", lang).format(**values))
        else:
            series.append(tr("alt.building_age.row_observed", lang).format(**values))
    return tr("alt.building_age", lang).format(
        period=period_text(*cfg.AGE_YEARS),
        reference=labels[AGE_REFERENCE].lower(),
        series="; ".join(series),
    )


def alt_for_distance(state: ExportState, lang: Lang) -> str:
    """Give the band where each period's median peaks."""
    table = state.diagnostics.distance
    half = cfg.DISTANCE_BAND_WIDTH_KM / 2
    peaks = []
    for period in cfg.DISTANCE_PERIODS:
        rows = table.loc[table["period"].eq(period)].dropna(subset=["median"])
        top = rows.iloc[int(rows["median"].to_numpy().argmax())]
        peaks.append(
            tr("alt.distance.peak", lang).format(
                period=period,
                value=_per_m2(float(top["median"]), lang),
                low=number(float(top["band_km"]) - half, lang=lang),
                high=number(float(top["band_km"]) + half, lang=lang),
            )
        )
    return tr("alt.distance", lang).format(
        width=number(cfg.DISTANCE_BAND_WIDTH_KM, lang=lang),
        max_km=cfg.DISTANCE_MAX_KM,
        periods=_join(cfg.DISTANCE_PERIODS, lang),
        peaks="; ".join(peaks),
    )
