# How It Works

Status: draft.

## Main Flow

1. Design tokens live in `brand-kit/brand-tokens.json` (`powerpoint_theme_colors`, `diagram_zones`, `diagram_connectors`, and `executive_design_system`).
2. `src/sap_pptx/sap_design.py` loads those tokens, measures real glyph widths from the static SAP `72 Brand` / `72` / `72 Mono` `.ttf` files via `fontTools`, checks WCAG 2.1 AA contrast, and draws shapes and SAP Horizon prism graphics.
3. `src/sap_pptx/svg_icons.py` converts single-path SAP Fiori Horizon SVGs (`assets/icons/sap-icons/svg/`) into native recolorable PowerPoint freeform vector shapes.
4. `src/sap_pptx/sap_layouts.py` normalizes and validates a JSON deck spec (modular `laminas` or classic `diapositivas`), builds the 12 Slide Masters (`M01_Cover_Dark` to `M12_Decision_Closure`), renders every slide, injects first-mention term footnotes and speaker-note credits, and attaches OOXML transitions/animations via `src/sap_pptx/pptx_motion.py`.
5. `src/sap_pptx/ux_lint.py` audits any rendered `.pptx` or `.json` against contrast (WCAG 2.1 AA), density, acronym footnotes, icon group consistency, financial payback math, overlap, and credits placement.
6. CLI entrypoints in `scripts/` compile templates (`scripts/build_template.py`), render custom decks (`scripts/render_from_json.py`), inspect slides as one-line text (`scripts/inspect_deck.py`), prepare clean Copilot folders (`scripts/prepare_copilot_upload.py`), regenerate catalog docs (`scripts/generate_catalog_docs.py`), and run full repository checks (`scripts/validate_repo.py`).

```mermaid
flowchart LR
    Tokens["brand-kit/brand-tokens.json"] --> Design["src/sap_pptx/sap_design.py"]
    Spec["ai/*.json"] --> Layouts["src/sap_pptx/sap_layouts.py"]
    Icons["assets/icons/"] --> Layouts
    Design --> Layouts
    Layouts --> PPTX["templates/plantilla-sap-2026.pptx"]
    PPTX --> Lint["src/sap_pptx/ux_lint.py"]
    PPTX --> Copilot["brand-kit/copilot-upload/"]
```

## Where to Start Reading

- Visual system and palette: `brand-kit/brand-tokens.json` and `src/sap_pptx/sap_design.py`.
- Layout renderer and master builder: `src/sap_pptx/sap_layouts.py`.
- Quality rules: `src/sap_pptx/ux_lint.py` and `scripts/validate_repo.py`.
- Agent query server: `mcp/server.py`.

## How to Run and Verify

```bash
python scripts/generate_catalog_docs.py
python scripts/build_template.py
python scripts/prepare_copilot_upload.py
python -m unittest discover -s tests
python scripts/validate_repo.py
```

## Not Covered

- PowerPoint desktop rendering previews (`scripts/preview_deck.py`, `scripts/snap_slideshow.py`, `scripts/pdf_text.py`) require Microsoft PowerPoint on Windows and are not run in Linux CI.
- Local source archives placed in `raw-sources/` are ignored by Git.
