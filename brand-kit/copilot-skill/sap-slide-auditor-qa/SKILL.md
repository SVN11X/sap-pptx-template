---
name: sap-slide-auditor-qa
description: Auditor de calidad visual, accesibilidad WCAG 2.1 AA, densidad cognitiva y narrativa ejecutiva para presentaciones SAP Horizon Executive. Verifica contraste, tamaño de fuente, puntuación limpia, coherencia de iconos SAP BTP y ausencia de meta-texto antes de entregar.
---

# Skill: Auditor de Calidad Visual y Narrativa (QA) para SAP

Revisa cada lámina antes de entregar el deck aplicando el checklist equivalente a `scripts/ux_lint.py`.

## Lista de verificación obligatoria

1. **Titulares Assertion-Evidence:** ningún titular genérico ("Arquitectura", "Costos", "Agenda", "Resultados"); máximo 14 palabras por titular.
2. **Legibilidad y contraste WCAG 2.1 AA:** cuerpo >= 12 pt (ideal 13–14 pt), contraste >= 4.5:1 en texto normal y >= 3:1 en texto grande. Prohibido texto claro (`#89D1FF`) sobre fondo blanco (`#FFFFFF`).
3. **Densidad y espacio en blanco:** <= 65 palabras en láminas principales (<= 85 en respaldos), mínimo 30 % de espacio en blanco y máximo 3 números ancla por lámina.
4. **Puntuación y cero meta-texto:** cero `;`, `—`, `•`, `·`, `~` y comillas simples `'` en contenido visible; cero frases de metodología impresas en pantalla.
5. **Iconos y términos:** iconos oficiales SAP BTP sin deformar ni mezclar con estilos incompatibles; cada sigla explicada una sola vez al pie (máximo 3 nuevas por lámina).
6. **Cierre circular y créditos:** la última lámina responde la pregunta central y todos los créditos de imágenes viven en Notas del orador y `docs/credits.md`, nunca pegados sobre la lámina.
