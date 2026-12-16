# Guía de usuario (`sap-pptx-template`)

Esta guía explica cómo usar la plantilla tanto en **PowerPoint manual** como en flujos automatizados con **JSON -> `.pptx`**, **Microsoft Copilot Brand Kit**, **Claude**, **Gemini** y **MCP**.

## 1. Instalación rápida (PowerPoint en Windows o macOS)

1. Instala las **12 fuentes `.ttf` estáticas oficiales SAP** (licencia Apache 2.0):
   - [`assets/fonts/sap-72-brand/`](../assets/fonts/sap-72-brand) (`72Brand-Regular`, `Medium`, `Bold`, `Black`)
   - [`assets/fonts/sap-72/`](../assets/fonts/sap-72) (`72-Regular`, `Semibold`, `Bold`, `Italic`, `BoldItalic`, `Light`)
   - [`assets/fonts/sap-72-mono/`](../assets/fonts/sap-72-mono) (`72Mono-Regular`, `Bold`)
2. Abre [`templates/plantilla-sap-2026.pptx`](../templates/plantilla-sap-2026.pptx) o haz doble clic en [`templates/plantilla-sap-2026.potx`](../templates/plantilla-sap-2026.potx) para crear una copia limpia.
3. En **Inicio -> Nueva diapositiva** dispones de los **12 masters reales (`M01_Cover_Dark` a `M12_Decision_Closure`)**.

## 2. Flujo automatizado desde JSON (Python)

Requisitos: Python 3.11+ con `python-pptx`, `lxml`, `pillow`, `fonttools`, `pypdf` y `jsonschema`.

```bash
# Regenerar catálogos y CREDITS.md
python scripts/generate_catalog_docs.py

# Construir la plantilla maestra (.pptx y .potx)
python scripts/build_template.py

# Renderizar una presentación personalizada desde JSON
python scripts/render_from_json.py --input ai/ejemplo-estudio-sap.json --output dist/estudio-sap.pptx

# Revisar cada lámina en texto (1 línea por lámina, ahorra tokens)
python scripts/inspect_deck.py templates/plantilla-sap-2026.pptx

# Ejecutar el linter UX (contraste, densidad, iconos, aritmética, puntuación)
python scripts/ux_lint.py templates/plantilla-sap-2026.pptx

# Preparar carpetas limpias para Copilot Brand Kit
python scripts/prepare_copilot_upload.py

# Validación integral del repositorio
python scripts/validate_repo.py
```

## 3. Selección de iconos e imágenes

- **Servicios SAP BTP:** consulta [`docs/catalogo-iconos-sap.md`](catalogo-iconos-sap.md) (31 Core + 97 Categoría + 11 complementarios Azure/comunidad).
- **Iconos UI SAP Fiori Horizon (capítulos y pasos):** consulta [`docs/catalogo-sap-icons.md`](catalogo-sap-icons.md) (160 SVGs vectoriales recoloreables).
- **Imágenes y diagramas:** consulta [`docs/catalogo-imagenes.md`](catalogo-imagenes.md) (5 fondos editoriales + 18 diagramas y capturas oficiales SAP).

## 4. Exportación a PDF y vista previa visual

- `python scripts/export_brand_manual_pdf.py` regenera [`brand-kit/manual-de-marca-sap.pdf`](../brand-kit/manual-de-marca-sap.pdf) desde el HTML con Microsoft Edge/Chrome headless.
- En Windows con PowerPoint instalado, `python scripts/preview_deck.py templates/plantilla-sap-2026.pptx` genera hojas de contacto PNG y `python scripts/snap_slideshow.py` captura cada clic de animación.
