"""Render a small SAP Horizon deck with sap_layouts and lint it, for the case scripts of this folder."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from sap_pptx import sap_layouts as sl  # noqa: E402
from sap_pptx import ux_lint  # noqa: E402

BOTTOM = 6.33
EMU = 914400


def render(slides, terms=None, closing=None, mode="aprendizaje_sap"):
    spec = {
        "titulo_presentacion": "Prueba SAP Horizon",
        "pie_marca": "Prueba SAP",
        "modo_uso": mode,
        "transiciones": {"modo": "morph_y_fade", "animaciones_progresivas": True, "revelado": "clic" if mode == "aprendizaje_sap" else "cascada"},
        "capitulos": [{"titulo": "Capítulo de prueba", "resumen": "Validación SAP Horizon", "icono": "education"}],
        "terminos": terms or [],
        "laminas": [
            {"tipo": "portada", "titulo": "Prueba [[SAP Horizon]]", "subtitulo": "Render y validación automática", "notas": "Portada."},
            {"tipo": "agenda", "titular": "Un capítulo valida los componentes del sistema SAP", "notas": "Agenda."},
            {"tipo": "portadilla_capitulo", "capitulo": 1, "notas": "Portadilla."},
            *[{**s, "capitulo": 1, "notas": s.get("notas", "Notas de prueba.")} for s in slides],
            {
                "tipo": "cierre",
                "capitulo": 1,
                "titular": "Cierre de la prueba SAP Horizon",
                "conclusion": "Componentes validados sin errores.",
                "decisiones": [{"decision": "Revisar resultado", "responsable": "Equipo SAP", "semana": "Semana 1"}],
                "notas": "Cierre.",
                **(closing or {}),
            },
        ],
    }
    prs = sl.render_deck(spec)
    rep = ux_lint.lint_presentation(prs, "prueba")
    return prs, rep


def slide_of(prs, k):
    """k-th new slide (1-based), after cover, agenda and section break."""
    return list(prs.slides)[2 + k]


def shapes(slide, prefix):
    return [s for s in slide.shapes if s.name.startswith(prefix)]


def box(s):
    return s.left / EMU, s.top / EMU, (s.left + s.width) / EMU, (s.top + s.height) / EMU


def assert_clean(rep):
    assert not rep.errors, "\n".join(map(str, rep.errors))


def assert_inside(slide, prefixes, bottom=BOTTOM):
    for s in slide.shapes:
        if s.name.startswith(prefixes):
            x0, y0, x1, y1 = box(s)
            assert x0 >= 0.6 and x1 <= 12.73 and y0 >= 0.45 and y1 <= bottom + 0.01, f"{s.name} sale del área: {box(s)}"


def expect_error(slides, fragment):
    try:
        render(slides)
    except ValueError as e:
        assert fragment.lower() in str(e).lower(), f"mensaje inesperado: {e}"
        return
    raise AssertionError(f"se esperaba un ValueError con '{fragment}'")
