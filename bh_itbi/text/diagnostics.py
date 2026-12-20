"""User-visible diagnostics copy and bilingual figure text helpers."""

from __future__ import annotations

from collections.abc import Mapping

from bh_itbi import config as cfg
from bh_itbi.config import Lang
from bh_itbi.formatting import (
    age_percent,
    composition_number,
    currency,
    number,
    scaled_currency,
)
from bh_itbi.text.shared import (
    AGE_LABELS,
    age_labels,
    composition_labels,
    period_text,
)
from bh_itbi.text.tables import tr


def tax_base_empty_message(lang: Lang = "pt") -> str:
    """Return the tax-base chart empty-state text."""
    return tr("diagnostics.tax.empty", lang).format(minimum=cfg.TAX_BASE_MINIMUM)


def tax_base_subtitle(lang: Lang = "pt") -> str:
    """Return the tax-base chart subtitle in ``lang``."""
    return tr("diagnostics.tax.subtitle", lang).format(minimum=cfg.TAX_BASE_MINIMUM)


def tax_milestone_labels(lang: Lang = "pt") -> tuple[str, str, str]:
    """Return the statutory milestone labels (kept in Portuguese in both languages)."""
    return (
        tr("diagnostics.tax.milestone.stj", lang),
        tr("diagnostics.tax.milestone.law", lang),
        tr("diagnostics.tax.milestone.decree", lang),
    )


def heaping_empty_message(lang: Lang = "pt") -> str:
    """Return the round-number heaping empty-state text."""
    return tr("diagnostics.heaping.empty", lang).format(
        start_year=cfg.HEAPING_YEARS[0],
        end_year=cfg.HEAPING_YEARS[1],
        min_value=scaled_currency(cfg.HEAPING_MIN_VALUE, lang=lang),
        max_value=scaled_currency(cfg.HEAPING_MAX_VALUE, lang=lang),
    )


def heaping_subtitle(lang: Lang = "pt", *, static: bool = False) -> str:
    """Return the round-number heaping subtitle or static manifest caption."""
    key = "diagnostics.heaping.static_caption" if static else "diagnostics.heaping.subtitle"
    return tr(key, lang).format(
        start_year=cfg.HEAPING_YEARS[0],
        end_year=cfg.HEAPING_YEARS[1],
        min_value=scaled_currency(cfg.HEAPING_MIN_VALUE, lang=lang),
        max_value=scaled_currency(cfg.HEAPING_MAX_VALUE, lang=lang),
        bin_width=scaled_currency(cfg.HEAPING_BIN_WIDTH, lang=lang),
    )


def heaping_round_bins_label(lang: Lang = "pt") -> str:
    """Return the legend label for bins centred on round multiples."""
    return tr("diagnostics.heaping.round_bins", lang).format(
        multiple=scaled_currency(cfg.HEAPING_ROUND_MULTIPLE, lang=lang)
    )


def distance_empty_message(lang: Lang = "pt") -> str:
    """Return the distance chart empty-state text."""
    return tr("diagnostics.distance.empty", lang).format(
        minimum=cfg.DISTANCE_MINIMUM,
        width=number(cfg.DISTANCE_BAND_WIDTH_KM, lang=lang),
    )


def distance_subtitle(lang: Lang = "pt") -> str:
    """Return the distance chart subtitle in ``lang``."""
    return tr("diagnostics.distance.subtitle", lang).format(
        width=number(cfg.DISTANCE_BAND_WIDTH_KM, lang=lang),
        max_km=cfg.DISTANCE_MAX_KM,
        minimum=cfg.DISTANCE_MINIMUM,
    )


def age_empty_message(lang: Lang = "pt") -> str:
    """Return the building-age empty-state text."""
    return tr("diagnostics.age.empty", lang).format(
        start_year=cfg.AGE_YEARS[0],
        end_year=cfg.AGE_YEARS[1],
    )


def age_few_neighbourhoods(lang: Lang = "pt") -> str:
    """Return the message shown when fewer than the minimum neighbourhoods remain."""
    return tr("diagnostics.age.few_neighbourhoods", lang).format(
        minimum=cfg.AGE_MIN_NEIGHBOURHOODS
    )


def age_missing_reference(lang: Lang = "pt") -> str:
    """Return the message shown when the reference age band is too sparse."""
    return tr("diagnostics.age.missing_reference", lang).format(
        minimum=cfg.AGE_MINIMUM,
        reference=age_labels(lang)[cfg.AGE_REFERENCE].lower(),
    )


TAX_BASE_EMPTY_MESSAGE = tax_base_empty_message("pt")
HEAPING_EMPTY_MESSAGE = heaping_empty_message("pt")
DISTANCE_EMPTY_MESSAGE = distance_empty_message("pt")
TAX_SHARE_AXIS_TITLE = tr("diagnostics.tax.y_axis", "pt")
NOMINAL_DECLARED_AXIS_TITLE = tr("diagnostics.heaping.x_axis", "pt")
DISTANCE_AXIS_TITLE = tr("diagnostics.distance.x_axis", "pt")
DIAGNOSTICS_EYEBROW = "DIAGNÓSTICOS DOS REGISTROS"
DIAGNOSTICS_DESCRIPTION = (
    "Os filtros compartilhados aplicam-se a esta seção. "
    "Cada análise declara sua janela temporal e sua amostra."
)
TAX_TITLE = tr("diagnostics.tax.title", "pt")
TAX_SUBTITLE = tax_base_subtitle("pt")
TAX_FOOTNOTE = (
    "A divergência entre valor declarado e base tributária é descritiva; "
    "não demonstra subdeclaração ou evasão. "
    "Linhas verticais: marcos normativos sobre a base de cálculo do ITBI (decisão do STJ "
    "no Tema 1113, início dos efeitos da Lei municipal 11.530/2023 e Decreto 18.735/2024). "
    "A coincidência temporal não estabelece efeito dessas normas sobre a série."
)
TAX_MILESTONE_LABELS = tax_milestone_labels("pt")
TAX_HOVER = tr("diagnostics.tax.hover", "pt")
HEAPING_TITLE = tr("diagnostics.heaping.title", "pt")
HEAPING_SUBTITLE = heaping_subtitle("pt")
HEAPING_OTHER_BINS_LABEL = tr("diagnostics.heaping.other_bins", "pt")
HEAPING_ROUND_BINS_LABEL = heaping_round_bins_label("pt")
HEAPING_EMPTY_CAPTION = "Sem amostra suficiente para este diagnóstico no recorte ativo."
HEAPING_HOVER = tr("diagnostics.heaping.hover", "pt")
AGE_TITLE = tr("diagnostics.age.title", "pt")
FEW_NEIGHBOURHOODS = age_few_neighbourhoods("pt")
UNIDENTIFIED_ADJUSTMENT = tr("diagnostics.age.unidentified", "pt")
MISSING_REFERENCE = age_missing_reference("pt")
AGE_EMPTY_MESSAGE = age_empty_message("pt")
AGE_METHOD = (
    "Regressão do log do valor real/m² com faixa de idade, log da área, bairro e trimestre, "
    f"ajustada nesta amostra. O IC {number(cfg.AGE_CONFIDENCE_LEVEL * 100)}% usa erros "
    "agrupados por bairro. A diferença observada é entre médias geométricas. "
    "A decomposição é uma identidade contábil do modelo ajustado. "
    "Características não observadas (padrão construtivo, lazer, conservação) "
    "não estão controladas. A diferença ajustada não é uma estimativa causal."
)
AGE_ELIGIBILITY_NOTE = (
    f"A fonte reúne imóveis na planta e prontos na faixa «{AGE_LABELS['new']}». "
    "A triagem do índice hedônico mantém registros sem marcação de valor, com valor "
    f"nominal de R$ {number(cfg.PRICE_PER_M2_MIN)} a R$ {number(cfg.PRICE_PER_M2_MAX)}/m², "
    "área construída positiva e dados completos para o modelo. Não há corte por percentil."
)
AGE_OBSERVED_ONLY_NOTE = "A diferença observada é entre médias geométricas."
AGE_REFERENCE_LABEL = tr("diagnostics.age.reference_label", "pt")
AGE_ADJUSTED_LABEL = tr("diagnostics.age.adjusted_label", "pt")
DISTANCE_TITLE = tr("diagnostics.distance.title", "pt")
DISTANCE_SUBTITLE = distance_subtitle("pt")
DISTANCE_FOOTNOTE = (
    "Distância em linha reta a partir dos centroides de face, não tempo de deslocamento. "
    "Os períodos da legenda são intersectados com o filtro de anos."
)
DISTANCE_HOVER = tr("diagnostics.distance.hover", "pt")


def heaping_caption(total: int, share: float) -> str:
    """Footnote for the round-number heaping diagnostic card."""
    if total < cfg.HEAPING_MINIMUM:
        return HEAPING_EMPTY_CAPTION
    multiple = scaled_currency(cfg.HEAPING_ROUND_MULTIPLE)
    return (
        f"{number(total)} registros nesta janela; {number(share * 100, 1)}% em faixas "
        f"centradas em múltiplos de {multiple}. A faixa inclui valores próximos "
        "ao múltiplo; não é a proporção de valores exatamente redondos."
    )


def age_row_tooltip(
    label: str,
    observed_metrics: tuple[float, float, float],
    adjusted_details: tuple[float, float, float, Mapping[str, float]] | None = None,
    lang: Lang = "pt",
) -> list[str]:
    """Build preformatted tooltip lines for one building-age band row."""
    count, geometric_mean, observed = observed_metrics
    lines = [
        label,
        tr("diagnostics.age.tooltip_transactions", lang).format(count=number(count, lang=lang)),
        tr("diagnostics.age.tooltip_mean", lang).format(
            mean=currency(geometric_mean, lang=lang)
        ),
        tr("diagnostics.age.tooltip_observed", lang).format(
            value=age_percent(observed, 1, lang=lang)
        ),
    ]
    if adjusted_details is not None:
        adjusted, lower, upper, contributions = adjusted_details
        ci_pct = number(cfg.AGE_CONFIDENCE_LEVEL * 100, lang=lang)
        comp = composition_labels(lang)
        lines.extend(
            [
                tr("diagnostics.age.tooltip_adjusted", lang).format(
                    value=age_percent(adjusted, 1, lang=lang)
                ),
                tr("diagnostics.age.tooltip_ci", lang).format(
                    percent=ci_pct,
                    lower=age_percent(lower, 1, lang=lang),
                    upper=age_percent(upper, 1, lang=lang),
                ),
                tr("diagnostics.age.tooltip_contribution", lang),
                *(
                    f"{comp[group]}: {composition_number(val, lang=lang)}"
                    for group, val in contributions.items()
                ),
            ]
        )
    return lines


def age_subtitle(
    property_type: str,
    years: tuple[int, int],
    *,
    has_neighbourhoods: bool,
    adjusted: bool,
    lang: Lang = "pt",
) -> str:
    """Describe the intersection with the fixed apartment cohort in plain words."""
    if property_type == "house":
        return tr("diagnostics.age.subtitle_houses", lang)
    start = max(years[0], cfg.AGE_YEARS[0])
    end = min(years[1], cfg.AGE_YEARS[1])
    if start > end:
        return tr("diagnostics.age.subtitle_outside", lang).format(
            start_year=cfg.AGE_YEARS[0],
            end_year=cfg.AGE_YEARS[1],
        )
    pop_key = (
        "diagnostics.age.subtitle_population_filtered"
        if has_neighbourhoods
        else "diagnostics.age.subtitle_population"
    )
    subtitle = tr("diagnostics.age.subtitle_base", lang).format(
        population=tr(pop_key, lang),
        period=period_text(start, end),
        reference=age_labels(lang)[cfg.AGE_REFERENCE].lower(),
    )
    if adjusted:
        subtitle += tr("diagnostics.age.subtitle_adjusted", lang)
    return subtitle


def age_note(
    *,
    adjusted: bool,
    quarter_values: Mapping[str, float],
    unavailable: str | None,
    excluded: Mapping[str, int],
) -> str:
    """Explain the age adjustment and add any selection-specific qualifications."""
    if adjusted:
        sentences = [AGE_METHOD]
        for key, value in quarter_values.items():
            if key != cfg.AGE_REFERENCE and abs(value) < cfg.QUARTER_VISIBILITY:
                sentences.append(
                    f"Trimestre: contribuição desprezível ({composition_number(value)}) "
                    f"na faixa {AGE_LABELS[str(key)]}."
                )
    else:
        sentences = [AGE_OBSERVED_ONLY_NOTE]
        if unavailable:
            sentences.insert(0, unavailable)
    if excluded:
        suppressed = ", ".join(
            f"{AGE_LABELS[key]} (n = {number(n)})" for key, n in excluded.items()
        )
        sentences.append(
            f"Faixas excluídas por terem menos de {cfg.AGE_MINIMUM} transações: {suppressed}."
        )
    return " ".join([*sentences, AGE_ELIGIBILITY_NOTE])
