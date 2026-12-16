#!/usr/bin/env python3
"""Genera docs/catalogo-iconos-sap.md, docs/catalogo-sap-icons.md, docs/catalogo-imagenes.md y docs/credits.md desde los catálogos JSON."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICONS_CATALOG = ROOT / "assets" / "icons" / "catalog.json"
UI_CATALOG = ROOT / "assets" / "icons" / "sap-icons" / "catalog.json"
PHOTOS_MANIFEST = ROOT / "assets" / "photos" / "manifest.json"
DOCS_DIR = ROOT / "docs"


def write_lf(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.replace("\r\n", "\n"), encoding="utf-8", newline="\n")


def build_sap_icons_doc(cat: dict) -> str:
    core = cat.get("core_icons", [])
    category = cat.get("category_icons", [])
    community = cat.get("community_icons", [])
    lines = [
        "# Catálogo oficial de iconos SAP BTP y complementos (2026)",
        "",
        f"Generado automáticamente desde [`assets/icons/catalog.json`](../assets/icons/catalog.json). Incluye **{len(core)} iconos Core**, **{len(category)} servicios de Categoría** provenientes de `SAP/btp-solution-diagrams` (Apache 2.0) y **{len(community)} iconos complementarios** (Azure for SAP y badges vectoriales).",
        "",
        "## Política de uso",
        "",
        f"- **Sistema predeterminado:** {cat['policy']['default_system']}.",
        f"- **Etiquetado:** {cat['policy']['label_rule']}",
        f"- **Coherencia por zona:** {cat['policy']['style_group_rule']}",
        "",
        f"## 1. Iconos Core SAP BTP ({len(core)} servicios clave)",
        "",
        "| ID (`icon_id`) | Nombre oficial | Alias | Qué es | Cuándo usar |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for it in core:
        aliases = ", ".join(it.get("aliases", [])) or "-"
        lines.append(f"| `{it['id']}` | **{it['name']}** | {aliases} | {it['description_es']} | {it['when_to_use']} |")

    lines += [
        "",
        f"## 2. Servicios adicionales SAP BTP: Categoría ({len(category)} iconos)",
        "",
        "| ID (`icon_id`) | Nombre oficial | Archivo PNG | Cuándo usar |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for it in category:
        lines.append(f"| `{it['id']}` | **{it['name']}** | `{it['png']}` | {it['when_to_use']} |")

    lines += [
        "",
        f"## 3. Complementarios: Azure for SAP y comunidad ({len(community)} iconos)",
        "",
        "| ID (`icon_id`) | Nombre | Qué es | Cuándo usar |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for it in community:
        lines.append(f"| `{it['id']}` | **{it['name']}** | {it['description_es']} | {it['when_to_use']} |")

    return "\n".join(lines) + "\n"


def build_ui_icons_doc(ui: dict) -> str:
    items = ui.get("bundled_icons", [])
    lines = [
        "# Catálogo de iconos UI SAP Fiori Horizon (`sap-icons`)",
        "",
        f"Generado automáticamente desde [`assets/icons/sap-icons/catalog.json`](../assets/icons/sap-icons/catalog.json). Incluye **{len(items)} iconos vectoriales SVG curados** (de un universo de {ui.get('total_available_symbols', 704)} iconos oficiales en `SAP/theming-base-content`, Apache 2.0).",
        "",
        f"- **Política:** {ui['policy']['usage_rule']}",
        "- **Renderizado en PowerPoint:** `scripts/svg_icons.py` dibuja cada icono como forma vectorial nativa recoloreable.",
        "",
        "| ID (`icono`) | Dominio | Cuándo usar | Archivo SVG |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for it in items:
        lines.append(f"| `{it['id']}` | {it['domain']} | {it['usage_es']} | `{it['svg']}` |")
    return "\n".join(lines) + "\n"


def build_images_doc(manifest: dict) -> str:
    ed = manifest.get("editorial_backgrounds", [])
    col = manifest.get("collected_sap_official", [])
    lines = [
        "# Catálogo de fondos editoriales e imágenes SAP",
        "",
        f"Generado automáticamente desde [`assets/photos/manifest.json`](../assets/photos/manifest.json). Total: **{len(ed)} fondos editoriales** y **{len(col)} diagramas y capturas oficiales SAP**.",
        "",
        "> **Regla de créditos:** nunca imprimas líneas de crédito sobre las láminas; colócalas en las Notas del orador y en [`docs/credits.md`](../docs/credits.md).",
        "",
        f"## 1. Fondos editoriales y portada ({len(ed)} archivos)",
        "",
        "| Archivo | Tema | Dimensiones | Cuándo usar | Licencia |",
        "| :--- | :--- | :---: | :--- | :--- |",
    ]
    for it in ed:
        lines.append(f"| `{it['path']}` | {it['topic']} | {it['width']}x{it['height']} | {it['when_to_use']} | {it['license']} |")

    lines += [
        "",
        f"## 2. Diagramas y capturas oficiales SAP ({len(col)} archivos)",
        "",
        "| Archivo | Tema | Dimensiones | Cuándo usar | Autor / Licencia |",
        "| :--- | :--- | :---: | :--- | :--- |",
    ]
    for it in col:
        lines.append(f"| `{it['path']}` | {it['topic']} | {it['width']}x{it['height']} | {it['when_to_use']} | {it['author']} ({it['license']}) |")

    return "\n".join(lines) + "\n"


def build_credits_md(cat: dict, ui: dict, manifest: dict) -> str:
    lines = [
        "# Créditos, licencias y atribuciones (`docs/credits.md`)",
        "",
        "> **Aviso de marca:** Este repositorio es una plantilla comunitaria independiente y **no es un producto oficial ni cuenta con respaldo de SAP SE**. SAP, SAP S/4HANA, SAP BTP, SAP HANA, SAP Fiori, SAP Build, SAP Datasphere, SAP Analytics Cloud, SAP Cloud ALM y Joule son marcas registradas de SAP SE. Coloca siempre tu marca primero al utilizar co-branding.",
        "",
        "## 1. Código, plantilla y gráficos decorativos originales",
        "",
        "- **Motor de renderizado, linter UX, servidor MCP, prismas decorativos y fondos editoriales originales:** Licencia **MIT** ([`LICENSE`](../LICENSE)).",
        "",
        "## 2. Tipografías oficiales SAP (Apache License 2.0)",
        "",
        "- **72 Brand** (`assets/fonts/sap-72-brand/`): proveniente de [`SAP/btp-solution-diagrams`](https://github.com/SAP/btp-solution-diagrams), Licencia Apache 2.0.",
        "- **72 y 72 Mono** (`assets/fonts/sap-72/`, `assets/fonts/sap-72-mono/`): provenientes de [`SAP/theming-base-content`](https://github.com/SAP/theming-base-content), Licencia Apache 2.0.",
        "- **Fuentes de iconos SAP** (`SAP-icons.ttf`, `SAP-icons-TNT.ttf`, `BusinessSuiteInAppSymbols.ttf` en `assets/fonts/sap-icon-fonts/`): provenientes de [`SAP/theming-base-content`](https://github.com/SAP/theming-base-content), Licencia Apache 2.0.",
        "",
        "## 3. Iconografía",
        "",
        f"- **Iconos oficiales de servicios SAP BTP ({len(cat.get('core_icons', []))} Core + {len(cat.get('category_icons', []))} Categoría):** [`SAP/btp-solution-diagrams`](https://github.com/SAP/btp-solution-diagrams), Licencia Apache 2.0.",
        f"- **Iconos UI SAP Fiori Horizon ({len(ui.get('bundled_icons', []))} SVGs incluidos de {ui.get('total_available_symbols', 704)}):** [`SAP/theming-base-content`](https://github.com/SAP/theming-base-content), Licencia Apache 2.0.",
        f"- **Iconos complementarios Azure for SAP y comunidad ({len(cat.get('community_icons', []))}):** archivos provistos en `assets/icons/community/` (Microsoft Azure Architecture Icons y SVG Repo).",
        "- **Logotipos referenciales SAP (`assets/logos/`):** ver detalle en [`assets/logos/README-LICENSE.txt`](../assets/logos/README-LICENSE.txt).",
        "",
        "## 4. Documentos de referencia en `docs/references/`",
        "",
        "- `SAP_BTP_Solution_Diagram_Templates_and_Shapes_v1_public.pptx`: SAP SE (términos de uso incluidos en la diapositiva 3 del propio archivo).",
        "- `StakeholderMatrix.pdf`: SAP AppHaus (Architecture Thinking Mindset / Explore Phase).",
        "",
        "## 5. Imágenes y diagramas incluidos (`assets/photos/`)",
        "",
        "| Archivo | Título | Autor | Licencia | Fuente |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for group in ("editorial_backgrounds", "collected_sap_official"):
        for it in manifest.get(group, []):
            lines.append(f"| `{it['path']}` | {it['title']} | {it['author']} | {it['license']} | {it['source_url']} |")
    return "\n".join(lines) + "\n"


def main() -> int:
    cat = json.loads(ICONS_CATALOG.read_text(encoding="utf-8"))
    ui = json.loads(UI_CATALOG.read_text(encoding="utf-8"))
    manifest = json.loads(PHOTOS_MANIFEST.read_text(encoding="utf-8"))

    write_lf(DOCS_DIR / "catalogo-iconos-sap.md", build_sap_icons_doc(cat))
    write_lf(DOCS_DIR / "catalogo-sap-icons.md", build_ui_icons_doc(ui))
    write_lf(DOCS_DIR / "catalogo-imagenes.md", build_images_doc(manifest))
    write_lf(ROOT / "docs" / "credits.md", build_credits_md(cat, ui, manifest))
    print("Generados: docs/catalogo-iconos-sap.md, docs/catalogo-sap-icons.md, docs/catalogo-imagenes.md y docs/credits.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
