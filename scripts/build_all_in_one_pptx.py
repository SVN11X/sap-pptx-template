#!/usr/bin/env python3
"""Construye un único .pptx autocontenido (sap-kit-completo-<version>.pptx) con la plantilla maestra,
paleta SAP Horizon, tipografía 72, catálogo visual de iconos Core SAP BTP e iconos SAP Fiori Horizon."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

SCRIPT_DIR = Path(__file__).resolve().parent
SRC_DIR = SCRIPT_DIR.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from sap_pptx import sap_design as d  # noqa: E402
from sap_pptx import sap_layouts as sl  # noqa: E402
from sap_pptx import svg_icons as si  # noqa: E402

ROOT = SCRIPT_DIR.parent
SPEC_PATH = ROOT / "ai" / "ejemplo-plantilla-ejecutiva.json"


def add_kit_palette_slide(prs) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    sl.prune_placeholders(slide)
    d.context_pill(slide, "Kit SAP", "Paleta y tipografía", "blue")
    d.text(slide, d.X0, d.Y_TITLE, d.CONTENT_W, 0.85, "Sistema visual [[SAP Horizon Executive]] verificado en contraste WCAG AA", 26, d.C["text_primary"], "medium", markup=True)
    colors = list(d.TOKENS["powerpoint_theme_colors"].items())
    cols, rows = 4, 3
    cw = (d.CONTENT_W - 0.36) / cols
    ch = 1.25
    for idx, (slot, meta) in enumerate(colors):
        r, c = divmod(idx, cols)
        x = d.X0 + c * (cw + 0.12)
        y = 2.15 + r * (ch + 0.14)
        rgb = d.hex_to_rgb(meta["hex"])
        d.rect(slide, x, y, cw, ch, fill=d.C["bg_content"], line=d.C["border"], radius=0.10)
        d.rect(slide, x + 0.08, y + 0.08, cw - 0.16, 0.44, fill=rgb, line=d.C["border"] if meta["hex"].upper() == "#FFFFFF" else None, radius=0.06)
        d.text(slide, x + 0.12, y + 0.56, cw - 0.24, 0.32, meta["name"], 11.5, d.C["text_primary"], "semibold")
        d.text(slide, x + 0.12, y + 0.88, cw - 0.24, 0.28, f"{meta['hex']} ({slot})", 10, d.C["text_secondary"], "mono")
    d.footer(slide, "SAP Horizon Executive Kit | Activos integrados", "KIT-01")
    d.set_notes(slide, "Lámina de referencia del Brand Kit: copia estos colores directamente o úsalos desde el tema XML del archivo.")


def add_kit_icons_slide(prs, catalog: dict) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    sl.prune_placeholders(slide)
    d.context_pill(slide, "Kit SAP", "Iconos Core SAP BTP", "teal")
    d.text(slide, d.X0, d.Y_TITLE, d.CONTENT_W, 0.85, "Catálogo editable de los [[31 iconos Core]] oficiales de SAP BTP", 26, d.C["text_primary"], "medium", markup=True)
    core = catalog.get("core_icons", [])[:30]
    cols = 6
    cw = (d.CONTENT_W - 0.50) / cols
    ch = 0.82
    for idx, item in enumerate(core):
        r, c = divmod(idx, cols)
        x = d.X0 + c * (cw + 0.10)
        y = 2.12 + r * (ch + 0.08)
        d.rect(slide, x, y, cw, ch, fill=d.C["bg_architecture"], line=d.C["border"], radius=0.08)
        d.picture(slide, ROOT / item["png"], x + 0.08, y + 0.14, 0.52, bg_rgb=d.C["bg_architecture"])
        d.text(slide, x + 0.66, y + 0.12, cw - 0.74, 0.58, item["name"], 9.5, d.C["text_primary"], "semibold", anchor=MSO_ANCHOR.MIDDLE)
    d.footer(slide, "SAP Horizon Executive Kit | SAP BTP Solution Diagrams (Apache 2.0)", "KIT-02")
    d.set_notes(slide, "Copia y pega cualquiera de estos iconos oficiales de SAP BTP en tus diapositivas de arquitectura.")


def add_kit_ui_symbols_slide(prs) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    sl.prune_placeholders(slide)
    d.context_pill(slide, "Kit SAP", "Iconos UI SAP Horizon", "indigo")
    d.text(slide, d.X0, d.Y_TITLE, d.CONTENT_W, 0.85, "Iconos vectoriales [[SAP Fiori Horizon]] listos para recolorear", 26, d.C["text_primary"], "medium", markup=True)
    featured = [
        "kpi-corporate-performance", "s4hana", "ai", "shield", "currency", "flag",
        "cloud", "database", "process", "workflow-tasks", "locked", "key",
        "command-line-interfaces", "source-code", "education", "group", "building", "globe",
        "bar-chart", "gantt-bars", "checklist", "approvals", "alert", "lightbulb",
    ]
    cols = 6
    cw = (d.CONTENT_W - 0.50) / cols
    ch = 1.00
    for idx, iid in enumerate(featured):
        r, c = divmod(idx, cols)
        x = d.X0 + c * (cw + 0.10)
        y = 2.15 + r * (ch + 0.12)
        d.rect(slide, x, y, cw, ch, fill=d.C["bg_content"], line=d.C["border"], radius=0.08)
        si.add_icon(slide, iid, x + (cw - 0.38) / 2, y + 0.14, 0.38, d.C["text_blue"])
        d.text(slide, x + 0.08, y + 0.62, cw - 0.16, 0.30, iid, 9.0, d.C["text_secondary"], "mono", align=PP_ALIGN.CENTER)
    d.footer(slide, "SAP Horizon Executive Kit | SAP Fiori Horizon Icons (Apache 2.0)", "KIT-03")
    d.set_notes(slide, "Iconos vectoriales nativos de PowerPoint: cambia su relleno a cualquier color SAP Horizon sin pérdida de calidad.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Construye el kit completo todo-en-uno .pptx de SAP Horizon.")
    parser.add_argument("--version", default="v1.0.0", help="Etiqueta de versión (ej. v1.0.0).")
    parser.add_argument("--output", type=Path, help="Ruta de salida del archivo .pptx.")
    args = parser.parse_args()

    out = args.output or (ROOT / "dist" / f"sap-kit-completo-{args.version}.pptx")
    spec = json.loads(SPEC_PATH.read_text(encoding="utf-8"))
    catalog = sl.load_catalog()
    prs = sl.render_deck(spec, catalog)
    add_kit_palette_slide(prs)
    add_kit_icons_slide(prs, catalog)
    add_kit_ui_symbols_slide(prs)
    out.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out))
    print(f"Kit completo generado: {out} ({len(prs.slides)} diapositivas)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
