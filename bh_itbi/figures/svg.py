"""Standalone SVG renderers for the neighbourhood comparison and building-age cards."""

from __future__ import annotations

import math
from collections.abc import Mapping, Sequence
from html import escape

from bh_itbi.config import AGE_CONFIDENCE_LEVEL, RIDGE_MINIMUM, Lang
from bh_itbi.figures.diagnostics import AgeChart, AgeChartRow
from bh_itbi.figures.overview import ComparisonPlot, ComparisonRow
from bh_itbi.formatting import number
from bh_itbi.text.overview import comparison_empty_message, comparison_summary_suffix
from bh_itbi.text.tables import tr
from bh_itbi.theme import INK, INK_SOFT, MUTED, REFERENCE, TEAL

_SVG_BG = "#ffffff"
_RULE_FAINT = "#e7e7e5"
_SVG_FONT = '"Liberation Sans", Arial, sans-serif'
_COMPARISON_TICKS = (
    1000,
    1500,
    2000,
    3000,
    4000,
    6000,
    8000,
    12000,
    16000,
    24000,
    32000,
)
_LABEL_STEP = 13
_SWATCH_SIZE = 8
_SWATCH_GAP = 6
_SWATCH_X = 8
_NAME_COL_X = _SWATCH_X + _SWATCH_SIZE + _SWATCH_GAP
_MEDIAN_MARGIN = 59
_COMP_MIN_MEDIAN_WIDTH = 420
_COMP_TOP_REF_Y = 23
_COMP_AXIS_PAD = 54
_COMP_AXIS_LABEL_OFFSET = 42
_COMP_TICK_LABEL_OFFSET = 17
_COMP_REF_LABEL_Y = 14
_COMP_REF_LINE_Y = 10
_COMP_REF_SWATCH_W = 14
_COMP_REF_SWATCH_GAP = 4
_AGE_LABEL_SIZE = 12
_AGE_GAP = 9
_AGE_ADJUSTED_OFFSET = 5
_AGE_ROW_HEIGHT = 62
_AGE_FIRST_Y = 29
_AGE_BOTTOM_PAD = 25
_AGE_TOTAL_BOTTOM_PAD = 54
_AGE_CI_LABEL_ROOM = 38
_AGE_LEGEND_SWATCH = 9
_AGE_LEGEND_GAP = 7
_AGE_LEGEND_ITEM_GAP = 20
_AGE_BAR_HEIGHT = 10
_AGE_SUB_BAR_HEIGHT = 5
_AGE_NARROW_WIDTH = 460
_DEFAULT_SVG_WIDTH = 760
_DEFAULT_EM_WIDTH = 556
_PERCENT_STEPS = (1.0, 2.0, 2.5, 5.0, 10.0)

# Exact 1/1000-em advance widths from LiberationSans-Regular.ttf and LiberationSans-Bold.ttf.
_REG_WIDTHS: dict[str, int] = {
    " ": 278,
    "!": 278,
    '"': 355,
    "#": 556,
    "$": 556,
    "%": 889,
    "&": 667,
    "'": 191,
    "(": 333,
    ")": 333,
    "*": 389,
    "+": 584,
    ",": 278,
    "-": 333,
    ".": 278,
    "/": 278,
    "0": 556,
    "1": 556,
    "2": 556,
    "3": 556,
    "4": 556,
    "5": 556,
    "6": 556,
    "7": 556,
    "8": 556,
    "9": 556,
    ":": 278,
    ";": 278,
    "<": 584,
    "=": 584,
    ">": 584,
    "?": 556,
    "@": 1015,
    "A": 667,
    "B": 667,
    "C": 722,
    "D": 722,
    "E": 667,
    "F": 611,
    "G": 778,
    "H": 722,
    "I": 278,
    "J": 500,
    "K": 667,
    "L": 556,
    "M": 833,
    "N": 722,
    "O": 778,
    "P": 667,
    "Q": 778,
    "R": 722,
    "S": 667,
    "T": 611,
    "U": 722,
    "V": 667,
    "W": 944,
    "X": 667,
    "Y": 667,
    "Z": 611,
    "[": 278,
    "\\": 278,
    "]": 278,
    "^": 469,
    "_": 556,
    "`": 333,
    "a": 556,
    "b": 556,
    "c": 500,
    "d": 556,
    "e": 556,
    "f": 278,
    "g": 556,
    "h": 556,
    "i": 222,
    "j": 222,
    "k": 500,
    "l": 222,
    "m": 833,
    "n": 556,
    "o": 556,
    "p": 556,
    "q": 556,
    "r": 333,
    "s": 500,
    "t": 278,
    "u": 556,
    "v": 500,
    "w": 722,
    "x": 500,
    "y": 500,
    "z": 500,
    "{": 334,
    "|": 260,
    "}": 334,
    "~": 584,
    "á": 556,
    "à": 556,
    "â": 556,
    "ã": 556,
    "é": 556,
    "ê": 556,
    "í": 278,
    "ó": 556,
    "ô": 556,
    "õ": 556,
    "ú": 556,
    "ü": 556,
    "ç": 500,
    "Á": 667,
    "À": 667,
    "Â": 667,
    "Ã": 667,
    "É": 667,
    "Ê": 667,
    "Í": 278,
    "Ó": 778,
    "Ô": 778,
    "Õ": 778,
    "Ú": 722,
    "Ü": 722,
    "Ç": 722,
    "–": 556,
    "—": 1000,
    "−": 584,
    "≤": 549,
    "≥": 549,
    "×": 584,
    "²": 333,
    "º": 365,
    "°": 400,
    "…": 1000,
}
_BOLD_WIDTHS: dict[str, int] = {
    **_REG_WIDTHS,
    "!": 333,
    '"': 474,
    "&": 722,
    "'": 238,
    ":": 333,
    ";": 333,
    "?": 611,
    "@": 975,
    "A": 722,
    "B": 722,
    "J": 556,
    "K": 722,
    "L": 611,
    "N": 722,
    "b": 611,
    "c": 556,
    "d": 611,
    "f": 333,
    "g": 611,
    "h": 611,
    "i": 278,
    "j": 278,
    "k": 556,
    "l": 278,
    "m": 889,
    "n": 611,
    "o": 611,
    "p": 611,
    "q": 611,
    "r": 389,
    "s": 556,
    "t": 333,
    "u": 611,
    "v": 556,
    "w": 778,
    "x": 556,
    "y": 556,
    "ç": 556,
    "ó": 611,
    "ô": 611,
    "õ": 611,
    "ú": 611,
    "ü": 611,
    "Á": 722,
    "À": 722,
    "Â": 722,
    "Ã": 722,
}


def _svg_num(value: float) -> str:
    text = f"{value:.2f}".rstrip("0").rstrip(".")
    return "0" if text == "-0" else text


def _svg_attrs(values: Mapping[str, object]) -> str:
    return " ".join(f'{k}="{escape(str(v), quote=True)}"' for k, v in values.items())


def _svg_tag(tag: str, attrs: Mapping[str, object], content: str | None = None) -> str:
    if content is None:
        return f"<{tag} {_svg_attrs(attrs)}/>"
    return f"<{tag} {_svg_attrs(attrs)}>{escape(content)}</{tag}>"


def _svg_line(
    coords: tuple[float, float, float, float],
    stroke: str,
    width: float = 1.0,
    extra: Mapping[str, object] | None = None,
) -> str:
    x1, y1, x2, y2 = coords
    attrs: dict[str, object] = {
        "x1": _svg_num(x1),
        "y1": _svg_num(y1),
        "x2": _svg_num(x2),
        "y2": _svg_num(y2),
        "stroke": stroke,
        "stroke-width": _svg_num(width),
    }
    if extra:
        attrs.update(extra)
    return _svg_tag("line", attrs)


def _svg_text(
    position: tuple[float, float],
    content: str,
    *,
    fill: str = INK,
    size: float = 11,
    extra: Mapping[str, object] | None = None,
) -> str:
    x, y = position
    attrs: dict[str, object] = {
        "x": _svg_num(x),
        "y": _svg_num(y),
        "fill": fill,
        "font-size": _svg_num(size),
        "text-anchor": "start",
    }
    if extra:
        attrs.update(extra)
    return _svg_tag("text", attrs, content)


def _measure_glyphs(text: str, font_size: float, *, bold: bool = False) -> float:
    table = _BOLD_WIDTHS if bold else _REG_WIDTHS
    return sum(table.get(ch, _DEFAULT_EM_WIDTH) for ch in text) * font_size / 1000


def _wrap_svg_label(label: str, limit: float, font_size: float) -> list[str]:
    lines = [""]
    for word in label.split(" "):
        if lines[-1] and _measure_glyphs(f"{lines[-1]} {word}", font_size) > limit:
            lines.append("")
        prefix = " " if lines[-1] else ""
        for ch in prefix + word:
            if lines[-1] and _measure_glyphs(lines[-1] + ch, font_size) > limit:
                lines.append("")
            lines[-1] += ch
    return lines


def _svg_document(size: tuple[int, int], aria_label: str, body: Sequence[str]) -> str:
    width, height = size
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="{escape(_SVG_FONT, quote=True)}" '
        f'role="img" aria-label="{escape(aria_label, quote=True)}">\n'
        + "\n".join(body)
        + "\n</svg>\n"
    )


def _svg_empty_card(message: str, aria_label: str, width: int) -> str:
    height = 180
    body = [
        _svg_tag("rect", {"width": width, "height": height, "fill": _SVG_BG}),
        _svg_text(
            (width / 2, height / 2),
            message,
            fill=MUTED,
            size=13,
            extra={"text-anchor": "middle"},
        ),
    ]
    return _svg_document((width, height), aria_label, body)


def _comparison_ridge_median_line(
    prices: Sequence[float],
    density: Sequence[float],
    median: float,
    x_map: tuple[float, float, float, float],
    geo: tuple[float, float, str],
) -> list[str]:
    after = next((i for i, p in enumerate(prices) if p >= median), -1)
    if after < 0 or median < prices[0]:
        return []
    left, right, lo, span = x_map
    baseline, scale, clip_ref = geo

    def x_pos(val: float) -> float:
        return left + (right - left) * (math.log(val) - lo) / span

    before = max(0, after - 1)
    med_x = x_pos(median)
    frac = (
        0.0
        if after == before
        else (med_x - x_pos(prices[before])) / (x_pos(prices[after]) - x_pos(prices[before]))
    )
    med_h = density[before] + frac * (density[after] - density[before])
    return [
        _svg_line(
            (med_x, baseline - scale * med_h, med_x, baseline),
            _SVG_BG,
            2.0,
            {"clip-path": clip_ref},
        )
    ]


def _comparison_ridge_parts(
    row: ComparisonRow,
    x_map: tuple[float, float, float, float],
    geometry: tuple[float, float, int],
) -> list[str]:
    left, right, lo, span = x_map
    baseline, scale, index = geometry
    prices, density = row["prices"], row["density"]
    _, p25, median, p75, _ = row["quantiles"]

    def x_pos(val: float) -> float:
        return left + (right - left) * (math.log(val) - lo) / span

    curve = "L".join(
        f"{_svg_num(x_pos(p))} {_svg_num(baseline - scale * d)}"
        for p, d in zip(prices, density, strict=True)
    )
    left_x, right_x = x_pos(prices[0]), x_pos(prices[-1])
    area = (
        f"M{_svg_num(left_x)} {_svg_num(baseline)}"
        f"L{curve}L{_svg_num(right_x)} {_svg_num(baseline)}Z"
    )
    clip_id = f"comparison-ridge-{index}"
    clip_ref = f"url(#{clip_id})"
    iqr_rect = _svg_tag(
        "rect",
        {
            "x": _svg_num(x_pos(p25)),
            "y": "0",
            "width": _svg_num(x_pos(p75) - x_pos(p25)),
            "height": _svg_num(baseline),
            "fill": row["iqr_fill"],
            "clip-path": clip_ref,
        },
    )
    outline = _svg_tag(
        "path",
        {
            "d": f"M{curve}",
            "fill": "none",
            "stroke": row["colour"],
            "stroke-width": "1.8",
            "stroke-linecap": "round",
            "stroke-linejoin": "round",
        },
    )
    base_line = _svg_line(
        (left_x, baseline, right_x, baseline), row["colour"], 0.6, {"stroke-opacity": "0.5"}
    )
    return [
        f'<defs><clipPath id="{clip_id}">{_svg_tag("path", {"d": area})}</clipPath></defs>',
        _svg_tag("path", {"d": area, "fill": row["outer_fill"]}),
        iqr_rect,
        *_comparison_ridge_median_line(
            prices, density, median, x_map, (baseline, scale, clip_ref)
        ),
        outline,
        base_line,
    ]


def _comparison_interval_parts(
    row: ComparisonRow,
    x_map: tuple[float, float, float, float],
    baseline: float,
) -> list[str]:
    left, right, lo, span = x_map
    p10, p25, median, p75, p90 = (
        left + (right - left) * (math.log(v) - lo) / span for v in row["quantiles"]
    )
    return [
        _svg_line(
            (p10, baseline, p90, baseline), row["outer_fill"], 5.0, {"stroke-linecap": "round"}
        ),
        _svg_line(
            (p25, baseline, p75, baseline), row["iqr_fill"], 9.0, {"stroke-linecap": "round"}
        ),
        _svg_tag(
            "circle",
            {
                "cx": _svg_num(median),
                "cy": _svg_num(baseline),
                "r": "4.5",
                "fill": row["colour"],
                "stroke": _SVG_BG,
                "stroke-width": "2",
            },
        ),
    ]


def _comparison_reference_parts(
    city_median: float | None,
    x_map: tuple[float, float, float, float],
    bounds: tuple[int, float],
    lang: Lang,
) -> list[str]:
    if city_median is None:
        return []
    left, right, lo, span = x_map
    width, end = bounds
    cx = left + (right - left) * (math.log(city_median) - lo) / span
    label = (
        f"{tr('overview.comparison.city_median_label', lang)}  {number(city_median, lang=lang)}"
    )
    display = f"← {label}" if cx < left else f"{label} →" if cx > right else label
    half = (_measure_glyphs(display, 11) + _COMP_REF_SWATCH_W + _COMP_REF_SWATCH_GAP) / 2 + 5
    centre = max(half, min(width - half, max(left, min(right, cx))))
    dash = {"stroke-dasharray": REFERENCE["dash"]}
    parts: list[str] = []
    if left <= cx <= right:
        parts.append(
            _svg_line(
                (cx, _COMP_TOP_REF_Y, cx, end), REFERENCE["color"], REFERENCE["width"], dash
            )
        )
    start = centre - half + 5
    parts.append(
        _svg_text(
            (start + _COMP_REF_SWATCH_W + _COMP_REF_SWATCH_GAP, _COMP_REF_LABEL_Y),
            display,
            fill=MUTED,
            size=11,
            extra={
                "stroke": _SVG_BG,
                "stroke-width": "8",
                "stroke-linejoin": "round",
                "paint-order": "stroke",
            },
        )
    )
    parts.append(
        _svg_line(
            (start, _COMP_REF_LINE_Y, start + _COMP_REF_SWATCH_W, _COMP_REF_LINE_Y),
            REFERENCE["color"],
            REFERENCE["width"],
            dash,
        )
    )
    return parts


def _comparison_row_labels(
    row: ComparisonRow,
    lines: tuple[list[str], list[str]],
    coords: tuple[float, float, bool],
    lang: Lang,
) -> list[str]:
    name_lines, count_lines = lines
    right, baseline, show_median = coords
    first_y = baseline - 4 - _LABEL_STEP * (len(name_lines) - 1)
    parts = [
        _svg_tag(
            "rect",
            {
                "x": _SWATCH_X,
                "y": _svg_num(first_y - _SWATCH_SIZE),
                "width": _SWATCH_SIZE,
                "height": _SWATCH_SIZE,
                "fill": row["colour"],
            },
        )
    ]
    for i, val in enumerate(name_lines):
        y = baseline - 4 - _LABEL_STEP * (len(name_lines) - 1 - i)
        parts.append(_svg_text((_NAME_COL_X, y), val, fill=INK, size=12))
    for i, val in enumerate(count_lines):
        parts.append(
            _svg_text((_NAME_COL_X, baseline + 9 + _LABEL_STEP * i), val, fill=MUTED, size=11)
        )
    if show_median:
        parts.append(
            _svg_text(
                (right + 9, baseline - 4),
                number(row["quantiles"][2], lang=lang),
                fill=INK,
                size=12,
                extra={"font-weight": "700"},
            )
        )
        parts.append(
            _svg_text(
                (right + 9, baseline + 9),
                tr("overview.comparison.median_word", lang),
                fill=MUTED,
                size=11,
            )
        )
    return parts


def _comparison_row_group(
    row: ComparisonRow,
    lines: tuple[list[str], list[str]],
    x_map: tuple[float, float, float, float],
    layout: tuple[float, float, int, bool, Lang],
) -> str:
    baseline, scale, idx, show_median, lang = layout
    parts = (
        _comparison_ridge_parts(row, x_map, (baseline, scale, idx))
        if row["density"]
        else _comparison_interval_parts(row, x_map, baseline)
    )
    parts.extend(_comparison_row_labels(row, lines, (x_map[1], baseline, show_median), lang))
    return "<g>" + "".join(parts) + "</g>"


def _comparison_layout_params(
    rows: Sequence[ComparisonRow], width: int, lang: Lang
) -> tuple[
    list[tuple[list[str], list[str]]],
    tuple[float, float, float, float],
    tuple[float, float, float, int],
]:
    limit = min(width * 0.36, 145)
    suffix = comparison_summary_suffix(lang)
    row_lines: list[tuple[list[str], list[str]]] = []
    for row in rows:
        name_lines = _wrap_svg_label(row["name"], limit - (_SWATCH_SIZE + _SWATCH_GAP), 12)
        count_text = f"n = {number(row['n'], lang=lang)}"
        if row["n"] < RIDGE_MINIMUM:
            count_text += f" {suffix}"
        row_lines.append((name_lines, _wrap_svg_label(count_text, limit, 11)))
    widest = max(
        max(
            *(_measure_glyphs(s, 12) for s in names),
            *(_measure_glyphs(s, 11) for s in counts),
        )
        for names, counts in row_lines
    )
    show_median = width >= _COMP_MIN_MEDIAN_WIDTH
    left = float(_NAME_COL_X + math.ceil(widest) + 12)
    right = float(width - (_MEDIAN_MARGIN if show_median else 9))
    lo = math.log(min((r["prices"][0] if r["prices"] else r["quantiles"][0]) for r in rows))
    hi = math.log(max((r["prices"][-1] if r["prices"] else r["quantiles"][4]) for r in rows))
    pad = 0.03 * (hi - lo or 1.0)
    x_map = (left, right, lo - pad, hi - lo + 2 * pad)
    max_name = max(len(names) for names, _ in row_lines)
    max_count = max(len(counts) for _, counts in row_lines)
    ridges = [r for r in rows if r["density"]]
    spacing = max(
        max(39.0, min(115.0, 285.0 / (len(rows) + 0.8))) if ridges else 29.0,
        float(_LABEL_STEP * (max_name + max_count) + 4),
    )
    max_peak = max((max(r["density"]) for r in ridges), default=0.0)
    scale = (1.55 * spacing / max_peak) if max_peak else 0.0
    first_baseline = 26 + max(scale * max_peak, _LABEL_STEP * (max_name - 1) + 17)
    end = first_baseline + spacing * (len(rows) - 1) + _LABEL_STEP * len(row_lines[-1][1]) + 4
    height = math.ceil(end + _COMP_AXIS_PAD)
    return row_lines, x_map, (first_baseline, spacing, scale, height)


def neighbourhood_comparison_svg(
    data: ComparisonPlot, lang: Lang = "pt", *, width: int = _DEFAULT_SVG_WIDTH
) -> str:
    """Render the neighbourhood comparison ridgeline/interval chart as a standalone SVG."""
    aria = tr("overview.comparison.aria_label", lang)
    rows = data["rows"]
    if not rows:
        return _svg_empty_card(comparison_empty_message(lang), aria, width)
    row_lines, x_map, (first_baseline, spacing, scale, height) = _comparison_layout_params(
        rows, width, lang
    )
    end = height - _COMP_AXIS_PAD
    left, right, lo, span = x_map
    body: list[str] = [_svg_tag("rect", {"width": width, "height": height, "fill": _SVG_BG})]
    tick_end = -math.inf
    for val in _COMPARISON_TICKS:
        px = left + (right - left) * (math.log(val) - lo) / span
        if px < left or px > right:
            continue
        body.append(_svg_line((px, _COMP_TOP_REF_Y, px, end), _RULE_FAINT, 1.0))
        lbl = number(val, lang=lang)
        half = _measure_glyphs(lbl, 11) / 2
        if px - half >= tick_end + 4:
            body.append(
                _svg_text(
                    (px, end + _COMP_TICK_LABEL_OFFSET),
                    lbl,
                    fill=MUTED,
                    extra={"text-anchor": "middle"},
                )
            )
            tick_end = px + half
    body.extend(_comparison_reference_parts(data["city_median"], x_map, (width, end), lang))
    show_median = width >= _COMP_MIN_MEDIAN_WIDTH
    for idx, (row, lines) in enumerate(zip(rows, row_lines, strict=True)):
        baseline = first_baseline + idx * spacing
        body.append(
            _comparison_row_group(row, lines, x_map, (baseline, scale, idx, show_median, lang))
        )
    body.append(
        _svg_text(
            (width / 2, end + _COMP_AXIS_LABEL_OFFSET),
            data["axis_title"],
            fill=INK_SOFT,
            extra={"text-anchor": "middle"},
        )
    )
    return _svg_document((width, height), aria, body)


def _age_visible_edges(row: AgeChartRow) -> list[float]:
    return [
        edge
        for part in row["segments"]
        if not part["hidden"] and part["start"] != part["end"]
        for edge in (part["start"], part["end"])
    ]


def _age_scale(
    rows: Sequence[AgeChartRow], width: int, left: float
) -> tuple[float, float, float, float]:
    extent = [0.0]
    ref_row = next(row for row in rows if row["reference"])
    setbacks = [(0.0, _measure_glyphs(ref_row["observed_label"], _AGE_LABEL_SIZE) + _AGE_GAP)]
    top_interval = True
    left_gutter = 0.0
    right_gutter = 0.0
    for row in rows:
        extent.append(row["observed"])
        for part in row["segments"]:
            extent.extend((part["start"], part["end"]))
        edges = _age_visible_edges(row)
        if not row["reference"] and (width >= _AGE_NARROW_WIDTH or row["interval"] is None):
            room = _measure_glyphs(row["observed_label"], _AGE_LABEL_SIZE) + _AGE_GAP
            if any(value > row["observed"] for value in edges):
                left_gutter = max(left_gutter, room)
            else:
                right_gutter = max(right_gutter, room)
        if row["interval"] is not None:
            extent.extend(row["interval"])
            adj_width = _measure_glyphs(row["adjusted_label"], _AGE_LABEL_SIZE, bold=True)
            setbacks.append((0.0, _AGE_ADJUSTED_OFFSET + adj_width))
            if top_interval:
                setbacks.append((row["interval"][1], float(_AGE_CI_LABEL_ROOM)))
            top_interval = False
    low_val, high_val = min(extent), max(extent)
    x0 = left + _AGE_GAP + left_gutter
    room = width - _AGE_GAP - x0
    scale = (room - right_gutter) / (high_val - low_val or 0.10)
    for at, padding in setbacks:
        if at > low_val:
            scale = min(scale, (room - padding) / (at - low_val))
    return x0, low_val, scale, low_val + room / scale


def _age_percent_ticks(
    params: tuple[float, float, float, float], width: int, left: float, lang: Lang
) -> list[tuple[int, float, str]]:
    x0, low_val, scale, high_scale = params
    low_scale = low_val - _AGE_GAP / scale
    start_pct = math.expm1(low_scale) * 100
    end_pct = math.expm1(high_scale) * 100
    raw_step = (end_pct - start_pct) / max(2.0, (width - left) / 48.0)
    base = 10.0 ** math.floor(math.log10(raw_step))
    step = base * next(n for n in _PERCENT_STEPS if n * base >= raw_step)
    decimal_mark = "," if lang == "pt" else "."
    ticks: list[tuple[int, float, str, float]] = []
    for i in range(math.ceil(start_pct / step), math.floor(end_pct / step) + 1):
        pct = i * step
        pos = x0 + (math.log1p(pct / 100.0) - low_val) * scale
        sign = "−" if i < 0 else "+" if i > 0 else ""
        mag = number(abs(pct), 6, lang=lang).rstrip("0").rstrip(decimal_mark) or "0"
        label = f"{sign}{mag}%"
        half = _measure_glyphs(label, 11) / 2
        if pos - half >= left - _AGE_GAP and pos + half <= width:
            ticks.append((i, pos, label, half))
    kept = [tick for tick in ticks if tick[0] == 0]
    for tick in ticks:
        if all(abs(tick[1] - other[1]) >= tick[3] + other[3] + 7 for other in kept):
            kept.append(tick)
    kept.sort(key=lambda tick: tick[1])
    return [(i, pos, label) for i, pos, label, _ in kept]


def _age_row_observed_label(
    row: AgeChartRow,
    params: tuple[float, float, float, float],
    bounds: tuple[float, float, float],
) -> list[str]:
    x0, low_val, scale, _ = params
    y, left, width = bounds

    def x_pos(val: float) -> float:
        return x0 + (val - low_val) * scale

    marker_x = x_pos(row["observed"])
    zero_x = x_pos(0.0)
    obs_lbl = row["observed_label"]
    obs_w = _measure_glyphs(obs_lbl, _AGE_LABEL_SIZE)
    edges = [x_pos(v) for v in _age_visible_edges(row)]
    rx = marker_x + _AGE_GAP
    lx = min([marker_x - _AGE_GAP, *(edge - 5 for edge in edges)])
    if rx < zero_x + 4 and rx + obs_w > zero_x - 4:
        rx = zero_x + 4
    if lx > zero_x - 4 and lx - obs_w < zero_x + 4:
        lx = zero_x - 4
    halo = {
        "stroke": _SVG_BG,
        "stroke-width": "3",
        "stroke-linejoin": "round",
        "paint-order": "stroke",
    }
    if rx + obs_w <= width and (not edges or rx >= max(edges) + 4):
        return [_svg_text((rx, y + 4), obs_lbl, fill=INK, size=_AGE_LABEL_SIZE, extra=halo)]
    if lx - obs_w >= left:
        return [
            _svg_text(
                (lx, y + 4),
                obs_lbl,
                fill=INK,
                size=_AGE_LABEL_SIZE,
                extra={**halo, "text-anchor": "end"},
            )
        ]
    return []


def _age_interval_parts(
    row: AgeChartRow,
    params: tuple[float, float, float, float],
    meta: tuple[float, bool, str],
) -> list[str]:
    if row["interval"] is None:
        return []
    x0, low_val, scale, _ = params
    y, top_interval, ci_label = meta
    zero_x = x0 + (0.0 - low_val) * scale
    lo_x = x0 + (row["interval"][0] - low_val) * scale
    hi_x = x0 + (row["interval"][1] - low_val) * scale
    cy = y + 13
    parts = [
        _svg_text(
            (zero_x + _AGE_ADJUSTED_OFFSET, y - 11),
            row["adjusted_label"],
            fill=TEAL,
            size=_AGE_LABEL_SIZE,
            extra={"font-weight": "700"},
        ),
        _svg_line((lo_x, cy, hi_x, cy), TEAL, 1.2),
        _svg_line((lo_x, cy - 2.5, lo_x, cy + 2.5), TEAL, 1.2),
        _svg_line((hi_x, cy - 2.5, hi_x, cy + 2.5), TEAL, 1.2),
    ]
    if top_interval:
        parts.append(_svg_text((hi_x + 5, cy + 5.5), ci_label, fill=MUTED, size=11))
    return parts


def _age_row_parts(
    row: AgeChartRow,
    fills: Mapping[str, str],
    params: tuple[float, float, float, float],
    meta: tuple[float, float, float, bool, str],
) -> list[str]:
    x0, low_val, scale, _ = params
    y, label_w, width, top_interval, ci_label = meta
    parts: list[str] = []
    lines = _wrap_svg_label(row["label"], label_w, _AGE_LABEL_SIZE)
    for li, val in enumerate(lines):
        ly = y + 4 + 14 * (li - (len(lines) - 1) / 2)
        parts.append(
            _svg_text(
                (label_w, ly), val, fill=INK, size=_AGE_LABEL_SIZE, extra={"text-anchor": "end"}
            )
        )
    for si, part in enumerate(row["segments"]):
        if part["hidden"] or part["start"] == part["end"]:
            continue
        sx = x0 + (part["start"] - low_val) * scale
        ex = x0 + (part["end"] - low_val) * scale
        bar_h = _AGE_SUB_BAR_HEIGHT if part["subtracts"] else _AGE_BAR_HEIGHT
        attrs: dict[str, object] = {
            "x": _svg_num(min(sx, ex)),
            "y": _svg_num(y - bar_h / 2),
            "width": _svg_num(abs(ex - sx)),
            "height": bar_h,
            "fill": fills[part["group"]],
        }
        if part["subtracts"]:
            attrs.update({"stroke": _SVG_BG, "stroke-width": "1.6", "paint-order": "stroke"})
        parts.append(_svg_tag("rect", attrs))
        if not part["subtracts"] and si:
            parts.append(_svg_line((sx, y - 5, sx, y + 5), _SVG_BG, 1.6))
    parts.extend(_age_interval_parts(row, params, (y, top_interval, ci_label)))
    obs_x = _svg_num(x0 + (row["observed"] - low_val) * scale)
    marker_attrs: dict[str, object] = (
        {"cx": obs_x, "cy": _svg_num(y), "r": "3.5", "fill": INK}
        if row["reference"]
        else {
            "cx": obs_x,
            "cy": _svg_num(y),
            "r": "5",
            "fill": _SVG_BG,
            "stroke": INK,
            "stroke-width": "1.6",
        }
    )
    parts.append(_svg_tag("circle", marker_attrs))
    parts.extend(_age_row_observed_label(row, params, (y, label_w + _AGE_GAP, width)))
    return parts


def _age_legend_parts(data: AgeChart, start_x: float, swatch_y: float) -> list[str]:
    parts: list[str] = []
    cursor = start_x
    for group, fill in data["fills"].items():
        lbl = data["labels"][group]
        parts.append(
            _svg_tag(
                "rect",
                {
                    "x": _svg_num(cursor),
                    "y": _svg_num(swatch_y),
                    "width": _AGE_LEGEND_SWATCH,
                    "height": _AGE_LEGEND_SWATCH,
                    "fill": fill,
                },
            )
        )
        parts.append(
            _svg_text(
                (cursor + _AGE_LEGEND_SWATCH + _AGE_LEGEND_GAP, swatch_y + 8.5),
                lbl,
                fill=INK_SOFT,
            )
        )
        cursor += (
            _AGE_LEGEND_SWATCH
            + _AGE_LEGEND_GAP
            + _measure_glyphs(lbl, 11)
            + _AGE_LEGEND_ITEM_GAP
        )
    return parts


def age_chart_svg(data: AgeChart, lang: Lang = "pt", *, width: int = _DEFAULT_SVG_WIDTH) -> str:
    """Render the building-age decomposition bar chart as a standalone SVG."""
    aria = tr("diagnostics.age.svg_aria", lang)
    rows = data["rows"]
    if not rows:
        return _svg_empty_card(data["empty"], aria, width)
    widest = max(_measure_glyphs(row["label"], _AGE_LABEL_SIZE) for row in rows)
    label_w = min(widest + 2, width * 0.29)
    left = label_w + _AGE_GAP
    params = _age_scale(rows, width, left)
    x0, low_val, scale, _ = params
    bottom = _AGE_FIRST_Y + _AGE_ROW_HEIGHT * (len(rows) - 1) + _AGE_BOTTOM_PAD
    height = bottom + _AGE_TOTAL_BOTTOM_PAD
    body: list[str] = [_svg_tag("rect", {"width": width, "height": height, "fill": _SVG_BG})]
    for i, pos, label in _age_percent_ticks(params, width, left, lang):
        if i:
            body.append(_svg_line((pos, 8, pos, bottom), _RULE_FAINT, 1.0))
        body.append(
            _svg_text((pos, bottom + 15), label, fill=MUTED, extra={"text-anchor": "middle"})
        )
    zero_x = x0 + (0.0 - low_val) * scale
    body.append(
        _svg_line(
            (zero_x, 8, zero_x, bottom),
            REFERENCE["color"],
            REFERENCE["width"],
            {"stroke-dasharray": REFERENCE["dash"]},
        )
    )
    fills = {**data["fills"], "adjusted": data["teal"]}
    ci_label = tr("diagnostics.age.ci_label", lang).format(
        percent=number(AGE_CONFIDENCE_LEVEL * 100, lang=lang)
    )
    top_interval = True
    for idx, row in enumerate(rows):
        y = _AGE_FIRST_Y + idx * _AGE_ROW_HEIGHT
        body.extend(
            _age_row_parts(row, fills, params, (y, label_w, width, top_interval, ci_label))
        )
        if row["interval"] is not None:
            top_interval = False
    body.extend(_age_legend_parts(data, left, bottom + 31))
    return _svg_document((width, height), aria, body)
