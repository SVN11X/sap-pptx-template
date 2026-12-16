# Integración del servidor MCP (`mcp/server.py`)

El repositorio incluye un servidor **MCP (Model Context Protocol)** sobre `stdio` en Python estándar (sin dependencias externas) para que **Claude Desktop**, **Claude Code**, **Cursor**, **VS Code / Copilot** o **Gemini CLI** consulten en vivo el catálogo SAP sin cargar archivos gigantes al contexto.

## Herramientas expuestas (8 tools)

1. `lookup_sap_icon(query)`: Busca servicios SAP BTP (`core`, `category`) y complementos `community` con descripción en español y cuándo usar.
2. `search_sap_fiori_icons(query, limit)`: Busca entre los 160 iconos UI SAP Fiori Horizon incluidos y los 704 disponibles en `sap_horizon`.
3. `get_brand_tokens()`: Devuelve `brand-kit/brand-tokens.json` completo.
4. `get_slide_steering(slide_number)`: Devuelve las reglas de *Note steering* (1..8 o todas).
5. `get_narrative_prompt()`: Devuelve `ai/prompt-arquitecto-narrativo.md`.
6. `list_repository_images(topic)`: Lista los fondos editoriales e imágenes oficiales SAP catalogadas.
7. `get_example_deck_json(variant)`: Devuelve el ejemplo JSON (`ejecutivo`, `estudio` o `clasico`).
8. `get_official_sap_resources(category)`: Devuelve enlaces oficiales verificados de SAP.

## Configuración de ejemplo

Copia [`mcp/mcp-config.example.json`](../mcp/mcp-config.example.json) en tu configuración de cliente MCP:

```json
{
  "mcpServers": {
    "sap-pptx-brand-kit": {
      "command": "python",
      "args": ["mcp/server.py"]
    }
  }
}
```
