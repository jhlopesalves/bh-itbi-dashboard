"""Default-state data shared by every exported figure, caption and alt text."""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from bh_itbi.filters import Filters
from bh_itbi.models import PreparedModels
from bh_itbi.overview import MapScales, map_reference_scales
from bh_itbi.urls import DEFAULT_METRIC
from bh_itbi.views import (
    DiagnosticsView,
    OverviewView,
    build_diagnostics_view,
    build_overview_view,
)


@dataclass(frozen=True)
class ExportState:
    """The whole city, every year and both property types, as the dashboard opens."""

    filters: Filters
    metric: str
    overview: OverviewView
    diagnostics: DiagnosticsView
    scales: MapScales
    models: PreparedModels
    index: pd.DataFrame


def build_export_state(
    frame: pd.DataFrame, models: PreparedModels, index: pd.DataFrame
) -> ExportState:
    """Compute the default-state views once, in the same way as the callbacks."""
    filters = Filters()
    return ExportState(
        filters=filters,
        metric=DEFAULT_METRIC,
        overview=build_overview_view(frame, filters, DEFAULT_METRIC),
        diagnostics=build_diagnostics_view(frame, filters),
        scales=map_reference_scales(frame),
        models=models,
        index=index,
    )
