#!/usr/bin/env python3
"""Construye los paquetes de distribución en dist/releases/ para GitHub Releases."""

from __future__ import annotations

import argparse
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_ROOT = ROOT / "dist" / "releases"


def write_zip(zip_path: Path, entries: list[tuple[Path, str]]) -> None:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for src, arc in entries:
            if src.is_file():
                zf.write(src, arc)


def collect_dir(base: Path, prefix: str, exts: set[str] | None = None) -> list[tuple[Path, str]]:
    out: list[tuple[Path, str]] = []
    if not base.exists():
        return out
    for p in sorted(base.rglob("*")):
        if not p.is_file():
            continue
        if exts and p.suffix.lower() not in exts:
            continue
        out.append((p, f"{prefix}/{p.relative_to(base).as_posix()}"))
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Empaqueta los bundles de Release SAP Horizon.")
    parser.add_argument("--version", default="v1.0.0", help="Versión del release (ej. v1.0.0).")
    args = parser.parse_args()
    ver = args.version
    OUT_ROOT.mkdir(parents=True, exist_ok=True)

    # 1. All-in-one PPTX
    all_in_one = OUT_ROOT / f"sap-kit-completo-{ver}.pptx"
    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "build_all_in_one_pptx.py"), "--version", ver, "--output", str(all_in_one)],
        check=True,
    )

    # 2. Copilot Brand Kit ZIP
    copilot_entries = collect_dir(ROOT / "brand-kit" / "copilot-upload", "copilot-upload")
    for extra in ("README.md", "docs/credits.md", "LICENSE", "brand-kit/manual-de-marca-sap.pdf", "brand-kit/guia-integracion-copilot-brand-kit.md"):
        p = ROOT / extra
        if p.exists():
            copilot_entries.append((p, extra))
    write_zip(OUT_ROOT / f"sap-copilot-brand-kit-{ver}.zip", copilot_entries)

    # 3. Humano PowerPoint ZIP
    human_entries = [
        (ROOT / "templates" / "plantilla-sap-2026.pptx", "plantilla-sap-2026.pptx"),
        (ROOT / "templates" / "plantilla-sap-2026.potx", "plantilla-sap-2026.potx"),
        (ROOT / "brand-kit" / "manual-de-marca-sap.pdf", "manual-de-marca-sap.pdf"),
        (ROOT / "README.md", "README.md"),
        (ROOT / "docs" / "credits.md", "docs/credits.md"),
        (ROOT / "LICENSE", "LICENSE"),
    ]
    human_entries += collect_dir(ROOT / "assets" / "fonts", "fonts")
    human_entries += collect_dir(ROOT / "assets" / "icons" / "core", "icons/core", {".png", ".svg"})
    human_entries += collect_dir(ROOT / "assets" / "icons" / "category", "icons/category", {".png", ".svg"})
    human_entries += collect_dir(ROOT / "assets" / "icons" / "sap-icons" / "svg", "icons/sap-icons", {".svg"})
    human_entries += collect_dir(ROOT / "assets" / "photos", "photos", {".png", ".jpg", ".jpeg"})
    human_entries += collect_dir(ROOT / "docs", "docs", {".md"})
    write_zip(OUT_ROOT / f"sap-pptx-humano-{ver}.zip", human_entries)

    # 4. IA Pack (Gemini / Claude / ChatGPT)
    ia_entries = collect_dir(ROOT / "ai", "ai")
    ia_entries += collect_dir(ROOT / "scripts", "scripts", {".py"})
    ia_entries += collect_dir(ROOT / "brand-kit", "brand-kit", {".md", ".json"})
    ia_entries += collect_dir(ROOT / "docs", "docs", {".md"})
    ia_entries += [(ROOT / "AGENTS.md", "AGENTS.md"), (ROOT / "docs" / "credits.md", "docs/credits.md"), (ROOT / "LICENSE", "LICENSE")]
    write_zip(OUT_ROOT / f"sap-ia-pack-gemini-claude-{ver}.zip", ia_entries)

    # 5. MCP Server ZIP
    mcp_entries = collect_dir(ROOT / "mcp", "mcp")
    mcp_entries += [
        (ROOT / "assets" / "icons" / "catalog.json", "assets/icons/catalog.json"),
        (ROOT / "assets" / "icons" / "sap-icons" / "catalog.json", "assets/icons/sap-icons/catalog.json"),
        (ROOT / "assets" / "icons" / "sap-icons" / "sap-icons-horizon.list", "assets/icons/sap-icons/sap-icons-horizon.list"),
        (ROOT / "assets" / "photos" / "manifest.json", "assets/photos/manifest.json"),
        (ROOT / "brand-kit" / "brand-tokens.json", "brand-kit/brand-tokens.json"),
        (ROOT / "docs" / "mcp-integraciones.md", "docs/mcp-integraciones.md"),
        (ROOT / "docs" / "credits.md", "docs/credits.md"),
        (ROOT / "LICENSE", "LICENSE"),
    ]
    write_zip(OUT_ROOT / f"sap-mcp-server-{ver}.zip", mcp_entries)

    notes = (
        f"# Release {ver} — SAP Horizon Executive PPTX & Brand Kit\n\n"
        f"- **`sap-kit-completo-{ver}.pptx`**: kit todo-en-uno para Claude para PowerPoint y herramientas sin `.zip`.\n"
        f"- **`sap-copilot-brand-kit-{ver}.zip`**: carpetas limpias listas para `Ctrl+A` en Microsoft Copilot Brand Kit.\n"
        f"- **`sap-pptx-humano-{ver}.zip`**: plantilla `.pptx` + `.potx`, fuentes oficiales SAP 72, iconos SAP BTP y guías.\n"
        f"- **`sap-ia-pack-gemini-claude-{ver}.zip`**: esquema JSON, prompts, compilador `render_from_json.py` y linter `ux_lint.py`.\n"
        f"- **`sap-mcp-server-{ver}.zip`**: servidor MCP stdio con 9 herramientas de consulta para agentes.\n"
    )
    (OUT_ROOT / "RELEASE_NOTES.md").write_text(notes, encoding="utf-8", newline="\n")
    print(f"Release bundles creados en {OUT_ROOT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
