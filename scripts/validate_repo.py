#!/usr/bin/env python3
"""Valida el repositorio sap-pptx-template: fuentes TTF estaticas SAP 72, iconos SAP BTP y Horizon,
fotos con checksum, 6 Skills, plantilla con 12 masters SAP Horizon Executive, JSON->PPTX,
linter UX (scripts/ux_lint.py), PDF, POTX, servidor MCP y enlaces Markdown."""

from __future__ import annotations

import hashlib
import json
import re
import struct
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from fontTools.ttLib import TTFont
from pptx import Presentation
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from sap_pptx import sap_layouts as sl  # noqa: E402
from sap_pptx import svg_icons as si  # noqa: E402
from sap_pptx import ux_lint  # noqa: E402

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

EXPECTED_SKILLS = [
    "sap-architecture-review",
    "sap-executive-decks",
    "sap-finops-business-case",
    "sap-learning-study-decks",
    "sap-slide-auditor-qa",
    "sap-visual-assets-guide",
]
EXPECTED_72_BRAND_TTFS = [
    "72Brand-Regular.ttf",
    "72Brand-Medium.ttf",
    "72Brand-Bold.ttf",
    "72Brand-Black.ttf",
]
EXPECTED_72_TTFS = [
    "72-Regular.ttf",
    "72-Semibold.ttf",
    "72-Bold.ttf",
    "72-Italic.ttf",
    "72-BoldItalic.ttf",
    "72-Light.ttf",
]
EXPECTED_72_MONO_TTFS = [
    "72Mono-Regular.ttf",
    "72Mono-Bold.ttf",
]
FORBIDDEN_VISIBLE_METATEXT = [
    "[Tu Organización]",
    "[Tu Logotipo Primero]",
    "[DD/MM/2026]",
    "Regla de 3 Números Ancla",
    "viven en Notas del orador",
    "Core (4 colores)",
]
FORBIDDEN_SLIDE_CHARS = [";", "\u2014", "\u2022", "\u00b7", "'", "\u2018", "\u2019", "~"]


def is_static_ttf(path: Path) -> tuple[bool, str]:
    data = path.read_bytes()
    if len(data) < 12:
        return False, "archivo TTF truncado"
    sfnt, num_tables = struct.unpack(">4sH", data[:6])
    if sfnt not in (b"\x00\x01\x00\x00", b"OTTO"):
        return False, f"cabecera SFNT invalida ({sfnt!r})"
    tags = {data[12 + i * 16 : 16 + i * 16].decode("ascii", errors="replace") for i in range(num_tables)}
    if "fvar" in tags:
        return False, "es una fuente variable (contiene tabla fvar)"
    if len(data) >= 10 * 1024 * 1024:
        return False, "supera el limite de 10 MB"
    ft = TTFont(str(path), lazy=True)
    fam = ft["name"].getDebugName(1)
    if not fam:
        return False, "falta nameID=1 (Font Family)"
    return True, "ok"


def check_json_files(errors: list[str]) -> tuple[dict, dict]:
    json_paths = [
        ROOT / "brand-kit" / "brand-tokens.json",
        ROOT / "assets" / "icons" / "catalog.json",
        ROOT / "assets" / "icons" / "sap-icons" / "catalog.json",
        ROOT / "assets" / "photos" / "manifest.json",
        ROOT / "ai" / "esquema-presentacion.json",
        ROOT / "ai" / "ejemplo-plantilla-ejecutiva.json",
        ROOT / "ai" / "ejemplo-presentacion.json",
        ROOT / "ai" / "ejemplo-estudio-sap.json",
        ROOT / "mcp" / "mcp-config.example.json",
    ]
    loaded: dict[Path, dict] = {}
    for p in json_paths:
        if not p.exists():
            errors.append(f"Falta archivo JSON obligatorio: {p.relative_to(ROOT)}")
            continue
        try:
            loaded[p] = json.loads(p.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"JSON invalido en {p.relative_to(ROOT)}: {exc}")

    return loaded.get(ROOT / "brand-kit" / "brand-tokens.json", {}), loaded.get(ROOT / "assets" / "icons" / "catalog.json", {})


def check_fonts(errors: list[str]) -> None:
    checks = [
        (ROOT / "assets" / "fonts" / "sap-72-brand", EXPECTED_72_BRAND_TTFS),
        (ROOT / "assets" / "fonts" / "sap-72", EXPECTED_72_TTFS),
        (ROOT / "assets" / "fonts" / "sap-72-mono", EXPECTED_72_MONO_TTFS),
    ]
    for folder, names in checks:
        for fname in names:
            p = folder / fname
            if not p.exists():
                errors.append(f"Falta fuente estatica: {p.relative_to(ROOT)}")
                continue
            ok, msg = is_static_ttf(p)
            if not ok:
                errors.append(f"Fuente invalida {p.relative_to(ROOT)}: {msg}")


def check_assets(catalog: dict, errors: list[str]) -> None:
    for bucket in ("core_icons", "category_icons", "community_icons"):
        for item in catalog.get(bucket, []):
            for key in ("png", "svg"):
                p = ROOT / item[key]
                if not p.exists():
                    errors.append(f"Falta activo de icono ({bucket}/{item['id']}): {item[key]}")

    ui_ids = si.catalog_ids()
    if len(ui_ids) < 100:
        errors.append(f"Muy pocos iconos SAP Fiori Horizon UI ({len(ui_ids)})")
    for iid in sorted(ui_ids):
        try:
            _, contours = si.load_icon(iid)
            if not contours:
                errors.append(f"Icono SAP Horizon vacio: {iid}")
        except Exception as exc:
            errors.append(f"Error cargando icono SAP Horizon {iid}: {exc}")

    manifest = json.loads((ROOT / "assets" / "photos" / "manifest.json").read_text(encoding="utf-8"))
    for group in ("editorial_backgrounds", "collected_sap_official"):
        for it in manifest.get(group, []):
            p = ROOT / it["path"]
            if not p.exists():
                errors.append(f"Falta imagen declarada en manifest.json: {it['path']}")
                continue
            if p.stat().st_size >= 10 * 1024 * 1024:
                errors.append(f"Imagen supera 10 MB: {it['path']}")
            actual_sha = hashlib.sha256(p.read_bytes()).hexdigest()
            if it.get("sha256") and actual_sha != it["sha256"]:
                errors.append(f"SHA-256 desactualizado en manifest.json para {it['path']}")


def check_pdf_and_potx(errors: list[str]) -> None:
    pdf_path = ROOT / "brand-kit" / "manual-de-marca-sap.pdf"
    if not pdf_path.exists():
        errors.append("Falta brand-kit/manual-de-marca-sap.pdf")
    else:
        reader = PdfReader(str(pdf_path))
        if len(reader.pages) < 1:
            errors.append("manual-de-marca-sap.pdf no tiene paginas")

    potx_path = ROOT / "templates" / "plantilla-sap-2026.potx"
    if not potx_path.exists():
        errors.append("Falta templates/plantilla-sap-2026.potx")
    else:
        with zipfile.ZipFile(potx_path, "r") as zf:
            ct = zf.read("[Content_Types].xml").decode("utf-8", errors="replace")
            if "presentationml.template.main+xml" not in ct:
                errors.append("plantilla-sap-2026.potx no tiene Content Type POTX nativo")


def check_pptx(path: Path, label: str, errors: list[str]) -> None:
    if not path.exists():
        errors.append(f"Falta {label}: {path.relative_to(ROOT)}")
        return
    prs = Presentation(str(path))
    layout_names = [lay.name for lay in prs.slide_layouts]
    expected_masters = [
        "M01_Cover_Dark", "M02_Section_Break", "M03_Executive_KPI_Hero", "M04_Agenda_Pills",
        "M05_Architecture_Flow", "M06_Before_After_Split", "M07_Layered_Stack_Detail", "M08_Financial_Chart",
        "M09_Phased_Pillars", "M10_Risk_Cards_Grid", "M11_Timeline_Roadmap", "M12_Decision_Closure",
    ]
    for m in expected_masters:
        if m not in layout_names:
            errors.append(f"{label}: falta master {m}")

    for idx, slide in enumerate(prs.slides, 1):
        for shp in slide.shapes:
            if not shp.has_text_frame:
                continue
            if shp.name.startswith(("Link ", "Credits line", "!!Footer", "Terminal code", "Code box", "!!Quiz source")):
                continue
            txt = shp.text_frame.text
            for bad in FORBIDDEN_VISIBLE_METATEXT:
                if bad in txt:
                    errors.append(f"{label} slide {idx}: meta-texto prohibido '{bad}'")
            for ch in FORBIDDEN_SLIDE_CHARS:
                if ch in txt:
                    errors.append(f"{label} slide {idx} ({shp.name}): caracter prohibido {ch!r}")

    rep = ux_lint.lint_presentation(prs, str(path))
    for err in rep.errors:
        errors.append(f"ux_lint ({label}): {err}")


def check_examples_and_template(catalog: dict, errors: list[str]) -> None:
    check_pptx(ROOT / "templates" / "plantilla-sap-2026.pptx", "plantilla-sap-2026.pptx", errors)
    with tempfile.TemporaryDirectory(prefix="sap_val_") as tmp:
        for rel in ("ai/ejemplo-plantilla-ejecutiva.json", "ai/ejemplo-presentacion.json", "ai/ejemplo-estudio-sap.json"):
            p = ROOT / rel
            if not p.exists():
                continue
            try:
                spec = json.loads(p.read_text(encoding="utf-8"))
                prs = sl.render_deck(spec, catalog)
                out = Path(tmp) / f"{p.stem}.pptx"
                prs.save(str(out))
                check_pptx(out, rel, errors)
            except Exception as exc:
                errors.append(f"Error renderizando {rel}: {exc}")


def check_copilot_upload(errors: list[str]) -> None:
    up = ROOT / "brand-kit" / "copilot-upload"
    rules = {
        "01_Templates": {".pptx"},
        "02_Images": {".png", ".jpg", ".jpeg"},
        "03_Icons_PNG": {".png"},
        "03_Icons_UI_SVG": {".svg"},
        "05_Fonts": {".ttf"},
        "07_Skills": {".zip"},
    }
    for sub, allowed in rules.items():
        d = up / sub
        if not d.exists():
            errors.append(f"Falta carpeta copilot-upload/{sub}")
            continue
        files = [f for f in d.iterdir() if f.is_file()]
        if not files:
            errors.append(f"Carpeta vacia: copilot-upload/{sub}")
        for f in files:
            if f.suffix.lower() not in allowed:
                errors.append(f"Extension no permitida en copilot-upload/{sub}: {f.name}")

    skills_zips = {f.stem for f in (up / "07_Skills").glob("*.zip")} if (up / "07_Skills").exists() else set()
    for sk in EXPECTED_SKILLS:
        if not (ROOT / "brand-kit" / "copilot-skill" / sk / "SKILL.md").exists():
            errors.append(f"Falta SKILL.md para {sk}")
        if sk not in skills_zips:
            errors.append(f"Falta ZIP en copilot-upload/07_Skills/: {sk}.zip")


def check_mcp_server(errors: list[str]) -> None:
    req = "\n".join([
        json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}),
        json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}),
        json.dumps({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "lookup_sap_icon", "arguments": {"query": "HANA"}}}),
        json.dumps({"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "search_sap_fiori_icons", "arguments": {"query": "shield"}}}),
    ]) + "\n"
    proc = subprocess.run(
        [sys.executable, str(ROOT / "mcp" / "server.py")],
        input=req,
        text=True,
        capture_output=True,
        timeout=15,
        check=False,
    )
    if proc.returncode != 0:
        errors.append(f"mcp/server.py fallo (rc={proc.returncode}): {proc.stderr.strip()}")
        return
    lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
    if len(lines) != 4:
        errors.append(f"mcp/server.py devolvio {len(lines)} respuestas en lugar de 4")
        return
    r2 = json.loads(lines[1])
    if len(r2.get("result", {}).get("tools", [])) < 8:
        errors.append("mcp/server.py devolvio menos de 8 tools")
    r3 = json.loads(lines[2])
    if "sap-hana-cloud" not in r3.get("result", {}).get("content", [{}])[0].get("text", ""):
        errors.append("mcp/server.py lookup_sap_icon('HANA') no encontro sap-hana-cloud")


def check_markdown_links(errors: list[str]) -> None:
    md_files = list(ROOT.glob("*.md"))
    for folder in ("brand-kit", "docs", "ai"):
        base = ROOT / folder
        if base.exists():
            md_files.extend(base.rglob("*.md"))
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = target.split("#", 1)[0]
            if not clean:
                continue
            resolved = (md.parent / clean).resolve()
            if not resolved.exists():
                errors.append(f"Enlace roto en {md.relative_to(ROOT)}: {target}")


def main() -> int:
    errors: list[str] = []
    _, catalog = check_json_files(errors)
    check_fonts(errors)
    if catalog:
        check_assets(catalog, errors)
        check_examples_and_template(catalog, errors)
    check_pdf_and_potx(errors)
    check_copilot_upload(errors)
    check_mcp_server(errors)
    check_markdown_links(errors)

    if errors:
        print(f"VALIDACION FALLIDA ({len(errors)} errores):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("VALIDACION EXITOSA: 0 errores en fuentes, iconos, fotos, plantilla, ejemplos, ux_lint, PDF, POTX, Copilot upload, MCP y enlaces.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
