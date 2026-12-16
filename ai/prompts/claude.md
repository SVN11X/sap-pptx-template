# Prompts listos para Claude (Desktop, Code y Claude para PowerPoint)

## 1. Prompt maestro para generar un deck SAP completo (JSON -> PPTX)

```text
Lee AGENTS.md, brand-kit/brand-tokens.json, ai/prompt-arquitecto-narrativo.md y assets/icons/catalog.json.
Quiero crear una presentación SAP Horizon Executive en español sobre: [DESCRIBIR TEMA, EJ. MIGRACIÓN CLEAN CORE A SAP S/4HANA CLOUD Y SAP BTP].
Sigue las 4 fases del protocolo: hazme primero las 4 preguntas de Fase 1 antes de proponer el guion.
Cuando apruebe la estructura, genera el JSON compatible con ai/esquema-presentacion.json, compílalo con scripts/render_from_json.py y verifica 0 errores con scripts/ux_lint.py.
```

## 2. Prompt para Claude para PowerPoint (usando `sap-kit-completo-<ver>.pptx`)

```text
Usa este archivo sap-kit-completo.pptx como sistema de diseño SAP Horizon Executive (paleta de 12 colores, tipografía 72 Brand / 72, los 12 Slide Masters M01..M12 y los iconos oficiales SAP BTP integrados en las láminas del kit).
Crea una presentación ejecutiva sobre [TEMA SAP] siguiendo Assertion-Evidence, máximo 3 cifras ancla por lámina, cero meta-texto en pantalla y sin usar ";", "—", "•", "·", "~" ni comillas simples.
```

## 3. Prompt para deck de estudio SAP (`aprendizaje_sap`)

```text
Genera un deck de estudio en modo aprendizaje_sap sobre [TEMA DE CERTIFICACIÓN SAP, EJ. SAP BTP SOLUTION ARCHITECT / CLEAN CORE / SAP BUILD].
Usa revelado al clic, comandos reales de btp CLI, árbol de decisión Clean Core, capturas oficiales de assets/photos/collected/ y 2 láminas de repaso rápido (quiz) con respuesta oculta al clic.
```
