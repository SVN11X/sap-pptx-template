"""Verify SAP learning mode: decision tree, btp CLI terminal, and quiz reveal on click."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness as h  # noqa: E402

prs, rep = h.render([
    {
        "tipo": "arbol_decision",
        "subtema": "Árbol Clean Core",
        "titular": "Dos preguntas separan extensibilidad [[in-app]] de [[side-by-side]]",
        "arbol": {
            "pregunta": "¿Solo añade un campo ligero en una pantalla estándar?",
            "si": {"respuesta": "Key User In-App", "detalle": "Usa campos personalizados en el ERP.", "icono": "s4hana", "color": "azul"},
            "no": {"respuesta": "SAP Build en BTP", "detalle": "Desacopla apps y flujos fuera del núcleo.", "icono": "workflow-tasks", "color": "verde"},
        },
    },
    {
        "tipo": "concepto_visual",
        "subtema": "CLI btp",
        "titular": "Dos comandos de [[btp CLI]] listan subcuentas y derechos",
        "visual": {"terminal": ["$ btp login --url https://cli.btp.cloud.sap", "$ btp list accounts/subaccount"]},
        "pasos": [
            {"titulo": "1. Sesión", "detalle": "Autentica el usuario en la cuenta global.", "icono": "key"},
            {"titulo": "2. Listado", "detalle": "Consulta subcuentas activas por región.", "icono": "list"},
        ],
        "hallazgo": "automatizar cuentas reduce errores entre entornos.",
    },
    {
        "tipo": "quiz",
        "subtema": "Repaso",
        "titular": "Repaso rápido: túnel seguro hacia sistemas locales",
        "pregunta": "¿Qué componente conecta SAP BTP con un sistema local sin abrir puertos entrantes?",
        "alternativas": [
            {"letra": "A", "texto": "Exponer el servidor directo a Internet."},
            {"letra": "B", "texto": "Usar SAP Cloud Connector con túnel saliente.", "correcta": True},
        ],
        "explicacion": "SAP Cloud Connector abre un túnel saliente seguro hacia la subcuenta.",
    },
], terms=[
    {"termino": "BTP", "definicion": "SAP Business Technology Platform."},
], mode="aprendizaje_sap")

h.assert_clean(rep)
