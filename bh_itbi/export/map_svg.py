"""Draw the point map offline on neighbourhood outlines as a standalone SVG."""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from functools import cache
from html import escape
from typing import TypedDict

import numpy as np
import pandas as pd
from plotly.colors import sample_colorscale

from bh_itbi.config import ROOT, Lang
from bh_itbi.export.render import SVG_FONT_STACK
from bh_itbi.figures.overview import map_colourbar_ticks
from bh_itbi.overview import MapScales
from bh_itbi.text.tables import tr
from bh_itbi.theme import INK, MUTED

BASEMAP_PATH = ROOT / "data" / "bh_neighbourhoods.json"
LANDMARKS_PATH = ROOT / "data" / "bh_landmarks.json"
MAP_WIDTH, MAP_HEIGHT = 760, 540
MAP_MARGIN = 14
COLOURBAR_WIDTH = 8
COLOURBAR_SHARE = 0.82
COLOURBAR_GAP = 30
COLOURBAR_LABEL_ROOM = 64
BOTTOM_TICK_SHIFT = 8  # Same nudge as assets/dashboard.css, so the lowest tick stays clear.
MIN_RADIUS = 1.85
AREA_SIZEREF_DIVISOR = 8**2
MARKER_OPACITY = 0.60
GRADIENT_STOPS = 32
FILL = "#f6f6f3"
INTERIOR_STROKE = "#dfdfd9"
EXTERIOR_STROKE = "#b8bebe"

type Ring = list[tuple[float, float]]


class Landmarks(TypedDict):
    """Local WGS84 linework and label anchors from BHMap."""

    roads: list[Ring]
    lake: list[Ring]
    labels: dict[str, tuple[float, float]]


@cache
def load_landmarks() -> Landmarks:
    """Read the selected road network, Lagoa da Pampulha and place names."""
    return json.loads(LANDMARKS_PATH.read_text(encoding="utf-8"))


@dataclass(frozen=True)
class Projection:
    """Web Mercator coordinates fitted to a pixel box."""

    scale: float
    left: float
    top: float
    offset: tuple[float, float]

    def apply(self, lon: np.ndarray, lat: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Project degrees to pixels, north up."""
        x, y = _mercator(lon, lat)
        return (
            self.offset[0] + (x - self.left) * self.scale,
            self.offset[1] + (self.top - y) * self.scale,
        )


def _mercator(lon: np.ndarray, lat: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return unit-sphere Web Mercator x and y."""
    x = np.radians(lon)
    y = np.log(np.tan(math.pi / 4 + np.radians(lat) / 2))
    return x, y


@cache
def load_basemap() -> dict[str, list[Ring]]:
    """Read the simplified city outline and shared neighbourhood boundary arcs."""
    raw = json.loads(BASEMAP_PATH.read_text(encoding="utf-8"))
    return {"exterior": raw["exterior"], "interior": raw["interior"]}


def fit_projection(exterior: list[Ring]) -> tuple[Projection, float]:
    """Fit the city outline to the box height, leaving room for the colour bar."""
    lon = np.array([p[0] for ring in exterior for p in ring])
    lat = np.array([p[1] for ring in exterior for p in ring])
    x, y = _mercator(lon, lat)
    scale = (MAP_HEIGHT - 2 * MAP_MARGIN) / float(y.max() - y.min())
    city_width = float(x.max() - x.min()) * scale
    block = city_width + COLOURBAR_GAP + COLOURBAR_LABEL_ROOM
    left_edge = (MAP_WIDTH - block) / 2
    projection = Projection(scale, float(x.min()), float(y.max()), (left_edge, MAP_MARGIN))
    return projection, left_edge + city_width + COLOURBAR_GAP


def _path(projection: Projection, rings: list[Ring], *, close: bool) -> str:
    """Build SVG path data for rings or open arcs."""
    commands: list[str] = []
    for ring in rings:
        coords = np.array(ring, dtype=float)
        px, py = projection.apply(coords[:, 0], coords[:, 1])
        points = [f"{a:.1f} {b:.1f}" for a, b in zip(px, py, strict=True)]
        commands.append("M" + "L".join(points) + ("Z" if close else ""))
    return "".join(commands)


def _basemap_parts(projection: Projection) -> list[str]:
    """Draw the city fill, shared neighbourhood boundaries and the city border."""
    basemap = load_basemap()
    interior = _path(projection, basemap["interior"], close=False)
    exterior = _path(projection, basemap["exterior"], close=True)
    return [
        f'<path d="{exterior}" fill="{FILL}"/>',
        f'<path d="{interior}" fill="none" stroke="{INTERIOR_STROKE}" stroke-width="0.65" '
        'stroke-linejoin="round" stroke-linecap="round"/>',
        f'<path d="{exterior}" fill="none" stroke="{EXTERIOR_STROKE}" stroke-width="1.1" '
        'stroke-linejoin="round"/>',
    ]


def _landmark_parts(projection: Projection) -> list[str]:
    """Draw a white casing beneath the main roads to separate them from boundaries."""
    landmarks = load_landmarks()
    lake = _path(projection, landmarks["lake"], close=True)
    roads = _path(projection, landmarks["roads"], close=False)
    return [
        f'<path d="{lake}" fill="#b5dbe8" fill-rule="evenodd"/>',
        *(
            f'<path d="{roads}" fill="none" stroke="{colour}" stroke-width="{width}" '
            'stroke-linecap="round" stroke-linejoin="round"/>'
            for colour, width in (("#ffffff", 2.8), ("#c5ac84", 1.25))
        ),
    ]


def _place_labels(projection: Projection) -> list[str]:
    """Add the same local names above the points in both languages."""
    labels = load_landmarks()["labels"]
    anchors = np.array(list(labels.values()))
    xs, ys = projection.apply(anchors[:, 0], anchors[:, 1])
    halo = 'stroke="#fff" stroke-width="3" stroke-linejoin="round"'
    return [
        f'<text x="{x:.4f}" y="{y:.4f}" text-anchor="middle" font-size="10" '
        f'fill="#455862" {stroke}>{escape(name)}</text>'
        for name, x, y in zip(labels, xs, ys, strict=True)
        for stroke in (halo, "")
    ]


def _marker_radius(area: pd.Series, scales: MapScales) -> np.ndarray:
    """Match Plotly's area-scaled marker radius with its minimum of 1.85 px."""
    sizeref = scales["area_reference"] / AREA_SIZEREF_DIVISOR
    capped = area.clip(upper=scales["area_reference"]).to_numpy(dtype=float)
    return np.maximum(np.sqrt(capped / (2 * sizeref)), MIN_RADIUS)


def _point_parts(points: pd.DataFrame, scales: MapScales, projection: Projection) -> list[str]:
    """Draw the sampled points, large markers first, coloured on the Viridis scale."""
    ordered = points.sort_values("built_area_m2", ascending=False, kind="stable")
    px, py = projection.apply(ordered["lon"].to_numpy(float), ordered["lat"].to_numpy(float))
    lower, upper = scales["price_lower"], scales["price_upper"]
    fraction = ((ordered["price_per_m2_brl_real"] - lower) / (upper - lower)).clip(0, 1)
    colours = sample_colorscale("Viridis", fraction.tolist())
    radii = _marker_radius(ordered["built_area_m2"], scales)
    circles = [
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{c}"/>'
        for x, y, r, c in zip(px, py, radii, colours, strict=True)
    ]
    clip = (
        f'<clipPath id="map-area"><rect width="{MAP_WIDTH}" height="{MAP_HEIGHT}"/></clipPath>'
    )
    return [
        clip,
        f'<g clip-path="url(#map-area)" fill-opacity="{MARKER_OPACITY}">',
        *circles,
        "</g>",
    ]


def _colourbar_parts(scales: MapScales, bar_x: float, lang: Lang) -> list[str]:
    """Draw the Viridis colour bar, its two-line title and its ticks."""
    height = MAP_HEIGHT * COLOURBAR_SHARE
    top = (MAP_HEIGHT - height) / 2
    stops = sample_colorscale(
        "Viridis", [i / GRADIENT_STOPS for i in range(GRADIENT_STOPS + 1)]
    )
    gradient = "".join(
        f'<stop offset="{i / GRADIENT_STOPS:.4f}" stop-color="{colour}"/>'
        for i, colour in enumerate(stops)
    )
    parts = [
        '<linearGradient id="viridis" x1="0" y1="1" x2="0" y2="0">'
        + gradient
        + "</linearGradient>",
        f'<rect x="{bar_x:.1f}" y="{top:.1f}" width="{COLOURBAR_WIDTH}" height="{height:.1f}" '
        'fill="url(#viridis)"/>',
    ]
    title = tr("overview.map.colorbar_title", lang).split("<br>")
    for index, line in enumerate(reversed(title), start=1):
        y = top - 8 - 12 * (index - 1)
        parts.append(
            f'<text x="{bar_x:.1f}" y="{y:.1f}" font-size="10" fill="{INK}">'
            f"{escape(line)}</text>"
        )
    values, labels = map_colourbar_ticks(
        scales["price_lower"], scales["price_upper"], lang=lang
    )
    span = scales["price_upper"] - scales["price_lower"]
    for position, (value, label) in enumerate(zip(values, labels, strict=True)):
        y = top + height * (1 - (value - scales["price_lower"]) / span) + 3.5
        y += BOTTOM_TICK_SHIFT if position == 0 and len(values) > 1 else 0
        parts.append(
            f'<text x="{bar_x + COLOURBAR_WIDTH + 6:.1f}" y="{y:.1f}" font-size="10" '
            f'fill="{MUTED}">{escape(label)}</text>'
        )
    return parts


def map_svg(points: pd.DataFrame, scales: MapScales, lang: Lang = "pt") -> str:
    """Render the point map on the offline basemap, with the dashboard's scales."""
    projection, bar_x = fit_projection(load_basemap()["exterior"])
    body = [
        f'<rect width="{MAP_WIDTH}" height="{MAP_HEIGHT}" fill="#ffffff"/>',
        *_basemap_parts(projection),
        *_landmark_parts(projection),
        *_point_parts(points, scales, projection),
        *_colourbar_parts(scales, bar_x, lang),
        *_place_labels(projection),
    ]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{MAP_WIDTH}" height="{MAP_HEIGHT}" '
        f'viewBox="0 0 {MAP_WIDTH} {MAP_HEIGHT}" font-family="{escape(SVG_FONT_STACK)}" '
        f'role="img" aria-label="{escape(tr("overview.map.title", lang), quote=True)}">\n'
        + "\n".join(body)
        + "\n</svg>\n"
    )
