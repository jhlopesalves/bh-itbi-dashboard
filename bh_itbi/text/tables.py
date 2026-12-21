"""Language table lookup uniting Portuguese and English figure strings."""

from __future__ import annotations

from collections.abc import Mapping

from bh_itbi.config import Lang
from bh_itbi.text.en import EN_STRINGS
from bh_itbi.text.pt import PT_STRINGS

FIGURE_TABLES: dict[Lang, Mapping[str, str]] = {
    "pt": PT_STRINGS,
    "en": EN_STRINGS,
}


def tr(key: str, lang: Lang = "pt") -> str:
    """Return the localised string for ``key`` in ``lang``."""
    return FIGURE_TABLES[lang][key]
