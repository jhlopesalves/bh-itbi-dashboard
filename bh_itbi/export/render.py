"""Render figures to SVG, then to lossless 2x WebP with the pinned Liberation Sans."""

from __future__ import annotations

import io
import re
from pathlib import Path

import plotly.graph_objects as go
import resvg_py
from PIL import Image

from bh_itbi.config import ROOT
from bh_itbi.data import atomic_write

FONT_DIR = ROOT / "fonts"
FONT_FILES = [
    str(FONT_DIR / "LiberationSans-Regular.ttf"),
    str(FONT_DIR / "LiberationSans-Bold.ttf"),
]
FONT_FAMILY = "Liberation Sans"
SVG_FONT_STACK = f'"{FONT_FAMILY}", Arial, sans-serif'
PIXEL_RATIO = 2
BACKGROUND = "#ffffff"
_VIEW_BOX = re.compile(r"viewBox=[\"']0 0 ([0-9.]+) ([0-9.]+)[\"']")
_XML_DECLARATION = re.compile(r"^\s*<\?xml[^>]*\?>\s*")


def plotly_svg(fig: go.Figure, width: int) -> str:
    """Draw a Plotly figure with Kaleido, laying out text in the pinned family."""
    fig.update_layout(font_family=SVG_FONT_STACK)
    height = fig.layout["height"]
    if not isinstance(height, int) or height <= 0:
        raise ValueError("Expected a positive integer figure height.")
    svg = fig.to_image(format="svg", width=width, height=height)
    return _XML_DECLARATION.sub("", svg.decode("utf-8"))


def svg_size(svg: str) -> tuple[int, int]:
    """Read the logical width and height from the root ``viewBox``."""
    match = _VIEW_BOX.search(svg)
    if match is None:
        raise ValueError("The SVG has no viewBox.")
    return round(float(match.group(1))), round(float(match.group(2)))


def pad_svg(svg: str, size: tuple[int, int]) -> str:
    """Place an SVG at the top left of a larger white canvas."""
    width, height = size
    if svg_size(svg) == size:
        return svg
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">'
        f'<rect width="{width}" height="{height}" fill="{BACKGROUND}"/>'
        f"{_XML_DECLARATION.sub('', svg)}</svg>"
    )


def svg_to_webp_bytes(svg: str) -> bytes:
    """Rasterise at 2x with only the pinned fonts, then encode losslessly."""
    png = resvg_py.svg_to_bytes(
        svg_string=svg,
        background=BACKGROUND,
        skip_system_fonts=True,
        font_files=FONT_FILES,
        font_family=FONT_FAMILY,
        sans_serif_family=FONT_FAMILY,
        zoom=float(PIXEL_RATIO),
    )
    buffer = io.BytesIO()
    Image.open(io.BytesIO(bytes(png))).convert("RGB").save(
        buffer, format="WEBP", lossless=True, exact=True
    )
    return buffer.getvalue()


def write_bytes(payload: bytes, destination: Path) -> None:
    """Write ``payload`` atomically."""

    def write(path: Path) -> None:
        path.write_bytes(payload)

    atomic_write(destination, write)


def write_webp(svg: str, destination: Path) -> None:
    """Write the WebP for ``svg`` atomically."""
    write_bytes(svg_to_webp_bytes(svg), destination)
