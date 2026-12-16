"""Verify all 12 SAP Horizon masters, theme XML colors, and SAP 72 typography."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness as h  # noqa: E402

prs, rep = h.render([
    {
        "tipo": "kpi_heroe",
        "subtema": "Impacto",
        "titular": "SAP S/4HANA reduce [[30 %]] el gasto operativo mensual",
        "pregunta": "¿Es viable migrar sin cortes operativos?",
        "kpis": [
            {"valor": "-30 %", "etiqueta": "Gasto operativo", "evidencia": "De USD 10,000 a USD 7,000 por mes", "color": "verde"},
            {"valor": "2.5x", "etiqueta": "Entregas", "evidencia": "De 10 días a 4 días en piloto", "color": "azul"},
            {"valor": "99.95 %", "etiqueta": "Disponibilidad", "evidencia": "Operación monitoreada", "color": "oscuro"},
        ],
    }
], mode="propuesta_ejecutiva")

h.assert_clean(rep)
names = [lay.name for lay in prs.slide_layouts]
assert len(names) == 12, f"Se esperaban 12 masters, se encontraron {len(names)}"
assert "M01_Cover_Dark" in names and "M12_Decision_Closure" in names
