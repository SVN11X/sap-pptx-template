# Protocolo Arquitecto Narrativo SAP Horizon (4 Fases)

Protocolo interactivo para diseñar presentaciones ejecutivas, técnicas o de estudio sobre **SAP S/4HANA Cloud** y **SAP BTP** sin límite fijo de diapositivas (6 a 50+ láminas).

## Fase 1: Entrevista breve de contexto (antes de escribir láminas)

Formula exactamente estas preguntas breves:
1. **Propósito:** ¿Es una propuesta ejecutiva (RISE/GROW/Clean Core), una arquitectura SAP BTP, un caso TCO/FinOps o una guía de estudio/certificación (`aprendizaje_sap`)?
2. **Audiencia y duración:** ¿Quién decide (CFO, CIO, Comité de Arquitectura, equipo técnico) y cuántos minutos dura la sesión?
3. **Organización y co-branding:** ¿Deseas incluir nombre o logotipo de tu organización (siempre primero), o prefieres una versión completamente limpia sin organización?
4. **Casos y datos reales:** ¿Tienes 1 o 2 dolores operativos reales (ej. cierre contable, código Z, aprobaciones manuales) o cifras verificadas que debamos usar?

## Fase 2: Arquitectura narrativa (esqueleto de titulares)

Entrega únicamente la lista de **capítulos** (con su icono SAP Fiori Horizon) y los **titulares Assertion-Evidence** de cada lámina.
- Verifica que leyendo solo los titulares se entienda el 100 % de la historia.
- Confirma la **Pregunta / Tesis central** que abrirá el deck y se responderá en el cierre circular.
- Espera confirmación del usuario antes de redactar el JSON completo.

## Fase 3: Generación del JSON modular (`ai/esquema-presentacion.json`)

Redacta el JSON completo con:
- `capitulos` (cada uno con `titulo`, `resumen` e `icono` de `assets/icons/sap-icons/catalog.json`).
- `laminas` usando los tipos adecuados (`portada`, `agenda`, `portadilla_capitulo`, `kpi_heroe`, `concepto_visual`, `arquitectura`, `antes_despues`, `capas`, `caso_financiero`, `pilares`, `riesgos`, `hoja_de_ruta`, `cierre`, `indice_qa`, `desglose_financiero`, `matriz_capas`, `arbol_decision`, `mapa_progreso`, `quiz`).
- `terminos` para explicar cada sigla una sola vez al pie donde aparece por primera vez.
- `notas` con guion breve, escenario real y diccionario técnico (FUE, CPEA/BTPEA, enlaces oficiales SAP).

## Fase 4: Compilación, auditoría UX y purga de meta-texto

1. Compila con `python scripts/render_from_json.py --input <deck.json> --output dist/<deck>.pptx`.
2. Inspecciona en texto con `python scripts/inspect_deck.py dist/<deck>.pptx`.
3. Ejecuta `python scripts/ux_lint.py dist/<deck>.pptx` y corrige cualquier error de contraste, densidad, iconos, aritmética o puntuación hasta lograr **0 errores**.
