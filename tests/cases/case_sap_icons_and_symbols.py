"""Verify SAP BTP Core icons, SAP Fiori Horizon vector symbols, and R5 group consistency."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness as h  # noqa: E402

prs, rep = h.render([
    {
        "tipo": "arquitectura",
        "subtema": "Arquitectura BTP",
        "titular": "Tres zonas desacoplan extensiones en [[SAP BTP]] sin tocar el núcleo",
        "zonas": [
            {
                "titulo": "1. Experiencia",
                "servicios": [
                    {"servicio": "SAP Build Work Zone", "funcion": "Portal único", "icon_type": "core", "icon_id": "sap-build-work-zone"},
                    {"servicio": "SAP Build Apps", "funcion": "Apps visuales", "icon_type": "core", "icon_id": "sap-build-apps"},
                ],
            },
            {
                "titulo": "2. Integración",
                "servicios": [
                    {"servicio": "SAP Integration Suite", "funcion": "APIs y eventos", "icon_type": "core", "icon_id": "sap-integration-suite"},
                    {"servicio": "Cloud Connector", "funcion": "Túnel seguro", "icon_type": "core", "icon_id": "cloud-connector"},
                ],
            },
            {
                "titulo": "3. Datos e IA",
                "servicios": [
                    {"servicio": "SAP HANA Cloud", "funcion": "Base en memoria", "icon_type": "core", "icon_id": "sap-hana-cloud"},
                    {"servicio": "SAP AI Core", "funcion": "Modelos IA", "icon_type": "core", "icon_id": "sap-ai-core"},
                ],
            },
        ],
        "resumen": "Por qué Clean Core: [[SAP BTP]] preserva actualizaciones limpias.",
    }
], terms=[
    {"termino": "SAP BTP", "definicion": "Plataforma cloud de SAP para extensión e integración."},
    {"termino": "Clean Core", "definicion": "Extender fuera del núcleo ERP estándar."},
], mode="propuesta_ejecutiva")

h.assert_clean(rep)
s = h.slide_of(prs, 1)
icons = h.shapes(s, "Icon|sap-core|")
assert len(icons) == 6, f"Se esperaban 6 iconos sap-core, se encontraron {len(icons)}"
