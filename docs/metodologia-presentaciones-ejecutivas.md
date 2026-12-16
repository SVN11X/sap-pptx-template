# Metodología de presentaciones ejecutivas SAP Horizon (*Assertion-Evidence*)

Este documento resume las reglas narrativas obligatorias aplicadas por `scripts/sap_layouts.py` y verificadas por `scripts/ux_lint.py`.

## 1. Titulares como hallazgos (*Assertion-Evidence*)

- Cada titular declara una conclusión o resultado concreto en voz activa (máximo **14 palabras**).
- Resalta 2 o 3 palabras clave con `[[...]]` (color del capítulo) o `{{...}}` (verde positivo).
- **Prohibido:** titulares genéricos como *"Agenda"*, *"Arquitectura"*, *"Costos"*, *"Seguridad"* o *"Conclusiones"*.

## 2. Regla de los 5 segundos y densidad

- Mínimo **30 %** de espacio en blanco en láminas de contenido y **50 %** en portada y portadillas.
- Límite de palabras en cuerpo: **<= 65 palabras** en láminas principales, **<= 85** en respaldos Q&A y **<= 130** en láminas de repaso (`quiz`).
- Máximo **3 números ancla** por lámina, siempre acompañados de su referencia comparativa (*Antes vs. Después* o *Meta vs. Real*).

## 3. Escenario vs. Diccionario (Notas del orador)

- **Escenario (lámina visible):** conclusión, evidencia visual, arquitectura limpia y decisiones.
- **Diccionario (Notas del orador):** guion hablado, supuestos FUE / CPEA / BTPEA, tablas extensas, cálculos exactos, etiquetas `EJEMPLO A PERSONALIZAR` y créditos de imágenes.

## 4. Siglas al pie sin lámina de glosario

- Las siglas y términos en inglés (`BTP`, `TCO`, `Clean Core`, `IAS`, `OData`, `BTPEA`, `cTMS`) se definen en la clave `terminos` del JSON.
- Cada término aparece **una sola vez** como nota discreta al pie de la primera lámina donde se menciona (máximo 3 por lámina, nunca en portada ni cierre).

## 5. Cierre circular y anexo Q&A

- La pregunta o tesis central presentada en el Capítulo 1 se responde explícitamente en `M12_Decision_Closure` junto con **3 decisiones inmediatas**, responsable y semana objetivo.
- El anexo Q&A arranca con un índice navegable (`indice_qa`) y cada respaldo `R1..Rn` incluye botones fijos **`◂ Índice Q&A`** y **`◂ Cierre`**.
