#!/usr/bin/env python3
"""Render a .pptx from a JSON that follows ai/esquema-presentacion.json.

Both formats are accepted: the modular 'laminas' list (recommended, no slide limit)
and the classic 'diapositivas' object, which sap_layouts.normalize_spec() converts.
Every deck uses the SAP Horizon Executive masters M01..M12.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SRC_DIR = SCRIPT_DIR.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from sap_pptx import sap_layouts as sl  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Renderiza una presentación .pptx SAP Horizon desde JSON (modo modular o clásico).")
    parser.add_argument("--input", type=Path, required=True, help="Archivo JSON de entrada.")
    parser.add_argument("--output", type=Path, help="Ruta de salida .pptx.")
    parser.add_argument("--validate-only", action="store_true", help="Valida el JSON contra el catálogo de iconos sin escribir .pptx.")
    parser.add_argument("--tipografia", choices=("sap72_brand", "sap72"), help="Fuerza 72 Brand + 72 (predeterminado) o solo 72.")
    args = parser.parse_args()

    spec = json.loads(args.input.read_text(encoding="utf-8"))
    if args.tipografia:
        spec["tipografia"] = args.tipografia
    catalog = sl.load_catalog()
    sl.validate_spec(sl.normalize_spec(spec), catalog)
    if args.validate_only:
        print(f"JSON valido: {args.input}")
        return 0
    if not args.output:
        raise ValueError("Debes indicar --output <archivo.pptx> salvo con --validate-only.")

    prs = sl.render_deck(spec, catalog)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(args.output))
    print(f"Presentacion generada: {args.output} ({len(prs.slides)} diapositivas)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
