"""User-visible models copy and bilingual figure text helpers."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

import pandas as pd

from bh_itbi import config as cfg
from bh_itbi.config import AuditEndpoint, Lang
from bh_itbi.formatting import (
    COMPOSITION_SCALE,
    composition_number,
    number,
    quarter_label,
)
from bh_itbi.text.shared import COMPOSITION_LABELS, composition_labels
from bh_itbi.text.tables import tr


def hedonic_ci_percent(lang: Lang = "pt") -> str:
    """Return the formatted confidence level percentage for the hedonic index."""
    return f"{number(cfg.HEDONIC_CONFIDENCE_LEVEL * 100, lang=lang)}%"


def hedonic_index_trace_name(lang: Lang = "pt") -> str:
    """Return the localised legend label for the hedonic index trace."""
    return tr("models.hedonic.index_trace", lang).format(
        percent=number(cfg.HEDONIC_CONFIDENCE_LEVEL * 100, lang=lang)
    )


def hedonic_subtitle(lang: Lang = "pt") -> str:
    """Return the hedonic index subtitle formatted for ``lang``."""
    base_quarter = quarter_label(f"{cfg.START_YEAR}-01-01", lang=lang)
    return tr("models.hedonic.subtitle", lang).format(
        scale=COMPOSITION_SCALE,
        base_quarter=base_quarter,
        base_index=cfg.INDEX_BASE,
    )


def robustness_caption(lang: Lang = "pt") -> str:
    """Return the robustness comparison caption formatted for ``lang``."""
    base_quarter = quarter_label(f"{cfg.START_YEAR}-01-01", lang=lang)
    return tr("models.robustness.caption", lang).format(
        ci=hedonic_ci_percent(lang),
        base_quarter=base_quarter,
        base_index=cfg.INDEX_BASE,
    )


def pattern_labels(lang: Lang = "pt") -> dict[str, str]:
    """Return localised headings for the three trajectory patterns."""
    return {name: tr(f"models.patterns.{name}", lang) for name in cfg.PATTERN_ORDER}


MODELS_UNAVAILABLE_BANNER = (
    "Os índices ainda não estão disponíveis nesta instalação. "
    "Consulte a preparação descrita no README."
)
MODELS_EYEBROW = f"POPULAÇÕES FIXAS, {cfg.START_YEAR}–{cfg.END_YEAR}"
MODELS_SECTION_TITLE = "Índice hedônico e padrões de trajetória"
MODELS_DESCRIPTION = (
    "Estimativas sobre a amostra fixa descrita em cada análise. "
    "Os filtros do panorama não alteram estes resultados."
)
MODEL_METRIC_OBSERVATIONS = "observações no modelo hedônico"
MODEL_METRIC_NEIGHBOURHOODS = (
    f"bairros com ao menos {cfg.HEDONIC_NEIGHBOURHOOD_MINIMUM} registros"
)
MODEL_METRIC_R2 = "R² (log do valor declarado real por m²)"
HEDONIC_TITLE = tr("models.hedonic.title", "pt")
HEDONIC_SUBTITLE = hedonic_subtitle("pt")
HEDONIC_RAW_TRACE_NAME = tr("models.hedonic.raw_trace", "pt")
HEDONIC_INDEX_LABEL = tr("models.hedonic.index_label", "pt")
_HEDONIC_CI_PERCENT = hedonic_ci_percent("pt")
_HEDONIC_CI = tr("models.hedonic.ci_label", "pt").format(
    percent=number(cfg.HEDONIC_CONFIDENCE_LEVEL * 100)
)
HEDONIC_INDEX_TRACE_NAME = hedonic_index_trace_name("pt")
SENSITIVITY_NOTE_EYEBROW = "SENSIBILIDADE"
PATTERNS_TITLE = tr("models.patterns.title", "pt")
PATTERN_LABELS = pattern_labels("pt")
PATTERN_MEMBERS_SUMMARY = "Bairros deste padrão"
PATTERN_FIRM_LABEL = "Firmes"
PATTERN_BORDERLINE_LABEL = "De fronteira"
PATTERN_MEMBER_HOVER = tr("models.patterns.member_hover", "pt")
PATTERN_CENTRE_HOVER = tr("models.patterns.centre_hover", "pt")
AUDIT_LINK_TEXT = "Consultar a auditoria"
AUDIT_REPORT_URL = f"{cfg.REPOSITORY_URL}/blob/main/docs/robustness/report.md"
_PATTERN_SHARE_LABELS = {
    0.25: "um quarto",
    1 / 3: "um terço",
    0.50: "metade",
    2 / 3: "dois terços",
}
_PATTERN_SHARE_TOLERANCE = 0.05


def hedonic_note(final_contributions: Mapping[str, float]) -> str:
    """Explain the hedonic estimand and include groups without direct labels."""
    note = (
        "Regressão do log do valor declarado real/m² com controles de log da área, "
        "faixa de idade, tipo, bairro e trimestre; erros agrupados por bairro. "
        "A média bruta é a média geométrica da mesma amostra. As faixas são uma "
        "identidade contábil do modelo ajustado: variação do log médio bruto = "
        "variação do índice + Σ β × variação das médias das características. "
        "Mudanças em características não observadas (conservação, andar, acabamento) "
        "não aparecem nas faixas e podem afetar o índice; o índice não é uma estimativa "
        f"causal. A base {cfg.INDEX_BASE} é uma normalização."
    )
    for group, value in final_contributions.items():
        if abs(value) < cfg.COMPOSITION_LABEL_THRESHOLD:
            label = COMPOSITION_LABELS[group]
            note += (
                f" {label}: contribuição desprezível ({composition_number(value)}) "
                "no último trimestre."
            )
    if any(value > 0 for value in final_contributions.values()):
        note += (
            " Faixas acima do índice indicam características cuja mudança de composição "
            "elevou a média bruta."
        )
    return note


def hedonic_hover(groups: Sequence[str], lang: Lang = "pt") -> str:
    """Label the adjusted index, its interval and the composition terms in order."""
    labels = composition_labels(lang)
    ci_label = tr("models.hedonic.ci_label", lang).format(
        percent=number(cfg.HEDONIC_CONFIDENCE_LEVEL * 100, lang=lang)
    )
    header = tr("models.hedonic.hover_header", lang).format(
        index_label=tr("models.hedonic.index_label", lang),
        ci_label=ci_label,
        raw_label=tr("models.hedonic.raw_trace", lang),
    )
    contributions = "".join(
        f"<br>{labels[group]}: %{{customdata[{i}]}}" for i, group in enumerate(groups, start=5)
    )
    return f"{header}{contributions}<extra></extra>"


def sensitivity_note(endpoint: AuditEndpoint) -> str:
    """Format the year-scale Huber endpoint and its interval beside the published index."""
    quarter = quarter_label(pd.Period(endpoint["quarter"], freq="Q").start_time)
    return (
        f"Com estimador robusto (Huber, escala anual), o índice no "
        f"{quarter} é {number(endpoint['robust'], 1)} "
        f"(IC 95%: {number(endpoint['robust_lower'], 1)} a "
        f"{number(endpoint['robust_upper'], 1)}), contra "
        f"{number(endpoint['published'], 1)} no modelo publicado. A diferença está associada "
        "sobretudo a registros com valor declarado muito abaixo da avaliação municipal, "
        "mais frequentes em 2016–2019."
    )


def patterns_subtitle(n_neighbourhoods: int, period_minimum: int, lang: Lang = "pt") -> str:
    """Describe the pattern population, adjustment, period and index base."""
    return tr("models.patterns.subtitle", lang).format(
        neighbourhoods=number(n_neighbourhoods, lang=lang),
        period_minimum=number(period_minimum, lang=lang),
        base_index=cfg.INDEX_BASE,
        start_year=cfg.START_YEAR,
        end_year=cfg.END_YEAR,
    )


def pattern_counts(size: int, firm: int, lang: Lang = "pt") -> str:
    """State the displayed pattern's total, firm and borderline counts."""
    return tr("models.patterns.counts", lang).format(
        size=number(size, lang=lang),
        firm=number(firm, lang=lang),
        borderline=number(size - firm, lang=lang),
    )


def patterns_footnote(
    resampling: tuple[int, float],
    separation_share: float,
    centre_ranges: tuple[Sequence[float], Sequence[float]],
    ari_median: float,
    borderline_share: float,
) -> str:
    """Describe the grouping and its stability from the prepared metadata."""
    nearest = min(_PATTERN_SHARE_LABELS, key=lambda fraction: abs(fraction - borderline_share))
    share = (
        _PATTERN_SHARE_LABELS[nearest]
        if abs(nearest - borderline_share) <= _PATTERN_SHARE_TOLERANCE
        else f"{number(100 * borderline_share)}%"
    )
    draws, firm_share = resampling
    falling, rising = centre_ranges
    reappear = round(10 * separation_share)
    return (
        "Agrupamento por k-médias em três padrões, aplicado à forma das trajetórias "
        "(cada bairro centrado na própria média). Linha forte: centro do padrão; linhas finas: "
        f"bairros que ficam no mesmo padrão em pelo menos {number(100 * firm_share)}% de "
        f"{number(draws)} reamostragens; tracejado cinza: bairros de fronteira. "
        "Cada reamostragem sorteia faces de quadra inteiras, porque vendas do mesmo prédio "
        "ou quarteirão não são independentes. "
        f"Os três padrões reaparecem em {number(reappear)} de cada 10 reamostragens. "
        f"Em 8 de cada 10, o primeiro biênio da queda fica entre {number(falling[0])} e "
        f"{number(falling[1])}, e o último biênio da alta recente, entre {number(rising[0])} e "
        f"{number(rising[1])}; os bairros que compõem a alta recente, porém, variam. "
        f"Cerca de {share} dos bairros ficam entre padrões (concordância mediana entre "
        f"reamostragens: {number(ari_median, 2)}). "
        "O ajuste considera apenas área e faixa de idade; outras diferenças de composição "
        "permanecem. A classificação anterior, em quatro grupos e sem ajuste, "
        "foi substituída após a auditoria de robustez."
    )
