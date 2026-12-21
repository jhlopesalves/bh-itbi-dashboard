"""User-visible copy shared across dashboard views and bilingual figures."""

from __future__ import annotations

from collections.abc import Sequence

from bh_itbi import config as cfg
from bh_itbi.config import Lang
from bh_itbi.text.tables import tr


def type_labels(lang: Lang = "pt") -> dict[str, str]:
    """Return localised labels for residential property types."""
    return {kind: tr(f"shared.type.{kind}", lang) for kind in ("apartment", "house")}


def composition_labels(lang: Lang = "pt") -> dict[str, str]:
    """Return localised labels for hedonic and age composition terms."""
    keys = ("neighbourhood", "area", "age_band", "property_type", "quarter")
    return {key: tr(f"shared.composition.{key}", lang) for key in keys}


def age_labels(lang: Lang = "pt") -> dict[str, str]:
    """Return localised labels for building-age bands."""
    # The source encodes both limits in closed bands and only the lower
    # limit in the open band. The new-building band precedes the first closed one.
    result = {}
    for band in cfg.AGE_BANDS:
        lower, _, upper = band.partition("_")
        if band == "new":
            upper = str(int(cfg.AGE_BANDS[1].split("_")[0]) - 1)
        result[band] = tr(f"shared.age.{band}", lang).format(low=lower, high=upper)
    return result


TYPE_LABELS: dict[str, str] = type_labels("pt")
ALL_TYPES_LABEL = tr("shared.all_types", "pt")
PERIOD_LABEL = "Período"
ALL_NEIGHBOURHOODS_LABEL = "Toda a cidade"
UNKNOWN_NEIGHBOURHOOD_LABEL = tr("shared.unknown_neighbourhood", "pt")
CITY_NAME = tr("shared.city_name", "pt")
CITY_REFERENCE_EXTRA = tr("shared.city_reference", "pt")
TRACE_NAME_EXTRA = "<extra>%{fullData.name}</extra>"
TRANSACTIONS_HOVER = tr("shared.transactions_hover", "pt")
AGE_LABELS: dict[str, str] = age_labels("pt")
COMPOSITION_LABELS: dict[str, str] = composition_labels("pt")
DROPDOWN_LABELS: dict[str, str] = {
    "select_all": "Selecionar todos",
    "deselect_all": "Limpar todos",
    "selected_count": "selecionados",
    "search": "Pesquisar",
    "clear_search": "Limpar pesquisa",
    "clear_selection": "Limpar seleção",
    "no_options_found": "Nenhum resultado",
}
TAB_LABELS: tuple[tuple[str, str], ...] = (
    ("overview", "Panorama"),
    ("diagnostics", "Diagnósticos"),
    ("models", "Índices e trajetórias"),
)
APP_TITLE = tr("manifest.name", "pt")
APP_UPDATE_TITLE = "Atualizando…"
APP_SUBTITLE = "Panorama analítico do mercado residencial a partir dos registros do ITBI."
MEASUREMENT_NOTE = (
    "Valores declarados em registros de ITBI; não representam necessariamente "
    "preços de venda verificados."
)
APP_META_DESCRIPTION = (
    "Panorama analítico do mercado residencial de Belo Horizonte a partir dos registros "
    "do ITBI: distribuição espacial, séries temporais, diagnósticos e índices."
)
APP_SOCIAL_DESCRIPTION = (
    f"Análise espacial e temporal do ITBI em Belo Horizonte ({cfg.START_YEAR}–{cfg.END_YEAR})."
)
APP_OPEN_GRAPH_DESCRIPTION = (
    f"ITBI em Belo Horizonte: análise espacial e temporal ({cfg.START_YEAR}–{cfg.END_YEAR})."
)
APP_SOCIAL_IMAGE_ALT = "Mapa e distribuição dos valores declarados ao ITBI em Belo Horizonte."
SKIP_LINK_TEXT = "Ir para os gráficos"
MASTHEAD_EYEBROW = "BELO HORIZONTE / MG"
MASTHEAD_ABOUT_LINK = "Sobre os dados"
MASTHEAD_META_LABEL = "Base analítica dos registros"
MASTHEAD_PERIOD_DD = f"{cfg.START_YEAR}–{cfg.END_YEAR}"
MASTHEAD_SOURCE_ROWS_DT = "Registros na fonte (todos os anos)"
MASTHEAD_ELIGIBLE_ROWS_DT = "Elegíveis no período"
MASTHEAD_REAL_DT = "Valores reais"
MASTHEAD_REAL_DD = f"IPCA, {cfg.IPCA_BASE}"
PROPERTY_TYPE_LABEL = "Tipo de imóvel"
NEIGHBOURHOODS_LABEL = "Bairros"
RESET_FILTERS_LABEL = "Restaurar filtros"
TABLIST_ARIA_LABEL = "Seções do painel"
FILTER_NOTE_ACTIVE = "Filtros aplicados ao panorama e aos diagnósticos."
FILTER_NOTE_MODELS = (
    f"Índices estimados sobre populações fixas de {cfg.START_YEAR}–{cfg.END_YEAR}; "
    "os filtros não se aplicam a esta seção."
)
LOADING_MESSAGE = tr("shared.loading", "pt")
REAL_PRICE_AXIS_TITLE = tr("shared.real_price_axis", "pt")
TRANSACTIONS_AXIS_TITLE = tr("shared.transactions_axis", "pt")


def period_text(start_year: int, end_year: int) -> str:
    """Format an inclusive year interval or single year."""
    return str(start_year) if start_year == end_year else f"{start_year}–{end_year}"


def scope_text(
    property_type: str, start_year: int, end_year: int, neighbourhoods: Sequence[str]
) -> str:
    """Describe the active property type, year range and neighbourhood selection."""
    label = TYPE_LABELS.get(property_type, ALL_TYPES_LABEL)
    names = ", ".join(n.title() for n in neighbourhoods) or ALL_NEIGHBOURHOODS_LABEL
    return f"{label}, {period_text(start_year, end_year)}: {names}"
