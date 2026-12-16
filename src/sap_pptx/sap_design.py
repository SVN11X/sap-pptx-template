#!/usr/bin/env python3
"""SAP Horizon Executive 2026 design system: tokens, text measurement and SAP vector primitives.

Every visual decision (colors, gradients, type scale, grid, SAP anvil motifs) comes from
brand-kit/brand-tokens.json -> "executive_design_system". Layouts live in
sap_layouts.py and only call the primitives defined here.
"""

from __future__ import annotations

import colorsys
import io
import json
import math
import re
from copy import deepcopy
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterable

from PIL import Image
from fontTools.ttLib import TTFont
from lxml import etree
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[2]
TOKENS_PATH = ROOT / "brand-kit" / "brand-tokens.json"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"

TOKENS: dict[str, Any] = json.loads(TOKENS_PATH.read_text(encoding="utf-8"))
EDS: dict[str, Any] = TOKENS["executive_design_system"]

SLIDE_W = float(EDS["canvas"]["width_in"])
SLIDE_H = float(EDS["canvas"]["height_in"])
M_LEFT = float(EDS["canvas"]["margins_in"]["left"])
M_RIGHT = float(EDS["canvas"]["margins_in"]["right"])
M_TOP = float(EDS["canvas"]["margins_in"]["top"])
M_BOTTOM = float(EDS["canvas"]["margins_in"]["bottom"])
X0 = M_LEFT
X1 = SLIDE_W - M_RIGHT
CONTENT_W = X1 - X0
GRID_COLS = int(EDS["canvas"].get("grid", {}).get("columns", 12))
GRID_GUTTER = float(EDS["canvas"].get("grid", {}).get("gutter_in", 0.20))
GRID_COL_W = (CONTENT_W - (GRID_COLS - 1) * GRID_GUTTER) / GRID_COLS
Y_TITLE = 0.82
Y_BODY = 1.94
Y_FOOTER = SLIDE_H - M_BOTTOM - 0.24
Y_BODY_END = Y_FOOTER - 0.22


def col_x(col: int) -> float:
    """Left x coordinate (inches) of 1-indexed grid column 1..12."""
    return X0 + (col - 1) * (GRID_COL_W + GRID_GUTTER)


def col_span_w(cols: int) -> float:
    """Exact width (inches) spanning `cols` columns plus internal gutters."""
    return cols * GRID_COL_W + max(0, cols - 1) * GRID_GUTTER


def hex_to_rgb(value: str) -> RGBColor:
    clean = str(value).strip().lstrip("#")
    return RGBColor(int(clean[0:2], 16), int(clean[2:4], 16), int(clean[4:6], 16))


C: dict[str, RGBColor] = {key: hex_to_rgb(val) for key, val in EDS["palette"].items()}
GRADIENTS: dict[str, dict[str, Any]] = EDS["gradients"]
TYPE_SCALE: dict[str, dict[str, Any]] = EDS["typography"]["scale"]

CHAPTER_DEEP_FILLS: dict[str, RGBColor] = {
    k: hex_to_rgb(v)
    for k, v in EDS.get("chapter_colors", {}).get(
        "deep_fills",
        {"blue": "#002A86", "teal": "#045B66", "indigo": "#361C99", "green": "#145224", "yellow": "#8C3B00", "red": "#880707"},
    ).items()
}

FONT_FILES = {
    "72 Brand": ROOT / "assets/fonts/sap-72-brand/72Brand-Regular.ttf",
    "72 Brand Medium": ROOT / "assets/fonts/sap-72-brand/72Brand-Medium.ttf",
    "72 Brand Bold": ROOT / "assets/fonts/sap-72-brand/72Brand-Bold.ttf",
    "72": ROOT / "assets/fonts/sap-72/72-Regular.ttf",
    "72 Semibold": ROOT / "assets/fonts/sap-72/72-Semibold.ttf",
    "72 Bold": ROOT / "assets/fonts/sap-72/72-Bold.ttf",
    "72 Mono": ROOT / "assets/fonts/sap-72-mono/72Mono-Regular.ttf",
    "72 Mono Bold": ROOT / "assets/fonts/sap-72-mono/72Mono-Bold.ttf",
}

_FONT_PROFILES = {
    "sap72_brand": {
        "regular": "72",
        "brand_regular": "72 Brand",
        "medium": "72 Brand Medium",
        "semibold": "72 Semibold",
        "bold": "72 Bold",
        "brand_bold": "72 Brand Bold",
    },
    "sap72": {
        "regular": "72",
        "brand_regular": "72",
        "medium": "72 Semibold",
        "semibold": "72 Semibold",
        "bold": "72 Bold",
        "brand_bold": "72 Bold",
    },
}
FONT: dict[str, str] = {**_FONT_PROFILES["sap72_brand"], "mono": "72 Mono", "mono_medium": "72 Mono Bold"}


def use_font_profile(profile: str) -> None:
    """Switch the sans family ('sap72_brand' default or the 'sap72' fallback)."""
    if profile not in _FONT_PROFILES:
        raise ValueError(f"Perfil tipografico desconocido: {profile}")
    FONT.update(_FONT_PROFILES[profile])


def theme_font() -> str:
    return FONT["regular"]


# ---------------------------------------------------------------------------
# Color helpers and WCAG contrast
# ---------------------------------------------------------------------------

def _rel_lum(color: RGBColor) -> float:
    def chan(c: int) -> float:
        v = c / 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4

    return 0.2126 * chan(color[0]) + 0.7152 * chan(color[1]) + 0.0722 * chan(color[2])


def contrast(fg: RGBColor, bg: RGBColor) -> float:
    a, b = sorted((_rel_lum(fg), _rel_lum(bg)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def is_large_text(size_pt: float, bold: bool) -> bool:
    return size_pt >= 18 or (bold and size_pt >= 14)


TEXT_SAFE = {
    "blue": "text_blue",
    "cobalt": "cobalt",
    "green": "text_green",
    "yellow": "text_amber",
    "red": "text_red",
    "indigo": "indigo",
    "teal": "teal",
}


def text_color(name: str, size_pt: float, bold: bool = False, on: str = "bg_content") -> RGBColor:
    """Return the accent color if it passes WCAG AA at this size, otherwise its darker text shade."""
    color = C[name]
    bg = C[on]
    needed = 3.0 if is_large_text(size_pt, bold) else 4.5
    if contrast(color, bg) >= needed:
        return color
    return C[TEXT_SAFE.get(name, "text_primary")]


def desaturate(color: RGBColor, amount: float = 0.6) -> RGBColor:
    h, l, s = colorsys.rgb_to_hls(color[0] / 255, color[1] / 255, color[2] / 255)
    r, g, b = colorsys.hls_to_rgb(h, min(1.0, l + (1 - l) * 0.15), s * (1 - amount))
    return RGBColor(round(r * 255), round(g * 255), round(b * 255))


def tint(color: RGBColor, amount: float) -> RGBColor:
    return RGBColor(*(round(c + (255 - c) * amount) for c in color))


# ---------------------------------------------------------------------------
# Text measurement with the real font files (fontTools)
# ---------------------------------------------------------------------------

@lru_cache(maxsize=None)
def _font_metrics(family: str) -> tuple[dict[int, int], float, int]:
    path = FONT_FILES.get(family) or FONT_FILES["72"]
    with TTFont(str(path), lazy=True) as font:
        cmap = font.getBestCmap()
        hmtx = font["hmtx"].metrics
        widths = {cp: hmtx[name][0] for cp, name in cmap.items() if name in hmtx}
        avg = sum(widths.values()) / max(1, len(widths))
        return widths, avg, font["head"].unitsPerEm


MEASURE_SAFETY = 1.05  # PowerPoint wraps slightly earlier than the raw advance widths

UNICODE_REPLACEMENTS = str.maketrans({
    "\u00ad": "-",
    "\u2010": "-",
    "\u2011": "-",
    "\u2012": "-",
    "\u2015": "-",
    "\u2212": "-",
    "\u2000": " ",
    "\u2001": " ",
    "\u2002": " ",
    "\u2003": " ",
    "\u2004": " ",
    "\u2005": " ",
    "\u2006": " ",
    "\u2007": " ",
    "\u2008": " ",
    "\u2009": " ",
    "\u200a": " ",
    "\u202f": " ",
    "\u205f": " ",
    "\u3000": " ",
    "\u200b": "",
    "\u200c": "",
    "\u200d": "",
    "\u25a1": "",
    "\ufeff": "",
    "\ufffd": "",
})

UI_ARROW_RE = re.compile(r"(?<=\s)->(?=\s)|^->(?=\s)|(?<=\s)->$")


def sanitize_text(text: str) -> str:
    """Normalize problematic Unicode hyphens, exotic spaces and zero-width marks before PPTX layout/export."""
    return str(text).translate(UNICODE_REPLACEMENTS)


def normalize_ui_arrows(text: str) -> str:
    """Replace ASCII arrows with typographic arrows in prose and UI diagram strings."""
    return UI_ARROW_RE.sub("→", str(text))


def text_width_in(text: str, size_pt: float, family: str | None = None) -> float:
    text = sanitize_text(text)
    widths, avg, upm = _font_metrics(family or FONT["regular"])
    units = sum(widths.get(ord(ch), avg) for ch in text)
    return units / upm * size_pt / 72.0 * MEASURE_SAFETY


def wrap_lines(text: str, size_pt: float, width_in: float, family: str | None = None) -> list[str]:
    lines: list[str] = []
    cleaned = sanitize_text(strip_markup(text))
    for para in NUMBER_UNIT_RE.sub("\u00a0", cleaned).split("\n"):
        current = ""
        for word in para.split(" "):
            trial = f"{current} {word}".strip()
            if current and text_width_in(trial, size_pt, family) > width_in:
                lines.append(current)
                current = word
            else:
                current = trial
        lines.append(current)
    out: list[str] = []
    for line in lines:
        out.append(line)
        extra = math.ceil(text_width_in(line, size_pt, family) / width_in) - 1 if width_in > 0 else 0
        out.extend([""] * max(0, extra))
    return out


def line_height_in(size_pt: float, spacing: float = 1.18) -> float:
    return size_pt * spacing / 72.0


def fit_size(text: str, width_in: float, height_in: float, sizes: Iterable[float], family: str | None = None, spacing: float = 1.18) -> float:
    """Largest size from `sizes` (descending) whose wrapped text fits the box."""
    sizes = list(sizes)
    for size in sizes:
        n = len(wrap_lines(text, size, width_in, family))
        if n * line_height_in(size, spacing) <= height_in + 1e-6:
            return size
    return sizes[-1]


# ---------------------------------------------------------------------------
# Emphasis markup for bicolor action titles: [[accent words]] and {{green words}}
# ---------------------------------------------------------------------------

NUMBER_UNIT_RE = re.compile(r"(?<=\d) (?=(?:%|h\b|ms\b|s\b|min\b|x\b))")
MARKUP_RE = re.compile(r"\[\[(.+?)\]\]|\{\{(.+?)\}\}|\*\*(.+?)\*\*")


def parse_markup(text: str) -> list[tuple[str, str | None]]:
    segments: list[tuple[str, str | None]] = []
    pos = 0
    for match in MARKUP_RE.finditer(text):
        if match.start() > pos:
            segments.append((text[pos : match.start()], None))
        if match.group(1) is not None:
            segments.append((match.group(1), "blue"))
        elif match.group(2) is not None:
            segments.append((match.group(2), "green"))
        else:
            segments.append((match.group(3), "bold"))
        pos = match.end()
    if pos < len(text):
        segments.append((text[pos:], None))
    return segments


def strip_markup(text: str) -> str:
    return MARKUP_RE.sub(lambda m: m.group(1) or m.group(2) or m.group(3), str(text))


def emphasis_count(text: str) -> int:
    return len(MARKUP_RE.findall(str(text)))


# ---------------------------------------------------------------------------
# Shape primitives
# ---------------------------------------------------------------------------

def name(shape: Any, label: str) -> Any:
    shape.name = label
    return shape


def _no_line(shape: Any) -> None:
    shape.line.fill.background()


def clean_shape_style(shape: Any) -> None:
    """Remove theme <p:style> and set an empty <a:effectLst/> so PDF exporters never invent shadows or black fills."""
    el = shape._element
    style = el.find(qn("p:style"))
    if style is not None:
        el.remove(style)
    sp_pr = el.spPr
    for tag in ("a:effectLst", "a:effectDag"):
        for old in sp_pr.findall(qn(tag)):
            sp_pr.remove(old)
    eff = etree.Element(qn("a:effectLst"))
    placed = False
    for tag in ("a:scene3d", "a:sp3d", "a:extLst"):
        sib = sp_pr.find(qn(tag))
        if sib is not None:
            sib.addprevious(eff)
            placed = True
            break
    if not placed:
        sp_pr.append(eff)


def rect(
    slide: Any,
    x: float,
    y: float,
    w: float,
    h: float,
    fill: RGBColor | None = None,
    line: RGBColor | None = None,
    line_pt: float = 1.0,
    radius: float = 0.0,
    shape_type: Any = None,
    dash: bool = False,
    label: str | None = None,
) -> Any:
    if shape_type is None:
        shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius > 0 else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius > 0 and shape_type in (MSO_SHAPE.ROUNDED_RECTANGLE, MSO_SHAPE.ROUND_2_SAME_RECTANGLE):
        shp.adjustments[0] = min(0.5, radius / max(0.01, min(w, h)))
        if shape_type == MSO_SHAPE.ROUND_2_SAME_RECTANGLE and len(shp.adjustments) > 1:
            shp.adjustments[1] = 0.0
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    if line is None:
        _no_line(shp)
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_pt)
        if dash:
            shp.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    shp.shadow.inherit = False
    clean_shape_style(shp)
    tf = shp.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    if label:
        name(shp, label)
    return shp


def _grad_fill_el(stops: list[str], angle_deg: float) -> etree._Element:
    grad = etree.Element(qn("a:gradFill"), rotWithShape="1")
    gs_lst = etree.SubElement(grad, qn("a:gsLst"))
    n = len(stops)
    for i, hex_value in enumerate(stops):
        gs = etree.SubElement(gs_lst, qn("a:gs"), pos=str(round(100000 * i / max(1, n - 1))))
        etree.SubElement(gs, qn("a:srgbClr"), val=hex_value.lstrip("#").upper())
    etree.SubElement(grad, qn("a:lin"), ang=str(int((angle_deg % 360) * 60000)), scaled="0")
    return grad


def gradient(token: str) -> tuple[list[str], float]:
    spec = GRADIENTS[token]
    return spec["stops"], float(spec.get("angle_deg", 0))


def set_gradient_fill(shape: Any, token: str, angle_deg: float | None = None) -> None:
    stops, angle = gradient(token)
    sp_pr = shape._element.spPr
    for tag in ("a:noFill", "a:solidFill", "a:gradFill", "a:pattFill", "a:blipFill"):
        for el in sp_pr.findall(qn(tag)):
            sp_pr.remove(el)
    grad = _grad_fill_el(stops, angle if angle_deg is None else angle_deg)
    geom = sp_pr.find(qn("a:prstGeom"))
    if geom is None:
        geom = sp_pr.find(qn("a:custGeom"))
    geom.addnext(grad)


def set_gradient_line(shape: Any, token: str, width_pt: float, angle_deg: float | None = None) -> None:
    stops, angle = gradient(token)
    sp_pr = shape._element.spPr
    for el in sp_pr.findall(qn("a:ln")):
        sp_pr.remove(el)
    ln = etree.SubElement(sp_pr, qn("a:ln"), w=str(int(Pt(width_pt))))
    ln.append(_grad_fill_el(stops, angle if angle_deg is None else angle_deg))
    for tag in ("a:effectLst", "a:effectDag", "a:scene3d", "a:sp3d", "a:extLst"):
        sib = sp_pr.find(qn(tag))
        if sib is not None:
            sib.addprevious(ln)
            break


def line(
    slide: Any,
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    color: RGBColor,
    width_pt: float = 1.0,
    dash: bool = False,
    arrow: bool = False,
    label: str | None = None,
) -> Any:
    conn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    conn.line.color.rgb = color
    conn.line.width = Pt(width_pt)
    if dash:
        conn.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    if arrow:
        ln = conn.line._get_or_add_ln()
        etree.SubElement(ln, qn("a:tailEnd"), type="triangle", w="med", len="med")
    sp_pr = conn._element.spPr
    if not any(sp_pr.find(qn(t)) is not None for t in ("a:noFill", "a:solidFill", "a:gradFill", "a:pattFill", "a:blipFill")):
        ln_el = sp_pr.find(qn("a:ln"))
        nf = etree.Element(qn("a:noFill"))
        if ln_el is not None:
            ln_el.addprevious(nf)
        else:
            sp_pr.append(nf)
    clean_shape_style(conn)
    if label:
        name(conn, label)
    return conn


def add_soft_shadow(shape: Any) -> None:
    """Apply a subtle SAP Fiori card elevation drop shadow (lightweight XML outerShdw)."""
    sp_pr = shape._element.spPr
    for old in sp_pr.findall(qn("a:effectLst")):
        sp_pr.remove(old)
    eff = etree.SubElement(sp_pr, qn("a:effectLst"))
    shdw = etree.SubElement(
        eff,
        qn("a:outerShdw"),
        blurRad="152400",
        dist="38100",
        dir="5400000",
        algn="ctr",
        rotWithShape="0",
    )
    clr = etree.SubElement(shdw, qn("a:srgbClr"), val="223548")
    etree.SubElement(clr, qn("a:alpha"), val="12000")


def _style_run(run: Any, size: float, color: RGBColor, family: str, bold: bool = False) -> None:
    run.font.name = family
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color


def _set_line_spacing(paragraph: Any, size: float, spacing: float) -> None:
    paragraph.line_spacing = Pt(round(size * spacing, 1))


def fill_text(
    tf: Any,
    text: str | list[str],
    size: float,
    color: RGBColor,
    weight: str = "regular",
    align: PP_ALIGN = PP_ALIGN.LEFT,
    anchor: MSO_ANCHOR = MSO_ANCHOR.TOP,
    spacing: float = 1.18,
    para_gap_pt: float = 6.0,
    markup: bool = False,
    emphasis_on: str = "bg_content",
    wrap: bool = True,
    accent: str = "blue",
) -> None:
    """Write one or more paragraphs into a text frame, supporting **inline bold**, [[accent bold]] and {{green bold}}."""
    tf.clear()
    tf.word_wrap = wrap
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    family = FONT.get(weight, weight)
    is_mono = str(weight).startswith("mono") or "Mono" in family
    is_brand = "Brand" in family
    bold_family = FONT["brand_bold"] if is_brand else FONT["bold"]
    base_is_bold = weight in ("semibold", "bold", "brand_bold", "mono_medium")
    paras = text if isinstance(text, list) else [text]
    for idx, para in enumerate(paras):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        _set_line_spacing(p, size, spacing)
        p.space_after = Pt(para_gap_pt if idx < len(paras) - 1 else 0)
        para = NUMBER_UNIT_RE.sub("\u00a0", sanitize_text(para))
        use_markup = (not is_mono) and (markup or "**" in para or "[[" in para or "{{" in para)
        segments = parse_markup(para) if use_markup else [(para, None)]
        for seg_text, emph in segments:
            run = p.add_run()
            run.text = seg_text
            if emph is None:
                _style_run(run, size, color, family, bold=base_is_bold)
            elif emph == "bold":
                on_dark = emphasis_on in ("bg_cover", "cobalt", "dark_brand_navy")
                seg_color = C["text_inverse"] if on_dark else C["text_primary"]
                _style_run(run, size, seg_color, bold_family, bold=True)
            else:
                emph_name = accent if emph == "blue" else emph
                if emphasis_on in ("bg_cover", "cobalt", "dark_brand_navy"):
                    seg_color = C["brand_soft"] if emph == "blue" else C["green_light"]
                else:
                    seg_color = C["text_blue"] if emph_name == "blue" else text_color(emph_name, size, True, emphasis_on)
                _style_run(run, size, seg_color, bold_family, bold=True)


def text(
    slide: Any,
    x: float,
    y: float,
    w: float,
    h: float,
    content: str | list[str],
    size: float = 14,
    color: RGBColor | None = None,
    weight: str = "regular",
    align: PP_ALIGN = PP_ALIGN.LEFT,
    anchor: MSO_ANCHOR = MSO_ANCHOR.TOP,
    spacing: float = 1.18,
    para_gap_pt: float = 6.0,
    markup: bool = False,
    emphasis_on: str = "bg_content",
    label: str | None = None,
    wrap: bool = True,
) -> Any:
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    fill_text(
        box.text_frame,
        content,
        size,
        color if color is not None else C["text_primary"],
        weight,
        align,
        anchor,
        spacing,
        para_gap_pt,
        markup,
        emphasis_on,
        wrap,
    )
    if label:
        name(box, label)
    return box


def shape_text(shape: Any, content: str, size: float, color: RGBColor, weight: str = "medium", align: PP_ALIGN = PP_ALIGN.CENTER, inset: float = 0.08) -> None:
    tf = shape.text_frame
    fill_text(tf, content, size, color, weight, align, MSO_ANCHOR.MIDDLE, spacing=1.0, wrap=False)
    tf.margin_left = tf.margin_right = Inches(inset)


@lru_cache(maxsize=None)
def _flattened_png_bytes(path_str: str, rgb_tuple: tuple[int, int, int]) -> bytes | None:
    """Flatten RGBA or palette-transparent PNGs onto rgb_tuple so PDF exporters never render solid black."""
    with Image.open(path_str) as im:
        has_alpha = im.mode in ("RGBA", "LA", "PA") or "transparency" in im.info
        if not has_alpha:
            return None
        rgba = im.convert("RGBA")
        bg = Image.new("RGB", rgba.size, rgb_tuple)
        bg.paste(rgba, mask=rgba.split()[3])
        buf = io.BytesIO()
        bg.save(buf, format="PNG")
        return buf.getvalue()


def picture(
    slide: Any,
    path: Path,
    x: float,
    y: float,
    size: float,
    label: str | None = None,
    bg_rgb: RGBColor | None = None,
) -> Any:
    bg = bg_rgb if bg_rgb is not None else C["bg_content"]
    raw = _flattened_png_bytes(str(path), (int(bg[0]), int(bg[1]), int(bg[2])))
    source: Any = io.BytesIO(raw) if raw is not None else str(path)
    pic = slide.shapes.add_picture(source, Inches(x), Inches(y), width=Inches(size), height=Inches(size))
    if label:
        name(pic, label)
    return pic


# ---------------------------------------------------------------------------
# Authentic SAP 2026 geometric primitives (Anvil, Halftone Matrix, Wireframes)
# ---------------------------------------------------------------------------

def _clip_polygon(points: list[tuple[float, float]], xmin: float, ymin: float, xmax: float, ymax: float) -> list[tuple[float, float]]:
    def clip(pts, inside, intersect):
        out = []
        for i, cur in enumerate(pts):
            prev = pts[i - 1]
            if inside(cur):
                if not inside(prev):
                    out.append(intersect(prev, cur))
                out.append(cur)
            elif inside(prev):
                out.append(intersect(prev, cur))
        return out

    def ix(x):
        return lambda p, q: (x, p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0]))

    def iy(y):
        return lambda p, q: (p[0] + (q[0] - p[0]) * (y - p[1]) / (q[1] - p[1]), y)

    pts = points
    for inside, inter in (
        (lambda p: p[0] >= xmin, ix(xmin)),
        (lambda p: p[0] <= xmax, ix(xmax)),
        (lambda p: p[1] >= ymin, iy(ymin)),
        (lambda p: p[1] <= ymax, iy(ymax)),
    ):
        if not pts:
            break
        pts = clip(pts, inside, inter)
    return pts


def freeform_polygon(
    slide: Any,
    points: list[tuple[float, float]],
    fill: RGBColor | None = None,
    line_rgb: RGBColor | None = None,
    line_pt: float = 1.5,
    clip: tuple[float, float, float, float] | None = None,
    label: str = "!!Deco poly",
) -> Any | None:
    """Create a clipped native editable vector polygon shape."""
    pts = _clip_polygon(points, *clip) if clip else points
    if len(pts) < 3:
        return None
    emu = [(int(Inches(px)), int(Inches(py))) for px, py in pts]
    builder = slide.shapes.build_freeform(emu[0][0], emu[0][1], scale=1.0)
    builder.add_line_segments(emu[1:], close=True)
    shp = builder.convert_to_shape()
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    if line_rgb is None:
        _no_line(shp)
    else:
        shp.line.color.rgb = line_rgb
        shp.line.width = Pt(line_pt)
    shp.shadow.inherit = False
    clean_shape_style(shp)
    return name(shp, label)


def anvil_polygon(
    slide: Any,
    x: float,
    y: float,
    w: float,
    h: float,
    cut_ratio: float = 0.50,
    fill: RGBColor | None = None,
    line_rgb: RGBColor | None = None,
    line_pt: float = 1.5,
    clip: tuple[float, float, float, float] | None = None,
    label: str = "!!Deco anvil",
) -> Any | None:
    """Authentic SAP trapezoidal anvil silhouette: flat top/left/bottom with a 45-degree bottom-right cut."""
    cut = min(w * 0.45, h * cut_ratio)
    pts = [
        (x, y),
        (x + w, y),
        (x + w - cut, y + h),
        (x, y + h),
    ]
    return freeform_polygon(slide, pts, fill=fill, line_rgb=line_rgb, line_pt=line_pt, clip=clip, label=label)


def anvil_dot_matrix(
    slide: Any,
    x: float,
    y: float,
    w: float,
    h: float,
    bg_rgb: RGBColor | None = None,
    dot_palette: tuple[RGBColor, RGBColor, RGBColor] | None = None,
    cols: int = 12,
    rows: int = 10,
    phase: float = 0.0,
    label_prefix: str = "!!Deco anvil",
    include_bg: bool = True,
) -> list[Any]:
    """SAP 2026 signature halftone anvil wave pattern over a solid Deep Cobalt (or deep chapter) field."""
    bg = bg_rgb or C["cobalt"]
    palette = dot_palette or (C["cobalt_mid"], C["blue"], C["electric"])
    shapes: list[Any] = []
    if include_bg:
        shapes.append(rect(slide, x, y, w, h, fill=bg, label=f"{label_prefix} bg"))
    cell_w = w / cols
    cell_h = h / rows
    clip = (x, y, x + w, y + h)
    idx = 0
    for r in range(rows):
        for c in range(cols):
            u = (c + 0.5) / cols
            v = (r + 0.5) / rows
            # Two organic diagonal SAP wave ridges creating the authentic halftone cadence
            wave1 = math.exp(-((u * 1.15 - v * 0.85 - 0.12 + phase) ** 2) / 0.14)
            wave2 = math.exp(-(((1.0 - u) * 0.9 - v * 1.1 + 0.25) ** 2) / 0.10) * 0.72
            weight = max(wave1, wave2)
            if weight < 0.22:
                continue
            scale = 0.28 + 0.58 * min(1.0, weight)
            aw = cell_w * scale * 0.92
            ah = cell_h * scale * 0.58
            cx = x + (c + 0.5) * cell_w
            cy = y + (r + 0.5) * cell_h
            tone = palette[2] if weight > 0.76 else palette[1] if weight > 0.48 else palette[0]
            idx += 1
            shp = anvil_polygon(
                slide,
                cx - aw / 2,
                cy - ah / 2,
                aw,
                ah,
                cut_ratio=0.72,
                fill=tone,
                clip=clip,
                label=f"{label_prefix} {idx}",
            )
            if shp is not None:
                shapes.append(shp)
    return shapes


def anvil_wireframe_column(
    slide: Any,
    x: float,
    y: float,
    w: float,
    h: float,
    bg_rgb: RGBColor | None = None,
    stroke_rgb: RGBColor | None = None,
    count: int = 3,
    label_prefix: str = "!!Deco wire",
) -> list[Any]:
    """SAP 2026 vertical Deep Cobalt column with stacked giant hollow Electric Blue anvil outlines."""
    bg = bg_rgb or C["cobalt"]
    stroke = stroke_rgb or C["electric"]
    clip = (x, y, x + w, y + h)
    shapes: list[Any] = [
        rect(slide, x, y, w, h, fill=bg, label=f"{label_prefix} bg"),
        rect(slide, x, y, 0.06, h, fill=stroke, label=f"{label_prefix} seam"),
    ]
    pad_x = 0.42
    aw = w - pad_x * 1.4
    ah = (h - 1.10) / count - 0.24
    y0 = y + 0.55
    for i in range(count):
        ay = y0 + i * (ah + 0.28)
        shp = anvil_polygon(
            slide,
            x + pad_x,
            ay,
            aw,
            ah,
            cut_ratio=0.65,
            fill=None,
            line_rgb=stroke,
            line_pt=2.25,
            clip=clip,
            label=f"{label_prefix} {i + 1}",
        )
        if shp is not None:
            shapes.append(shp)
    return shapes


def sap_chevron(
    slide: Any,
    x: float,
    y: float,
    w: float,
    h: float,
    fill: RGBColor,
    label: str = "!!Deco chevron",
) -> Any | None:
    """Bold horizontal transformation chevron arrow '>' for SAP Before -> After layouts."""
    pts = [
        (x, y),
        (x + w * 0.48, y),
        (x + w, y + h / 2),
        (x + w * 0.48, y + h),
        (x, y + h),
        (x + w * 0.52, y + h / 2),
    ]
    return freeform_polygon(slide, pts, fill=fill, label=label)


def sap_top_accent(slide: Any, accent: str = "blue") -> list[Any]:
    """Minimalist editorial chrome: omit decorative full-width top bars to keep signal-to-noise clean."""
    _ = (slide, accent)
    return []


# ---------------------------------------------------------------------------
# Composite components (authentic SAP 2026 editorial chrome & badges)
# ---------------------------------------------------------------------------

PILL_H = 0.30


def pill_width(label: str, size: float = 10.5, weight: str = "bold", pad: float = 0.16) -> float:
    return text_width_in(label, size, FONT.get(weight, weight)) + 2 * pad


def pill(
    slide: Any,
    x: float,
    y: float,
    label: str,
    fill: RGBColor | None,
    text_rgb: RGBColor,
    border: RGBColor | None = None,
    border_pt: float = 1.0,
    size: float = 10.5,
    h: float = PILL_H,
    w: float | None = None,
    label_name: str | None = None,
) -> Any:
    """Clean SAP tag / chip (subtle crisp radius, never oversized bubble pills)."""
    width = w if w is not None else pill_width(label, size, weight="bold")
    shp = rect(slide, x, y, width, h, fill=fill, line=border, line_pt=border_pt, radius=0.06)
    shape_text(shp, label, size, text_rgb, "bold", inset=0.10)
    if label_name:
        name(shp, label_name)
    return shp


def context_pill(slide: Any, section: str, subtopic: str, accent: str = "blue") -> list[Any]:
    """Minimalist SAP Horizon top breadcrumb: quiet Grey 6 (#5B738B) section + subtopic, zero bars or divider lines."""
    _ = accent
    size = 9.5
    shapes: list[Any] = []
    sec_w = text_width_in(section, size, FONT["semibold"]) + 0.04
    t1 = text(slide, X0, M_TOP, sec_w, PILL_H, section, size, C["text_tertiary"], "semibold", PP_ALIGN.LEFT, MSO_ANCHOR.MIDDLE, spacing=1.0, label="!!Context section text", wrap=False)
    shapes.append(t1)
    if subtopic:
        sep_x = X0 + sec_w + 0.08
        shapes.append(rect(slide, sep_x, M_TOP + 0.08, 0.015, 0.14, fill=C["border"], label="!!Context sep"))
        sub_w = text_width_in(subtopic, size, FONT["regular"]) + 0.08
        t2 = text(slide, sep_x + 0.10, M_TOP, sub_w, PILL_H, subtopic, size, C["text_tertiary"], "regular", PP_ALIGN.LEFT, MSO_ANCHOR.MIDDLE, spacing=1.0, label="!!Context subtopic text", wrap=False)
        shapes.append(t2)
    return shapes


def semantic_badge(
    slide: Any,
    x: float,
    y: float,
    label: str,
    kind: str = "info",
    h: float = 0.28,
    size: float = 10.0,
    label_name: str | None = None,
    solid: bool = False,
) -> Any:
    """Accessible SAP Fiori Horizon WCAG AA semantic pill (high-contrast solid or bordered Tone 9 on Tone 2)."""
    if solid:
        solid_pairs = {
            "positive": (C["sem_pos_fg"], C["text_inverse"], None, 0.0),
            "negative": (C["sem_neg_fg"], C["text_inverse"], None, 0.0),
            "critical": (C["sem_crit_fg"], C["text_inverse"], None, 0.0),
            "info": (C["sem_info_fg"], C["text_inverse"], None, 0.0),
            "teal": (C["teal"], C["text_inverse"], None, 0.0),
            "neutral": (C["sem_neu_bg"], C["sem_neu_fg"], None, 0.0),
        }
        bg, fg, bdr, bpt = solid_pairs.get(kind, solid_pairs["info"])
    else:
        soft_pairs = {
            "positive": (C["sem_pos_bg"], C["sem_pos_fg"], C["sem_pos_fg"], 1.0),
            "negative": (C["sem_neg_bg"], C["sem_neg_fg"], C["sem_neg_fg"], 0.75),
            "critical": (C["sem_crit_bg"], C["sem_crit_fg"], C["sem_crit_fg"], 0.75),
            "info": (C["sem_info_bg"], C["sem_info_fg"], C["sem_info_fg"], 0.75),
            "teal": (C["teal_tint"], C["teal"], C["teal"], 0.75),
            "neutral": (C["sem_neu_bg"], C["sem_neu_fg"], None, 0.0),
        }
        bg, fg, bdr, bpt = soft_pairs.get(kind, soft_pairs["info"])
    w = pill_width(label, size, weight="bold", pad=0.15)
    return pill(slide, x, y, label, bg, fg, bdr, bpt, size=size, h=h, w=w, label_name=label_name)


def link_button(
    slide: Any,
    right_x: float,
    label: str,
    target: Any,
    primary: bool = False,
    y: float = M_TOP,
    return_pair: bool = False,
    dark: bool = False,
) -> tuple[Any, float]:
    """Discreet right-aligned navigation link that jumps to `target` without competing with slide content."""
    size = 9.5
    w = pill_width(label, size, pad=0.14)
    x = right_x - w
    if dark:
        vis = pill(slide, x, y, label, C["brand_deep"], C["text_inverse"], C["brand_sky"], 0.75, size, w=w)
    elif primary:
        vis = pill(slide, x, y, label, C["sem_info_bg"], C["sem_info_fg"], None, 0.0, size, w=w)
    else:
        vis = pill(slide, x, y, label, C["bg_architecture"], C["text_tertiary"], None, 0.0, size, w=w)
    name(vis, f"Link visual {label}")
    hit = rect(slide, x, y, w, PILL_H, fill=None, line=None, radius=0.06, label=f"Link {label}")
    hit.click_action.target_slide = target
    return ((vis, hit), x) if return_pair else (hit, x)


def footer(slide: Any, brand: str, number: str, dark: bool = False) -> list[Any]:
    """Ultra-clean executive footer: slide number only in Grey 6 (#5B738B) or dark secondary (#D5DADD)."""
    _ = brand
    size = float(TYPE_SCALE["meta.footer"]["size_pt"])
    col = C["text_on_dark_muted"] if dark else C["text_tertiary"]
    return [
        text(slide, X1 - 1.5, Y_FOOTER, 1.5, 0.26, number, size, col, "mono", PP_ALIGN.RIGHT, MSO_ANCHOR.MIDDLE, spacing=1.0, label="!!Footer number", wrap=False),
    ]


def chip_colors(color_name: str, size: float) -> tuple[RGBColor, RGBColor]:
    """(fill, text) for a filled label that keeps WCAG AA."""
    need = 3.0 if is_large_text(size, False) else 4.5
    fill = C[color_name]
    if contrast(C["text_inverse"], fill) >= need:
        return fill, C["text_inverse"]
    if contrast(C["text_primary"], fill) >= need:
        return fill, C["text_primary"]
    return C[TEXT_SAFE.get(color_name, "text_primary")], C["text_inverse"]


def number_chip(slide: Any, x: float, y: float, d: float, label: str, color_name: str, size: float = 13) -> Any:
    """Clean SAP rounded-square number badge (instead of generic floating circles)."""
    fill, fg = chip_colors(color_name, size)
    chip = rect(slide, x, y, d, d, fill=fill, radius=0.08)
    shape_text(chip, label, size, fg, "bold", inset=0.0)
    return chip


def _set_cell_borders(cell: Any, color_hex: str, width_pt: float = 0.75) -> None:
    """Apply crisp OOXML cell borders in ECMA-376 schema order (before fill elements)."""
    tc_pr = cell._tc.get_or_add_tcPr()
    tags = ("a:lnL", "a:lnR", "a:lnT", "a:lnB")
    for tag in tags:
        for old in tc_pr.findall(qn(tag)):
            tc_pr.remove(old)
    w_emu = str(int(Pt(width_pt)))
    clean_hex = color_hex.lstrip("#").upper()
    for idx, tag in enumerate(tags):
        ln = etree.Element(qn(tag), w=w_emu, cap="flat", cmpd="sng", algn="ctr")
        sf = etree.SubElement(ln, qn("a:solidFill"))
        etree.SubElement(sf, qn("a:srgbClr"), val=clean_hex)
        etree.SubElement(ln, qn("a:prstDash"), val="solid")
        tc_pr.insert(idx, ln)


def horizon_table(
    slide: Any,
    x: float,
    y: float,
    w: float,
    h: float,
    headers: list[str],
    rows: list[list[str]],
    col_ratios: list[float] | None = None,
    label: str = "Horizon table",
) -> Any:
    """Create a native PowerPoint table styled strictly with SAP Fiori Horizon tokens."""
    n_cols = len(headers)
    n_rows = 1 + len(rows)
    tbl_shp = slide.shapes.add_table(n_rows, n_cols, Inches(x), Inches(y), Inches(w), Inches(h))
    name(tbl_shp, label)
    tbl = tbl_shp.table
    # Strip default PowerPoint table style so Horizon fills and borders render verbatim
    tbl_pr = tbl._tbl.find(qn("a:tblPr"))
    if tbl_pr is not None:
        tbl_pr.set("firstRow", "0")
        tbl_pr.set("bandRow", "0")
        for sid in tbl_pr.findall(qn("a:tableStyleId")):
            tbl_pr.remove(sid)
    ratios = col_ratios if col_ratios and len(col_ratios) == n_cols else [1.0 / n_cols] * n_cols
    total_r = sum(ratios)
    for ci, r in enumerate(ratios):
        tbl.columns[ci].width = Inches(w * r / total_r)
    head_h = min(0.50, h * 0.14)
    body_h = (h - head_h) / max(1, len(rows))
    tbl.rows[0].height = Inches(head_h)
    for ri in range(1, n_rows):
        tbl.rows[ri].height = Inches(body_h)

    for ci, head in enumerate(headers):
        cell = tbl.cell(0, ci)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.fill.solid()
        cell.fill.fore_color.rgb = C["dark_brand_navy"]
        _set_cell_borders(cell, "#002A86", 0.75)
        fill_text(cell.text_frame, str(head), 12.0, C["text_inverse"], "bold", PP_ALIGN.LEFT, MSO_ANCHOR.MIDDLE, spacing=1.10, wrap=True)
        cell.margin_left = Inches(0.14)
        cell.margin_right = Inches(0.12)
        cell.margin_top = Inches(0.08)
        cell.margin_bottom = Inches(0.08)

    for ri, row in enumerate(rows, 1):
        row_bg = C["bg_content"] if ri % 2 == 1 else C["bg_architecture"]
        for ci, val in enumerate(row[:n_cols]):
            cell = tbl.cell(ri, ci)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            cell.fill.fore_color.rgb = row_bg
            _set_cell_borders(cell, "#D5DADD", 0.75)
            is_first = ci == 0
            fg = C["text_primary"] if is_first else C["text_secondary"]
            wt = "bold" if is_first else "regular"
            fill_text(cell.text_frame, str(val), 12.0, fg, wt, PP_ALIGN.LEFT, MSO_ANCHOR.MIDDLE, spacing=1.16, markup=True, wrap=True)
            cell.margin_left = Inches(0.14)
            cell.margin_right = Inches(0.12)
            cell.margin_top = Inches(0.08)
            cell.margin_bottom = Inches(0.08)
    return tbl_shp


def set_notes(slide: Any, notes: str) -> None:
    slide.notes_slide.notes_text_frame.text = notes


# ---------------------------------------------------------------------------
# Master decorations: SAP 2026 50/50 split cover and horizontal split divider
# ---------------------------------------------------------------------------

# Official SAP Fiori Horizon section palettes: unified Blue/Navy default + optional theme="ai" (Indigo #470CED)
SECTION_PALETTES: dict[str, dict[str, RGBColor]] = {
    "blue": {
        "dark": hex_to_rgb("#002A86"),
        "deep": hex_to_rgb("#0040B0"),
        "hover": hex_to_rgb("#0057D2"),
        "primary": hex_to_rgb("#0070F2"),
        "sky": hex_to_rgb("#4DB1FF"),
        "soft": hex_to_rgb("#A6E0FF"),
        "tint": hex_to_rgb("#D1EFFF"),
        "accent_text": hex_to_rgb("#0057D2"),
    },
    "ai": {
        "dark": hex_to_rgb("#1C0C6E"),
        "deep": hex_to_rgb("#2C13AD"),
        "hover": hex_to_rgb("#470CED"),
        "primary": hex_to_rgb("#5D36FF"),
        "sky": hex_to_rgb("#9B7BFF"),
        "soft": hex_to_rgb("#D3B6FF"),
        "tint": hex_to_rgb("#E2D8FF"),
        "accent_text": hex_to_rgb("#470CED"),
    },
}


def section_palette(chapter_index: int = 1, theme: str | None = None) -> dict[str, RGBColor]:
    """Return unified SAP Blue/Navy Horizon palette by default, or Indigo when theme='ai' (AI/Joule chapters)."""
    _ = chapter_index
    key = str(theme or "").strip().lower()
    if key in ("ai", "ia", "joule", "indigo"):
        return SECTION_PALETTES["ai"]
    return SECTION_PALETTES["blue"]


def supergraphic_floating_dark(slide: Any, palette: dict[str, RGBColor] | None = None) -> list[Any]:
    """Approved SAP Supergraphic #1: Floating decorative trapezoids on dark right margin, zero text inside."""
    pal = palette or SECTION_PALETTES["blue"]
    shapes: list[Any] = []
    clip = (0.0, 0.0, SLIDE_W, SLIDE_H)
    specs = [
        (9.35, -0.35, 4.40, 2.35, 0.72, "deep", None, 0.0),
        (10.05, 1.15, 2.50, 1.28, 0.72, "soft", None, 0.0),
        (8.85, 2.75, 2.75, 1.40, 0.72, None, "sky", 1.5),
        (10.75, 4.10, 3.00, 1.56, 0.72, "tint", None, 0.0),
        (8.95, 5.65, 2.25, 1.18, 0.72, None, "sky", 1.25),
    ]
    for i, (x, y, w, h, cut, fk, lk, lpt) in enumerate(specs, 1):
        shp = anvil_polygon(
            slide,
            x,
            y,
            w,
            h,
            cut_ratio=cut,
            fill=pal[fk] if fk else None,
            line_rgb=pal[lk] if lk else None,
            line_pt=lpt,
            clip=clip,
            label=f"!!Deco cover float {i}",
        )
        if shp is not None:
            shapes.append(shp)
    return shapes


def supergraphic_micro_grid(
    slide: Any,
    x0: float,
    y0: float,
    w: float,
    h: float,
    dark: bool = False,
    cols: int = 8,
    rows: int = 4,
    label_prefix: str = "!!Deco micro grid",
) -> list[Any]:
    """Approved SAP Supergraphic #2: Clean spaced matrix of micro-trapezoids for light covers or dark closing."""
    shapes: list[Any] = []
    cell_w = w / max(1, cols)
    cell_h = h / max(1, rows)
    palette = (
        (C["brand_deep"], C["brand_hover_dark"], C["brand_sky"])
        if dark
        else (C["bg_brand_tint"], C["brand_soft"], C["blue"])
    )
    clip = (x0, y0, x0 + w, y0 + h)
    idx = 0
    for r in range(rows):
        for c in range(cols):
            weight = (c / max(1, cols - 1)) * 0.65 + (1 - r / max(1, rows - 1)) * 0.35
            if weight < 0.25:
                continue
            scale = 0.32 + 0.36 * weight
            tw = cell_w * scale
            th = cell_h * scale * 0.78
            cx = x0 + (c + 0.5) * cell_w - tw / 2
            cy = y0 + (r + 0.5) * cell_h - th / 2
            fill = palette[2] if weight > 0.78 else palette[1] if weight > 0.52 else palette[0]
            idx += 1
            shp = anvil_polygon(slide, cx, cy, tw, th, cut_ratio=0.70, fill=fill, clip=clip, label=f"{label_prefix} {idx}")
            if shp is not None:
                shapes.append(shp)
    return shapes


def supergraphic_diagonal_mosaic(
    slide: Any,
    x0: float,
    y0: float,
    w: float,
    h: float,
    label_prefix: str = "!!Deco mosaic",
    palette: dict[str, RGBColor] | None = None,
) -> list[Any]:
    """Approved SAP Supergraphic #3A: Crisp parallel-diagonal mosaic in any official SAP Horizon color family."""
    pal = palette or SECTION_PALETTES["blue"]
    shapes: list[Any] = [rect(slide, x0, y0, w, h, fill=pal["dark"], label=f"{label_prefix} bg")]
    clip = (x0, y0, x0 + w, y0 + h)
    # Parallel 45-degree geometric facets (exact shared diagonals, zero ragged notches)
    band_h = h / 4.0
    dx = band_h * 0.75
    rows_spec = [
        (0, [(0.0, 0.62, "deep"), (0.62, 1.35, "primary")]),
        (1, [(0.0, 0.28, "hover"), (0.28, 0.88, "sky"), (0.88, 1.45, "primary")]),
        (2, [(0.0, 0.52, "deep"), (0.52, 1.08, "tint"), (1.08, 1.55, "soft")]),
        (3, [(0.0, 0.36, "dark"), (0.36, 1.45, "hover")]),
    ]
    idx = 0
    for r, segs in rows_spec:
        yt = y0 + r * band_h
        yb = yt + band_h
        for f0, f1, col_key in segs:
            pts = [
                (x0 + f0 * w, yt),
                (x0 + f1 * w, yt),
                (x0 + f1 * w - dx, yb),
                (x0 + f0 * w - dx, yb),
            ]
            idx += 1
            shp = freeform_polygon(slide, pts, fill=pal[col_key], clip=clip, label=f"{label_prefix} {idx}")
            if shp is not None:
                shapes.append(shp)
    return shapes


def supergraphic_wash_trapezoid(slide: Any, label: str = "!!Deco section wash") -> list[Any]:
    """Approved SAP Supergraphic #3B: Soft #D1EFFF washed SAP trapezoid framing the right side of chapter dividers."""
    pts = [
        (8.65, 0.0),
        (SLIDE_W, 0.0),
        (SLIDE_W, SLIDE_H),
        (6.75, SLIDE_H),
    ]
    shp = freeform_polygon(slide, pts, fill=C["bg_brand_tint"], label=label)
    return [shp] if shp is not None else []


def supergraphic_text_container(
    slide: Any,
    x: float,
    y: float,
    w: float,
    h: float,
    label_text: str,
    light: bool = True,
    font_size: float = 36.0,
    shape_label: str = "Supergraphic box",
) -> list[Any]:
    """Approved SAP Supergraphic #4: Borderless light (#D1EFFF) or solid blue (#0070F2) trapezoid with >=28% padding."""
    fill = C["bg_brand_tint"] if light else C["blue"]
    fg = C["cobalt"] if light else C["text_inverse"]
    trap = anvil_polygon(slide, x, y, w, h, cut_ratio=0.72, fill=fill, label=shape_label)
    pad_x = max(0.32, w * 0.16)
    pad_right = max(0.55, w * 0.34)
    pad_y = max(0.24, h * 0.25)
    txt = text(
        slide,
        x + pad_x,
        y + pad_y,
        max(0.4, w - pad_x - pad_right),
        max(0.4, h - 2 * pad_y),
        label_text,
        font_size,
        fg,
        "brand_bold",
        PP_ALIGN.LEFT,
        MSO_ANCHOR.MIDDLE,
        spacing=1.05,
        label=f"{shape_label} text",
    )
    return ([trap] if trap is not None else []) + [txt]


def cover_decoration(slide: Any, dark: bool = True) -> list[Any]:
    """SAP Fiori Horizon 2026 cover decoration: floating clean trapezoids on dark navy, zero text inside."""
    _ = dark
    return supergraphic_floating_dark(slide)


def section_decoration(
    slide: Any,
    bg_rgb: RGBColor | None = None,
    dot_palette: tuple[RGBColor, RGBColor, RGBColor] | None = None,
    dark: bool = False,
) -> list[Any]:
    """SAP Fiori Horizon 2026 section divider decoration: soft #D1EFFF washed trapezoid on right."""
    _ = (bg_rgb, dot_palette, dark)
    return supergraphic_wash_trapezoid(slide)


def clone_shape(src_shape: Any, dst_slide_or_layout: Any) -> None:
    dst_slide_or_layout.shapes._spTree.append(deepcopy(src_shape._element))
