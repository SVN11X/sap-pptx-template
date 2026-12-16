"""Verify financial chart, explicit upfront investment, payback math, and EVOLUCION pill WCAG AA contrast."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness as h  # noqa: E402

prs, rep = h.render([
    {
        "tipo": "caso_financiero",
        "subtema": "Caso financiero",
        "titular": "[[USD 5,000]] de ahorro mensual recuperan la inversión en [[8 meses]]",
        "moneda": "USD",
        "titulo_grafico": "Gasto mensual (USD por mes)",
        "actual": {"etiqueta": "Actual", "valor": 15000},
        "propuesta": {"etiqueta": "SAP Cloud", "valor": 10000},
        "inversion_inicial": 40000,
        "palancas": ["Consolidar servidores", "Créditos por consumo", "Alertas al 80 %"],
    },
    {
        "tipo": "pilares",
        "subtema": "Alcance",
        "titular": "Tres olas graduales protegen la operación desde el primer día",
        "columnas": [
            {"estado": "hoy", "titulo": "Piloto", "horizonte": "Sem 1 a 6", "detalle": "Procesos prioritarios sin cortes."},
            {"estado": "escalamiento", "titulo": "Integración", "horizonte": "Sem 7 a 12", "detalle": "APIs y datos gobernados."},
            {"estado": "evolucion", "titulo": "Inteligencia", "horizonte": "Mes 4+", "detalle": "Asistentes de IA empresarial."},
        ],
    },
], mode="propuesta_ejecutiva")

h.assert_clean(rep)
