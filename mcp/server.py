#!/usr/bin/env python3
"""Servidor MCP stdio sin dependencias externas para sap-pptx-template."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SAP_CATALOG_PATH = ROOT / "assets" / "icons" / "catalog.json"
UI_CATALOG_PATH = ROOT / "assets" / "icons" / "sap-icons" / "catalog.json"
UI_LIST_PATH = ROOT / "assets" / "icons" / "sap-icons" / "sap-icons-horizon.list"
BRAND_TOKENS_PATH = ROOT / "brand-kit" / "brand-tokens.json"
PROMPT_PATH = ROOT / "ai" / "prompt-arquitecto-narrativo.md"
EXAMPLE_JSON_PATH = ROOT / "ai" / "ejemplo-presentacion.json"
EXAMPLE_STUDY_JSON_PATH = ROOT / "ai" / "ejemplo-estudio-sap.json"
EXAMPLE_TEMPLATE_JSON_PATH = ROOT / "ai" / "ejemplo-plantilla-ejecutiva.json"
IMAGES_MANIFEST_PATH = ROOT / "assets" / "photos" / "manifest.json"

PROTOCOL_VERSION = "2024-11-05"
SERVER_INFO = {"name": "sap-pptx-brand-kit", "version": "1.0.0"}

OFFICIAL_SAP_RESOURCES: dict[str, list[dict[str, str]]] = {
    "documentacion": [
        {"title": "SAP Help Portal", "url": "https://help.sap.com/", "use": "Documentación técnica oficial de SAP S/4HANA, SAP BTP, SAP Integration Suite y SAP Build."},
        {"title": "SAP Business Accelerator Hub", "url": "https://api.sap.com/", "use": "Catálogo oficial de APIs liberadas, eventos de negocio y paquetes de integración Clean Core."},
        {"title": "SAP BTP CLI Reference", "url": "https://help.sap.com/docs/btp/sap-business-technology-platform/account-administration-using-sap-btp-command-line-interface-btp-cli", "use": "Referencia oficial de comandos `btp` para automatización y Notas del orador."},
        {"title": "SAP Road Map Explorer", "url": "https://roadmaps.sap.com/", "use": "Verificar disponibilidad de capacidades planeadas antes de comprometer fechas."},
    ],
    "precios_y_planes": [
        {"title": "SAP Discovery Center Estimator", "url": "https://discovery-center.cloud.sap/estimator", "use": "Estimador oficial de costos Pay-As-You-Go, CPEA y BTPEA por servicio SAP BTP."},
        {"title": "SAP Discovery Center Service Catalog", "url": "https://discovery-center.cloud.sap/services", "use": "Disponibilidad por hiperescalador, planes gratuitos (Free Tier) y requisitos de cada servicio."},
        {"title": "RISE with SAP y GROW with SAP", "url": "https://www.sap.com/products/erp/rise.html", "use": "Alcance oficial de ofertas de transformación a SAP S/4HANA Cloud."},
    ],
    "aprendizaje": [
        {"title": "SAP Learning", "url": "https://learning.sap.com/", "use": "Rutas oficiales gratuitas de capacitación y preparación de certificaciones SAP."},
        {"title": "SAP Learning Certifications", "url": "https://learning.sap.com/certifications", "use": "Exámenes oficiales (SAP BTP Solution Architect, Clean Core, S/4HANA, ABAP Cloud)."},
        {"title": "SAP Developers Tutorials", "url": "https://developers.sap.com/tutorial-navigator.html", "use": "Tutoriales prácticos paso a paso con SAP BTP Trial y SAP Build."},
    ],
    "arquitectura": [
        {"title": "SAP Architecture Center", "url": "https://architecture.learning.sap.com/", "use": "Arquitecturas de referencia oficiales, Golden Paths y North Star Architecture."},
        {"title": "SAP BTP Solution Diagrams", "url": "https://github.com/SAP/btp-solution-diagrams", "use": "Guía oficial de colores L0/L1, conectores semánticos e iconos SVG/draw.io (Apache 2.0)."},
        {"title": "SAP Application Extension Methodology", "url": "https://help.sap.com/docs/btp/sap-business-technology-platform/sap-application-extension-methodology", "use": "Marco oficial para decidir entre extensibilidad in-app y side-by-side Clean Core."},
    ],
    "seguridad_y_sla": [
        {"title": "SAP Trust Center", "url": "https://www.sap.com/about/trust-center.html", "use": "Seguridad, privacidad, certificaciones ISO/SOC/GDPR y acuerdos de disponibilidad (SLAs)."},
        {"title": "SAP Cloud Status", "url": "https://www.sap.com/about/trust-center/cloud-service-status.html", "use": "Disponibilidad en vivo y estado de servicios cloud de SAP."},
    ],
    "marca_e_iconos": [
        {"title": "SAP Fiori Design Guidelines (Horizon)", "url": "https://experience.sap.com/fiori-design-web/", "use": "Principios visuales, tokens de color Horizon y accesibilidad WCAG."},
        {"title": "SAP Theming Base Content", "url": "https://github.com/SAP/theming-base-content", "use": "Tokens oficiales `sap_horizon`, fuentes 72 / 72 Mono y 704 iconos SVG (Apache 2.0)."},
        {"title": "SAP Icon Explorer", "url": "https://sdk.openui5.org/test-resources/sap/m/demokit/iconExplorer/webapp/index.html", "use": "Buscador interactivo de iconos SAP Fiori Horizon."},
    ],
}

TOOLS = [
    {
        "name": "lookup_sap_icon",
        "description": "Busca un servicio o icono oficial SAP BTP (31 Core + 97 Categoría) o complemento Azure/comunidad (11) en assets/icons/catalog.json con descripción y cuándo usar.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Nombre, slug o alias del servicio SAP (ej. HANA, Datasphere, Joule, Integration Suite, CAP, Kyma, Cloud ALM)."}
            },
            "required": ["query"],
        },
    },
    {
        "name": "search_sap_fiori_icons",
        "description": "Busca iconos vectoriales UI de SAP Fiori Horizon en los 160 incluidos y en el índice completo de 704 símbolos oficiales.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Palabra clave o concepto UI (ej. shield, s4hana, ai, currency, flag, education)."},
                "limit": {"type": "integer", "default": 15},
            },
            "required": ["query"],
        },
    },
    {
        "name": "get_brand_tokens",
        "description": "Devuelve brand-kit/brand-tokens.json completo: 12 colores SAP Horizon, zonas L0/L1, conectores semánticos, escala tipográfica 72 Brand / 72 / 72 Mono y reglas de narrativa.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "get_slide_steering",
        "description": "Devuelve las instrucciones de Note steering para una diapositiva específica (1 a 8) o todas si es 0.",
        "inputSchema": {
            "type": "object",
            "properties": {"slide_number": {"type": "integer", "default": 0}},
        },
    },
    {
        "name": "get_narrative_prompt",
        "description": "Devuelve el protocolo completo ai/prompt-arquitecto-narrativo.md en 4 fases para diseñar presentaciones SAP Horizon.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "list_repository_images",
        "description": "Lista los fondos editoriales SAP Horizon y diagramas/capturas oficiales SAP catalogados en assets/photos/manifest.json.",
        "inputSchema": {
            "type": "object",
            "properties": {"topic": {"type": "string", "description": "Filtro opcional por tema (ej. Clean Core, AI, BTP, Portadas)."}},
        },
    },
    {
        "name": "get_example_deck_json",
        "description": "Devuelve uno de los JSON de ejemplo validados ('ejecutivo', 'estudio' o 'clasico').",
        "inputSchema": {
            "type": "object",
            "properties": {"variant": {"type": "string", "enum": ["ejecutivo", "estudio", "clasico"], "default": "ejecutivo"}},
        },
    },
    {
        "name": "get_official_sap_resources",
        "description": "Devuelve enlaces oficiales de SAP (documentación, Discovery Center, aprendizaje, arquitectura, seguridad y marca).",
        "inputSchema": {
            "type": "object",
            "properties": {"category": {"type": "string", "description": "Categoría opcional o vacío para todas."}},
        },
    },
]


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def tool_lookup_sap_icon(query: str) -> dict[str, Any]:
    q = query.strip().lower()
    cat = _load_json(SAP_CATALOG_PATH)
    hits = []
    for bucket, icon_type in (("core_icons", "core"), ("category_icons", "category"), ("community_icons", "community")):
        for item in cat.get(bucket, []):
            hay = " ".join([item["id"], item["name"], *item.get("aliases", []), item.get("description_es", "")]).lower()
            if q in hay:
                hits.append({"icon_type": icon_type, **item})
    return {"query": query, "count": len(hits), "matches": hits[:25]}


def tool_search_sap_fiori_icons(query: str, limit: int = 15) -> dict[str, Any]:
    q = query.strip().lower()
    ui = _load_json(UI_CATALOG_PATH)
    bundled = [
        item for item in ui.get("bundled_icons", [])
        if q in f"{item['id']} {item['domain']} {item['usage_es']}".lower()
    ]
    all_names = [line.strip() for line in UI_LIST_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]
    bundled_ids = {i["id"] for i in ui.get("bundled_icons", [])}
    extra = [n for n in all_names if q in n.lower() and n not in bundled_ids][:limit]
    return {"query": query, "bundled_matches": bundled[:limit], "additional_available_in_horizon": extra}


def tool_get_brand_tokens() -> Any:
    return _load_json(BRAND_TOKENS_PATH)


def tool_get_slide_steering(slide_number: int = 0) -> Any:
    steering = _load_json(BRAND_TOKENS_PATH).get("note_steering", [])
    if slide_number:
        return [s for s in steering if s.get("slide") == slide_number]
    return steering


def tool_get_narrative_prompt() -> dict[str, str]:
    return {"path": "ai/prompt-arquitecto-narrativo.md", "content": PROMPT_PATH.read_text(encoding="utf-8")}


def tool_list_repository_images(topic: str = "") -> dict[str, Any]:
    manifest = _load_json(IMAGES_MANIFEST_PATH)
    q = topic.strip().lower()
    items = manifest.get("editorial_backgrounds", []) + manifest.get("collected_sap_official", [])
    if q:
        items = [it for it in items if q in f"{it['title']} {it['topic']} {it['when_to_use']}".lower()]
    return {"count": len(items), "images": items}


def tool_get_example_deck_json(variant: str = "ejecutivo") -> Any:
    mapping = {
        "ejecutivo": EXAMPLE_TEMPLATE_JSON_PATH,
        "estudio": EXAMPLE_STUDY_JSON_PATH,
        "clasico": EXAMPLE_JSON_PATH,
    }
    return _load_json(mapping.get(variant, EXAMPLE_TEMPLATE_JSON_PATH))


def tool_get_official_sap_resources(category: str = "") -> Any:
    if category and category in OFFICIAL_SAP_RESOURCES:
        return {category: OFFICIAL_SAP_RESOURCES[category]}
    return OFFICIAL_SAP_RESOURCES


def handle_request(req: dict[str, Any]) -> dict[str, Any] | None:
    method = req.get("method")
    req_id = req.get("id")
    params = req.get("params") or {}

    if method == "notifications/initialized":
        return None
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO,
            },
        }
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments") or {}
        dispatch = {
            "lookup_sap_icon": lambda: tool_lookup_sap_icon(args.get("query", "")),
            "search_sap_fiori_icons": lambda: tool_search_sap_fiori_icons(args.get("query", ""), int(args.get("limit", 15))),
            "get_brand_tokens": tool_get_brand_tokens,
            "get_slide_steering": lambda: tool_get_slide_steering(int(args.get("slide_number", 0))),
            "get_narrative_prompt": tool_get_narrative_prompt,
            "list_repository_images": lambda: tool_list_repository_images(args.get("topic", "")),
            "get_example_deck_json": lambda: tool_get_example_deck_json(args.get("variant", "ejecutivo")),
            "get_official_sap_resources": lambda: tool_get_official_sap_resources(args.get("category", "")),
        }
        if name not in dispatch:
            return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Tool desconocida: {name}"}}
        payload = dispatch[name]()
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {"content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False, indent=2)}]},
        }
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Método no soportado: {method}"}}


def main() -> int:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
            resp = handle_request(req)
            if resp is not None:
                sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
                sys.stdout.flush()
        except Exception as exc:
            err = {"jsonrpc": "2.0", "id": None, "error": {"code": -32603, "message": str(exc)}}
            sys.stdout.write(json.dumps(err, ensure_ascii=False) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
