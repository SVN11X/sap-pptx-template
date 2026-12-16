# Plantilla PowerPoint y Brand Kit para SAP (Edición Horizon 2026)

Repositorio dual: diseñado tanto para **personas en PowerPoint** como para **herramientas de IA** (**Microsoft Copilot**, **Gemini**, **Claude**, **ChatGPT** y **MCP**), para crear presentaciones ejecutivas, técnicas y de estudio sobre **SAP S/4HANA Cloud**, **SAP BTP**, **Clean Core** y **SAP Business AI** con la gramática visual **SAP Horizon Executive 2026** (12 masters reales M01 a M12, portadas y separadores divididos 50/50 en **SAP Deep Cobalt `#002A86`** con matriz halftone de yunques SAP, tipografía oficial **SAP 72 Brand / 72 / 72 Mono**, contraste WCAG 2.1 AA, metodología *Assertion-Evidence* e iconografía oficial de **SAP BTP Solution Diagrams** y **SAP Fiori Horizon**).

> **Aviso de marca y créditos:** Este repositorio es una plantilla comunitaria independiente y **no es un producto oficial ni cuenta con respaldo de SAP SE**. SAP, SAP S/4HANA, SAP BTP, SAP HANA, SAP Fiori, SAP Build, SAP Datasphere, SAP Analytics Cloud, SAP Cloud ALM y Joule son marcas registradas de SAP SE. Conserva las atribuciones descritas en [`docs/credits.md`](docs/credits.md).

---

## 1. Configuración paso a paso en Microsoft Copilot Brand Kit

Microsoft 365 Copilot **no** lee repositorios de GitHub ni carpetas locales por enlace. Todo se carga una sola vez en las **8 tarjetas** de `https://m365.cloud.microsoft/create/brandkit`.

Las subcarpetas de [`brand-kit/copilot-upload/`](brand-kit/copilot-upload) vienen separadas y limpias **sin archivos `.md`, `.txt` ni `.json` mezclados** para que puedas usar **`Ctrl+A`** sin errores:

| Tarjeta en Copilot | Qué carpeta o archivo subir | Contenido exacto |
| :--- | :--- | :--- |
| **1. Templates** | `brand-kit/copilot-upload/01_Templates/` | **1 plantilla unificada:** [`plantilla-sap-2026.pptx`](brand-kit/copilot-upload/01_Templates/plantilla-sap-2026.pptx) (12 masters reales M01 a M12 y 24 láminas modulares adaptables de 6 a 50+ láminas). |
| **2. Images** | `brand-kit/copilot-upload/02_Images/` (`Ctrl+A`) | **23 imágenes (`< 10 MB`):** 5 fondos editoriales SAP Horizon + 18 diagramas y capturas oficiales de SAP Architecture Center, SAP BTP Solution Diagrams y SAP TechEd 2025. |
| **3. Icons** | `brand-kit/copilot-upload/03_Icons_PNG/` (`Ctrl+A`) | **128 iconos PNG oficiales de SAP BTP** (`31` `core-*` + `97` `category-*`). *(Opcional UI: `03_Icons_UI_SVG/` trae **160 iconos UI SAP Fiori Horizon SVG** con `fill="#556B82"` inline).* |
| **4. Logos** | Logotipo propio (`.png` transparente) | **Opcional:** sube primero tu marca corporativa. Los logotipos referenciales de SAP viven en [`assets/logos/`](assets/logos) para uso bajo reglas de co-branding. |
| **5. Colors** | Ingreso manual de los 12 colores | Pega cada `Color name` y `Hex code` de la tabla de abajo (idéntica a `powerpoint_theme_colors` en [`brand-kit/brand-tokens.json`](brand-kit/brand-tokens.json)). |
| **6. Fonts** | `brand-kit/copilot-upload/05_Fonts/` (`Ctrl+A`) | **12 archivos `.ttf` estáticos oficiales SAP** (4 `72 Brand` + 6 `72` + 2 `72 Mono`, Apache 2.0, verificados sin tabla `fvar`). |
| **7. Brand voice** | Copiar y pegar el bloque en texto plano | Usa el bloque sin Markdown de [`brand-kit/05-voz-y-terminologia.md`](brand-kit/05-voz-y-terminologia.md). |
| **8. Plugins -> Skills** | `brand-kit/copilot-upload/07_Skills/` | **6 Skills nativas `.zip`:** `sap-executive-decks.zip`, `sap-learning-study-decks.zip`, `sap-architecture-review.zip`, `sap-finops-business-case.zip`, `sap-slide-auditor-qa.zip` y `sap-visual-assets-guide.zip`. |

### Paleta para pegar en **5. Colors** (`Color name` + `Código HEX`)

| Color name | Código HEX | Referencia y uso en presentaciones SAP |
| :--- | :---: | :--- |
| `Fondo claro 1` | `#FFFFFF` | Blanco puro (fondo de contenido y tarjetas) |
| `Texto oscuro 1` | `#1D2D3E` | SAP Deep Horizon Ink (texto principal, contraste 14.0:1) |
| `Fondo claro 2` | `#F5F6F7` | SAP Horizon Canvas (zonas no-SAP y paneles suaves) |
| `Texto oscuro 2` | `#475E75` | SAP Slate Secondary (evidencia y pie de página AA+) |
| `Acento 1 (Primario)` | `#0070F2` | SAP Horizon Blue (áreas SAP BTP, conectores y serie 1) |
| `Acento 2 (Éxito / Positivo)` | `#188918` | SAP Horizon Positive (ahorro TCO, autenticación y serie 2) |
| `Acento 3 (Alerta / Foco)` | `#E76500` | SAP Mango Critical (fases, atención y remediación) |
| `Acento 4 (Crítico / Riesgo)` | `#D20A0A` | SAP Negative Red (riesgos y bloqueos) |
| `Acento 5 (IA / Joule)` | `#5D36FF` | SAP Joule Indigo (SAP Business AI, Joule y autorización) |
| `Acento 6 (Datos / Teal)` | `#07838F` | SAP Horizon Teal (SAP Datasphere, Business Data Cloud y BI) |
| `Hipervínculo` | `#002A86` | SAP Deep Cobalt (paneles estructurales SAP 2026 y enlaces) |
| `Hipervínculo visitado` | `#475E75` | SAP Slate Secondary (referencias secundarias) |

Referencia ampliada (incluyendo zonas L0/L1 y conectores semánticos): [`brand-kit/01-colores.md`](brand-kit/01-colores.md).

---

## 2. Uso directo en PowerPoint (personas)

1. **Instala las fuentes oficiales SAP 72 ya incluidas:** abre [`assets/fonts/sap-72-brand/`](assets/fonts/sap-72-brand), [`assets/fonts/sap-72/`](assets/fonts/sap-72) y [`assets/fonts/sap-72-mono/`](assets/fonts/sap-72-mono), selecciona todos los `.ttf`, clic derecho -> **Instalar**.
2. **Abre la plantilla maestra unificada:** [`templates/plantilla-sap-2026.pptx`](templates/plantilla-sap-2026.pptx) o [`templates/plantilla-sap-2026.potx`](templates/plantilla-sap-2026.potx) (12 masters reales `M01_Cover_Dark` a `M12_Decision_Closure` y 24 láminas modulares generadas desde [`ai/ejemplo-plantilla-ejecutiva.json`](ai/ejemplo-plantilla-ejecutiva.json)).
3. **Elige iconos e imágenes con criterio:**
   - Core SAP BTP (31 servicios clave): [`assets/icons/core/`](assets/icons/core) | Categoría SAP BTP (97): [`assets/icons/category/`](assets/icons/category) | Complementarios Azure for SAP y comunidad (11): [`assets/icons/community/`](assets/icons/community)
   - Iconos UI SAP Fiori Horizon (160 SVGs vectoriales): [`assets/icons/sap-icons/svg/`](assets/icons/sap-icons/svg)
   - Fondos editoriales e imágenes oficiales SAP (23 archivos): [`assets/photos/`](assets/photos)
   - Catálogos con descripción y cuándo usar: [`docs/catalogo-iconos-sap.md`](docs/catalogo-iconos-sap.md), [`docs/catalogo-sap-icons.md`](docs/catalogo-sap-icons.md) y [`docs/catalogo-imagenes.md`](docs/catalogo-imagenes.md).

---

## 3. Gemini, Claude, ChatGPT y servidor MCP

- **Protocolo y esquema IA:** [`ai/prompt-arquitecto-narrativo.md`](ai/prompt-arquitecto-narrativo.md), [`ai/instrucciones-sistema.md`](ai/instrucciones-sistema.md), [`ai/esquema-presentacion.json`](ai/esquema-presentacion.json), [`ai/ejemplo-plantilla-ejecutiva.json`](ai/ejemplo-plantilla-ejecutiva.json) (24 láminas), [`ai/ejemplo-presentacion.json`](ai/ejemplo-presentacion.json) (formato clásico) y [`ai/ejemplo-estudio-sap.json`](ai/ejemplo-estudio-sap.json) (modo aprendizaje `aprendizaje_sap`).
- **Prompts listos:** [`ai/prompts/copilot-powerpoint.md`](ai/prompts/copilot-powerpoint.md), [`ai/prompts/claude.md`](ai/prompts/claude.md) y [`ai/prompts/gemini.md`](ai/prompts/gemini.md).
- **Compilador JSON -> `.pptx`:** `python scripts/render_from_json.py --input ai/ejemplo-estudio-sap.json --output dist/estudio-sap.pptx`.
- **Linter UX:** `python scripts/ux_lint.py templates/plantilla-sap-2026.pptx`.
- **Servidor MCP stdio (8 tools):** `python mcp/server.py` (detalle en [`docs/mcp-integraciones.md`](docs/mcp-integraciones.md)).

---

## 4. Los 12 Slide Masters (`M01` a `M12`)

| Master | Uso |
| :--- | :--- |
| `M01_Cover_Dark` | Portada dividida SAP 2026: mitad izquierda blanca editorial + panel derecho Deep Cobalt (`#002A86`) con matriz halftone de yunques SAP |
| `M02_Section_Break` | Separador horizontal 50/50: mitad superior blanca con número y título `72 Brand` + franja inferior en tono profundo del capítulo con matriz de yunques |
| `M03_Executive_KPI_Hero` | Banner de tesis Horizon Sky con acento yunque + 3 columnas tipográficas abiertas con barras superiores y divisores limpios |
| `M04_Agenda_Pills` | Agenda dividida: filas editoriales numeradas `01..04` con filetes a la izquierda + columna Deep Cobalt con yunques huecos a la derecha |
| `M05_Architecture_Flow` | Diagrama oficial SAP BTP L0 (`#EBF8FF` con pestaña Deep Cobalt) conteniendo 3 zonas L1 blancas con encabezados sólidos y franja Teal |
| `M06_Before_After_Split` | Transformación lado a lado: Situación actual neutra -> chevrón Deep Cobalt `>` -> Propuesta SAP Sky con insignias delta |
| `M07_Layered_Stack_Detail` | Pila escalonada de 4 capas Deep Cobalt a Teal (`01..04`), concepto visual, terminal `btp` y panel de especificación |
| `M08_Financial_Chart` | Barras comparativas Slate vs. Deep Cobalt + tarjeta ejecutiva Sky con encabezado Deep Cobalt, payback y 3 palancas FinOps |
| `M09_Phased_Pillars` | 3 columnas SAP con encabezados sólidos (`HOY`, `ESCALAMIENTO`, `EVOLUCIÓN` o `ELEGIDO`, `DESCARTADO`, `MEJORA FUTURA`) |
| `M10_Risk_Cards_Grid` | Tarjetas 2x2 con franja lateral de acento, repasos al clic e índice Q&A con panel lateral Deep Cobalt y yunque `Q&A` |
| `M11_Timeline_Roadmap` | Cinta superior horizontal de 4 fases numeradas (`01..04`) con tarjetas verticales de entregables alineadas debajo |
| `M12_Decision_Closure` | Encabezado ejecutivo Deep Cobalt con cierre circular + 3 cápsulas horizontales de decisión con medallón, responsable y semana |

---

## 5. Comandos de mantenimiento y validación

```bash
python scripts/generate_catalog_docs.py
python scripts/build_template.py
python scripts/export_brand_manual_pdf.py
python scripts/prepare_copilot_upload.py
python scripts/render_from_json.py --input ai/ejemplo-estudio-sap.json --output dist/estudio-sap.pptx
python scripts/ux_lint.py templates/plantilla-sap-2026.pptx
python scripts/inspect_deck.py templates/plantilla-sap-2026.pptx
python scripts/validate_repo.py
python scripts/build_all_in_one_pptx.py --version v1.0.0 --output dist/sap-kit-completo-v1.0.0.pptx
python scripts/build_release_bundles.py --version v1.0.0
```

**Lectura complementaria:** [`docs/guia-usuario.md`](docs/guia-usuario.md) | [`docs/fuentes-oficiales-sap.md`](docs/fuentes-oficiales-sap.md) | [`docs/guia-diagramas-arquitectura.md`](docs/guia-diagramas-arquitectura.md) | [`docs/metodologia-presentaciones-ejecutivas.md`](docs/metodologia-presentaciones-ejecutivas.md) | [`docs/recursos-oficiales.md`](docs/recursos-oficiales.md) | [`brand-kit/guia-integracion-copilot-brand-kit.md`](brand-kit/guia-integracion-copilot-brand-kit.md) | [`brand-kit/manual-de-marca-sap.pdf`](brand-kit/manual-de-marca-sap.pdf).
