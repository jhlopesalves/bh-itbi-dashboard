"""Number, currency, log-point and calendar display formatters for Portuguese and English."""

from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from bh_itbi.config import SMALL_COMPOSITION_LOG_POINTS, Lang

MONTHS = (
    "jan",
    "fev",
    "mar",
    "abr",
    "mai",
    "jun",
    "jul",
    "ago",
    "set",
    "out",
    "nov",
    "dez",
)
MONTHS_EN = (
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
)
_PT_BR_SEPARATORS = str.maketrans(",.", ".,")
_THOUSAND = 1_000
_MILLION = 1_000_000
_SMALL_COUNTS = {
    4: "quatro",
    5: "cinco",
    7: "sete",
    10: "dez",
}


def number(value: float, decimals: int = 0, lang: Lang = "pt") -> str:
    """Format only the display value; calculations retain unrounded precision."""
    if pd.isna(value) or not np.isfinite(value):
        return "—"
    formatted = f"{value:,.{decimals}f}"
    return formatted.translate(_PT_BR_SEPARATORS) if lang == "pt" else formatted


COMPOSITION_SCALE = 100


def composition_number(value: float, lang: Lang = "pt") -> str:
    """Display signed log × 100, keeping small non-zero values legible."""
    scaled = value * COMPOSITION_SCALE
    precise = 0 < abs(scaled) < SMALL_COMPOSITION_LOG_POINTS
    decimals = 4 if precise else 1
    magnitude = number(abs(scaled), decimals, lang=lang)
    if precise:
        decimal_mark = "," if lang == "pt" else "."
        magnitude = magnitude.rstrip("0").rstrip(decimal_mark)
    sign = "−" if scaled < 0 else "+" if scaled > 0 else ""
    return sign + magnitude


def currency(value: float, lang: Lang = "pt") -> str:
    """Format a nominal or real BRL amount, using an em dash for missing values."""
    return "—" if pd.isna(value) else f"R$ {number(value, lang=lang)}"


def compact_number(value: float, lang: Lang = "pt") -> str:
    """Abbreviate large values in thousands or millions for axis ticks."""
    if value >= _MILLION:
        scaled = number(value / _MILLION, lang=lang)
        return f"{scaled} mi" if lang == "pt" else f"{scaled}M"
    if value >= _THOUSAND:
        scaled = number(value / _THOUSAND, lang=lang)
        return f"{scaled} mil" if lang == "pt" else f"{scaled}k"
    return number(value, lang=lang)


def number_word(value: int) -> str:
    """Spell out the small fixed counts used in prose."""
    return _SMALL_COUNTS.get(value, number(value))


def scaled_currency(value: int, lang: Lang = "pt") -> str:
    """Render whole thousands and millions in prose without abbreviating units."""
    if lang == "en":
        if value >= _MILLION and value % _MILLION == 0:
            return f"R$ {number(value // _MILLION, lang='en')} million"
        return currency(value, lang="en")
    if value == _MILLION:
        return f"R$ {number(value // _MILLION)} milhão"
    if value >= _MILLION and value % _MILLION == 0:
        return f"R$ {number(value // _MILLION)} milhões"
    if value >= _THOUSAND and value % _THOUSAND == 0:
        return f"R$ {number(value // _THOUSAND)} mil"
    return currency(value)


def month_label(value: pd.Timestamp | date | str, lang: Lang = "pt") -> str:
    """Format a timestamp as ``mmm/YYYY`` in Portuguese or ``Mmm YYYY`` in English."""
    timestamp = pd.Timestamp(value)
    if lang == "en":
        return f"{MONTHS_EN[timestamp.month - 1]} {timestamp.year}"
    return f"{MONTHS[timestamp.month - 1]}/{timestamp.year}"


def quarter_label(value: pd.Timestamp | date | str, lang: Lang = "pt") -> str:
    """Format a timestamp as ``Qº tri. YYYY`` in Portuguese or ``QQ YYYY`` in English."""
    timestamp = pd.Timestamp(value)
    if lang == "en":
        return f"Q{timestamp.quarter} {timestamp.year}"
    return f"{timestamp.quarter}º tri. {timestamp.year}"


def age_percent(points: float, decimals: int = 0, lang: Lang = "pt") -> str:
    """Display a log difference as a signed relative change in geometric means."""
    percent = float(np.expm1(points) * 100)
    sign = ""
    if round(percent, decimals):
        sign = "−" if percent < 0 else "+"
    return f"{sign}{number(abs(percent), decimals, lang=lang)}%"
