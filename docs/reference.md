# Reference: template, Brand Kit and commands

Dual repository: designed both for **people in PowerPoint** and for **AI tools** (**Microsoft Copilot**, **Gemini**, **Claude**, **ChatGPT** and **MCP**), to create executive, technical and study presentations about **SAP S/4HANA Cloud**, **SAP BTP**, **Clean Core** and **SAP Business AI** with the **SAP Horizon Executive 2026** visual grammar (12 real masters M01 to M12, covers and section breaks split 50/50 in **SAP Deep Cobalt `#002A86`** with a halftone matrix of SAP anvils, official **SAP 72 Brand / 72 / 72 Mono** typography, WCAG 2.1 AA contrast, the *Assertion-Evidence* method and official **SAP BTP Solution Diagrams** and **SAP Fiori Horizon** iconography).

> **Trademark and credits notice:** This repository is an independent community template and **is not an official product and is not endorsed by SAP SE**. SAP, SAP S/4HANA, SAP BTP, SAP HANA, SAP Fiori, SAP Build, SAP Datasphere, SAP Analytics Cloud, SAP Cloud ALM and Joule are registered trademarks of SAP SE. Keep the attributions described in [`docs/credits.md`](credits.md).

---

## 1. Step by step setup in Microsoft Copilot Brand Kit

Microsoft 365 Copilot does **not** read GitHub repositories or local folders by link. Everything is uploaded once into the **8 cards** of `https://m365.cloud.microsoft/create/brandkit`.

The subfolders of [`brand-kit/copilot-upload/`](../brand-kit/copilot-upload) come separated and clean, **with no `.md`, `.txt` or `.json` files mixed in**, so you can use **`Ctrl+A`** without errors:

| Card in Copilot | Which folder or file to upload | Exact content |
| :--- | :--- | :--- |
| **1. Templates** | `brand-kit/copilot-upload/01_Templates/` | **1 unified template:** [`plantilla-sap-2026.pptx`](../brand-kit/copilot-upload/01_Templates/plantilla-sap-2026.pptx) (12 real masters M01 to M12 and 24 modular slides that adapt from 6 to 50+ slides). |
| **2. Images** | `brand-kit/copilot-upload/02_Images/` (`Ctrl+A`) | **23 images (`< 10 MB`):** 5 SAP Horizon editorial backgrounds + 18 official diagrams and screenshots from SAP Architecture Center, SAP BTP Solution Diagrams and SAP TechEd 2025. |
| **3. Icons** | `brand-kit/copilot-upload/03_Icons_PNG/` (`Ctrl+A`) | **128 official SAP BTP PNG icons** (`31` `core-*` + `97` `category-*`). *(Optional UI: `03_Icons_UI_SVG/` has **160 SAP Fiori Horizon UI SVG icons** with inline `fill="#556B82"`).* |
| **4. Logos** | Your own logo (transparent `.png`) | **Optional:** upload your company brand first. The reference SAP logos live in [`assets/logos/`](../assets/logos) for use under co-branding rules. |
| **5. Colors** | Manual entry of the 12 colors | Paste each `Color name` and `Hex code` from the table below (identical to `powerpoint_theme_colors` in [`brand-kit/brand-tokens.json`](../brand-kit/brand-tokens.json)). |
| **6. Fonts** | `brand-kit/copilot-upload/05_Fonts/` (`Ctrl+A`) | **12 official static SAP `.ttf` files** (4 `72 Brand` + 6 `72` + 2 `72 Mono`, Apache 2.0, verified without an `fvar` table). |
| **7. Brand voice** | Copy and paste the plain text block | Use the block without Markdown in [`brand-kit/05-voz-y-terminologia.md`](../brand-kit/05-voz-y-terminologia.md). |
| **8. Plugins -> Skills** | `brand-kit/copilot-upload/07_Skills/` | **6 native `.zip` Skills:** `sap-executive-decks.zip`, `sap-learning-study-decks.zip`, `sap-architecture-review.zip`, `sap-finops-business-case.zip`, `sap-slide-auditor-qa.zip` and `sap-visual-assets-guide.zip`. |

### Palette to paste in **5. Colors** (`Color name` + `HEX code`)

The color names are kept in Spanish because you paste them as written.

| Color name | HEX code | Reference and use in SAP presentations |
| :--- | :---: | :--- |
| `Fondo claro 1` | `#FFFFFF` | Pure white (background of content and cards) |
| `Texto oscuro 1` | `#1D2D3E` | SAP Deep Horizon Ink (main text, contrast 14.0:1) |
| `Fondo claro 2` | `#F5F6F7` | SAP Horizon Canvas (non-SAP zones and soft panels) |
| `Texto oscuro 2` | `#475E75` | SAP Slate Secondary (evidence and footer AA+) |
| `Acento 1 (Primario)` | `#0070F2` | SAP Horizon Blue (SAP BTP areas, connectors and series 1) |
| `Acento 2 (Éxito / Positivo)` | `#188918` | SAP Horizon Positive (TCO savings, authentication and series 2) |
| `Acento 3 (Alerta / Foco)` | `#E76500` | SAP Mango Critical (phases, attention and remediation) |
| `Acento 4 (Crítico / Riesgo)` | `#D20A0A` | SAP Negative Red (risks and blockers) |
| `Acento 5 (IA / Joule)` | `#5D36FF` | SAP Joule Indigo (SAP Business AI, Joule and authorization) |
| `Acento 6 (Datos / Teal)` | `#07838F` | SAP Horizon Teal (SAP Datasphere, Business Data Cloud and BI) |
| `Hipervínculo` | `#002A86` | SAP Deep Cobalt (SAP 2026 structural panels and links) |
| `Hipervínculo visitado` | `#475E75` | SAP Slate Secondary (secondary references) |

Extended reference (including L0/L1 zones and semantic connectors): [`brand-kit/01-colores.md`](../brand-kit/01-colores.md).

---

## 2. Direct use in PowerPoint (people)

1. **Install the included official SAP 72 fonts:** open [`assets/fonts/sap-72-brand/`](../assets/fonts/sap-72-brand), [`assets/fonts/sap-72/`](../assets/fonts/sap-72) and [`assets/fonts/sap-72-mono/`](../assets/fonts/sap-72-mono), select all the `.ttf` files, right click -> **Install**.
2. **Open the unified master template:** [`templates/plantilla-sap-2026.pptx`](../templates/plantilla-sap-2026.pptx) or [`templates/plantilla-sap-2026.potx`](../templates/plantilla-sap-2026.potx) (12 real masters `M01_Cover_Dark` to `M12_Decision_Closure` and 24 modular slides generated from [`ai/ejemplo-plantilla-ejecutiva.json`](../ai/ejemplo-plantilla-ejecutiva.json)).
3. **Choose icons and images with judgment:**
   - Core SAP BTP (31 key services): [`assets/icons/core/`](../assets/icons/core) | SAP BTP category (97): [`assets/icons/category/`](../assets/icons/category) | Azure for SAP and community extras (11): [`assets/icons/community/`](../assets/icons/community)
   - SAP Fiori Horizon UI icons (160 vector SVGs): [`assets/icons/sap-icons/svg/`](../assets/icons/sap-icons/svg)
   - Editorial backgrounds and official SAP images (23 files): [`assets/photos/`](../assets/photos)
   - Catalogs with description and when to use: [`docs/catalogo-iconos-sap.md`](catalogo-iconos-sap.md), [`docs/catalogo-sap-icons.md`](catalogo-sap-icons.md) and [`docs/catalogo-imagenes.md`](catalogo-imagenes.md).

---

## 3. Gemini, Claude, ChatGPT and MCP server

- **AI protocol and schema:** [`ai/prompt-arquitecto-narrativo.md`](../ai/prompt-arquitecto-narrativo.md), [`ai/instrucciones-sistema.md`](../ai/instrucciones-sistema.md), [`ai/esquema-presentacion.json`](../ai/esquema-presentacion.json), [`ai/ejemplo-plantilla-ejecutiva.json`](../ai/ejemplo-plantilla-ejecutiva.json) (24 slides), [`ai/ejemplo-presentacion.json`](../ai/ejemplo-presentacion.json) (classic format) and [`ai/ejemplo-estudio-sap.json`](../ai/ejemplo-estudio-sap.json) (`aprendizaje_sap` learning mode).
- **Ready prompts:** [`ai/prompts/copilot-powerpoint.md`](../ai/prompts/copilot-powerpoint.md), [`ai/prompts/claude.md`](../ai/prompts/claude.md) and [`ai/prompts/gemini.md`](../ai/prompts/gemini.md).
- **JSON -> `.pptx` compiler:** `python scripts/render_from_json.py --input ai/ejemplo-estudio-sap.json --output dist/estudio-sap.pptx`.
- **UX linter:** `python scripts/ux_lint.py templates/plantilla-sap-2026.pptx`.
- **MCP stdio server (8 tools):** `python mcp/server.py` (details in [`docs/mcp-integraciones.md`](mcp-integraciones.md)).

---

## 4. The 12 Slide Masters (`M01` to `M12`)

| Master | Use |
| :--- | :--- |
| `M01_Cover_Dark` | SAP 2026 split cover: white editorial left half + Deep Cobalt (`#002A86`) right panel with a halftone matrix of SAP anvils |
| `M02_Section_Break` | 50/50 horizontal section break: white upper half with number and `72 Brand` title + lower band in the deep tone of the chapter with the anvil matrix |
| `M03_Executive_KPI_Hero` | Horizon Sky thesis banner with anvil accent + 3 open typographic columns with top bars and clean dividers |
| `M04_Agenda_Pills` | Split agenda: numbered editorial rows `01..04` with rules on the left + Deep Cobalt column with hollow anvils on the right |
| `M05_Architecture_Flow` | Official SAP BTP L0 diagram (`#EBF8FF` with a Deep Cobalt tab) holding 3 white L1 zones with solid headers and a Teal band |
| `M06_Before_After_Split` | Side by side transformation: neutral current state -> Deep Cobalt chevron `>` -> SAP Sky proposal with delta badges |
| `M07_Layered_Stack_Detail` | Stepped stack of 4 layers from Deep Cobalt to Teal (`01..04`), visual concept, `btp` terminal and specification panel |
| `M08_Financial_Chart` | Comparative bars Slate vs. Deep Cobalt + Sky executive card with a Deep Cobalt header, payback and 3 FinOps levers |
| `M09_Phased_Pillars` | 3 SAP columns with solid headers (`HOY`, `ESCALAMIENTO`, `EVOLUCIÓN` or `ELEGIDO`, `DESCARTADO`, `MEJORA FUTURA`) |
| `M10_Risk_Cards_Grid` | 2x2 cards with an accent side stripe, reviews on click and a Q&A index with a Deep Cobalt side panel and a `Q&A` anvil |
| `M11_Timeline_Roadmap` | Top horizontal ribbon of 4 numbered phases (`01..04`) with vertical deliverable cards aligned below |
| `M12_Decision_Closure` | Deep Cobalt executive header with circular closure + 3 horizontal decision capsules with medallion, owner and week |

---

## 5. Maintenance and validation commands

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

**Further reading:** [`docs/guia-usuario.md`](guia-usuario.md) | [`docs/fuentes-oficiales-sap.md`](fuentes-oficiales-sap.md) | [`docs/guia-diagramas-arquitectura.md`](guia-diagramas-arquitectura.md) | [`docs/metodologia-presentaciones-ejecutivas.md`](metodologia-presentaciones-ejecutivas.md) | [`docs/recursos-oficiales.md`](recursos-oficiales.md) | [`brand-kit/guia-integracion-copilot-brand-kit.md`](../brand-kit/guia-integracion-copilot-brand-kit.md) | [`brand-kit/manual-de-marca-sap.pdf`](../brand-kit/manual-de-marca-sap.pdf).
