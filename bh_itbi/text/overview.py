"""User-visible overview copy and bilingual figure text helpers."""

from __future__ import annotations

from collections.abc import Sequence

from bh_itbi import config as cfg
from bh_itbi.config import Lang
from bh_itbi.formatting import (
    number,
    number_word,
)
from bh_itbi.text.tables import tr


def distribution_labels(lang: Lang = "pt") -> dict[str, str]:
    """Return localised labels for the distribution measure selector."""
    keys = ("price_per_m2_brl_real", "price_per_m2_brl", "value_declared_brl")
    return {key: tr(f"overview.distribution.metric.{key}", lang) for key in keys}


def temporal_empty_message(lang: Lang = "pt") -> str:
    """Return the monthly trend empty-state text."""
    return tr("overview.trend.empty", lang).format(minimum=cfg.TEMPORAL_MINIMUM)


def distribution_empty_message(lang: Lang = "pt") -> str:
    """Return the distribution empty-state text."""
    return tr("overview.distribution.empty", lang).format(minimum=cfg.DISTRIBUTION_MINIMUM)


def comparison_axis_title(lang: Lang = "pt") -> str:
    """Return the neighbourhood comparison log-scale x-axis caption."""
    return tr("overview.comparison.x_axis", lang).format(ipca_base=cfg.IPCA_BASE_BY_LANG[lang])


def trend_subtitle(lang: Lang = "pt") -> str:
    """Return the monthly trend subtitle in ``lang``."""
    return tr("overview.trend.subtitle", lang).format(minimum=cfg.TEMPORAL_MINIMUM)


def trajectories_subtitle(lang: Lang = "pt") -> str:
    """Return the quarterly neighbourhood trajectories subtitle in ``lang``."""
    return tr("overview.trajectories.subtitle", lang).format(
        quarter_minimum=cfg.NEIGHBOURHOOD_QUARTER_MINIMUM,
        city_minimum=cfg.TEMPORAL_MINIMUM,
    )


def comparison_empty_message(lang: Lang = "pt") -> str:
    """Return the neighbourhood comparison empty-state message."""
    return tr("overview.comparison.empty", lang).format(minimum=cfg.COMPARISON_MINIMUM)


def comparison_summary_suffix(lang: Lang = "pt") -> str:
    """Return the interval-summary count suffix for sparse neighbourhoods."""
    return tr("overview.comparison.summary_suffix", lang).format(minimum=cfg.RIDGE_MINIMUM)


TEMPORAL_HOVER = tr("overview.trend.hover", "pt")
TEMPORAL_REFERENCE_HOVER = tr("overview.trend.reference_hover", "pt")
TRAJECTORIES_HOVER = tr("overview.trajectories.hover", "pt")
CITY_TRAJECTORY_HOVER = tr("overview.trajectories.city_hover", "pt")
MAP_HOVER = tr("overview.map.hover", "pt")
DISTRIBUTION_LABELS: dict[str, str] = distribution_labels("pt")
TEMPORAL_EMPTY_MESSAGE = temporal_empty_message("pt")
MAP_EMPTY_MESSAGE = tr("overview.map.empty", "pt")
DISTRIBUTION_EMPTY_MESSAGE = distribution_empty_message("pt")
MAP_COLORBAR_TITLE = tr("overview.map.colorbar_title", "pt")
LOG_CURRENCY_AXIS_TITLE = tr("overview.distribution.x_axis", "pt")
DISTRIBUTION_HOVER = tr("overview.distribution.hover", "pt")
COMPARISON_AXIS_TITLE = comparison_axis_title("pt")
OVERVIEW_EYEBROW = "RESUMO ESTATÍSTICO DO RECORTE"
KPI_COUNT_LABEL = "Transações elegíveis"
KPI_COUNT_UNIT = "registros no recorte ativo"
KPI_LATEST_LABEL = "Mediana real no último ano"
KPI_REAL_LABEL = "Mediana real por m²"
KPI_REAL_UNIT = f"R$/m², corrigida pelo IPCA de {cfg.IPCA_BASE}"
KPI_COVERAGE_LABEL = "Geolocalização por face"
KPI_COVERAGE_UNIT = "dos registros com centroide de face de quadra"
MAP_TITLE = tr("overview.map.title", "pt")
MAP_SUBTITLE = tr("overview.map.subtitle", "pt")
MAP_STYLE_LABEL = "Fundo do mapa"
MAP_STYLE_OPTIONS: tuple[tuple[str, str], ...] = (
    ("Com ruas", "carto-voyager"),
    ("Sem fundo", "white-bg"),
)
DISTRIBUTION_TITLE = tr("overview.distribution.title", "pt")
DISTRIBUTION_SUBTITLE = tr("overview.distribution.subtitle", "pt")
DISTRIBUTION_METRIC_LABEL = "Medida da distribuição"
DISTRIBUTION_QUARTILE_LABELS: tuple[str, str, str] = ("P25", "Mediana", "P75")
DISTRIBUTION_EMPTY_SUMMARY = "Amostra insuficiente para resumir esta distribuição."
DISTRIBUTION_FOOTNOTE = (
    "Eixo logarítmico; os valores extremos são preservados. "
    f"Linhas pontilhadas: mediana por tipo (mínimo de {cfg.DISTRIBUTION_MINIMUM} observações). "
    "As barras contam transações em faixas de largura crescente."
)
GEOGRAPHY_NOTE_EYEBROW = "LOCALIZAÇÃO GENERALIZADA"
GEOGRAPHY_NOTE_BODY = (
    "Os pontos são centroides de face de quadra, não localizações exatas dos imóveis. "
    "Ao clicar, o filtro usa o bairro informado no registro, "
    "sem inferir seus limites a partir das coordenadas."
)
TREND_TITLE = tr("overview.trend.title", "pt")
TREND_SUBTITLE = trend_subtitle("pt")
TREND_FOOTNOTE = (
    "A faixa representa a dispersão entre transações, não um intervalo de confiança. "
    "Com recorte geográfico, a linha pontilhada mantém a referência municipal "
    "do mesmo tipo e período."
)
COMPARISON_TITLE = tr("overview.comparison.title", "pt")
COMPARISON_SUBTITLE = tr("overview.comparison.subtitle", "pt")
COMPARISON_INTERVAL_SUBTITLE = tr("overview.comparison.interval_subtitle", "pt")
_REFERENCE_NEIGHBOURHOODS = (
    f"{number_word(len(cfg.DEFAULT_NEIGHBOURHOODS))} bairros de referência"
)
TRAJECTORIES_TITLE = tr("overview.trajectories.title", "pt")
TRAJECTORIES_SUBTITLE = trajectories_subtitle("pt")


def kpi_coverage_value(geocoded: int, total: int) -> str:
    """Format the face-geocoded percentage KPI or a dash when empty."""
    return f"{number(100 * geocoded / total, 1)}%" if total else "—"


def kpi_latest_unit(latest_year: int) -> str:
    """Display the selected end year and the real-price reference period."""
    return f"R$/m² ({latest_year}), corrigida pelo IPCA de {cfg.IPCA_BASE}"


def kpi_coverage_note(geocoded: int, total: int) -> str:
    """Format the geocoded record count subtitle."""
    return f"{number(geocoded)} de {number(total)} registros"


def map_caption(shown: int, screened: int) -> str:
    """Describe the trimmed and sampled point count drawn on the map."""
    return (
        f"{number(shown)} pontos de {number(screened)} "
        f"registros entre P{cfg.MAP_LOWER_PERCENTILE} e P{cfg.MAP_UPPER_PERCENTILE} "
        "do valor real por m² do recorte, após exigir localização de face e área positiva. "
        f"As cores usam uma escala fixa para {cfg.START_YEAR}–{cfg.END_YEAR} "
        f"(P{cfg.MAP_LOWER_PERCENTILE}–P{cfg.MAP_UPPER_PERCENTILE} do período completo); "
        "valores fora dela recebem a cor do extremo. "
        f"Amostra de até {number(cfg.MAP_SAMPLE_SIZE)} pontos; "
        "os indicadores usam todo o recorte elegível."
    )


def comparison_caption(
    comparison_names: Sequence[str], *, has_neighbourhood_filter: bool
) -> str:
    """Caption for the quarterly neighbourhood trajectories card."""
    names = ", ".join(name.title() for name in comparison_names)
    scope = (
        "Os bairros selecionados também filtram o mapa e o resumo."
        if has_neighbourhood_filter
        else f"Sem filtro de bairro, exibem-se {_REFERENCE_NEIGHBOURHOODS}."
    )
    return (
        f"Comparação: {names}. {scope} "
        "A referência de Belo Horizonte preserva tipo e período, sem filtro geográfico."
    )


def comparison_note(
    *,
    has_neighbourhood_filter: bool,
    excluded: int,
    missing_ridge_curve: bool,
    show_interval_legend: bool,
) -> str:
    """Footnote for the neighbourhood comparison ridgeline/interval card."""
    note = (
        "A mediana da cidade inclui todos os bairros para o tipo de imóvel "
        "e o período selecionados."
    )
    if not has_neighbourhood_filter:
        note += f" Sem seleção, exibem-se {_REFERENCE_NEIGHBOURHOODS}."
    if excluded == 1:
        note += f" 1 bairro com menos de {cfg.COMPARISON_MINIMUM} transações não exibido."
    elif excluded:
        note += (
            f" {number(excluded)} bairros com menos de "
            f"{cfg.COMPARISON_MINIMUM} transações não exibidos."
        )
    if missing_ridge_curve:
        note += (
            " Curvas indisponíveis na escala comum de densidade são exibidas como intervalos."
        )
    if show_interval_legend:
        note += " Nos resumos, o ponto marca a mediana e a faixa clara cobre P10–P90."
    return note
