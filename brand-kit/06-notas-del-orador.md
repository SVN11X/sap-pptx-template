# Ámbito 6: Notas del orador (*Note steering* + Diccionario técnico)

Las Notas del orador cumplen una doble función en este repositorio:

1. **Note steering para Microsoft Copilot:** Indican qué estructura visual debe mantener cada lámina.
2. **Separación Escenario vs. Diccionario:** Guardan los parámetros finos, supuestos CPEA/BTPEA, equivalentes FUE, regiones de hiperescalador y fórmulas fuera de la pantalla para mantener cada lámina debajo de 3 cifras ancla y legible en 5 segundos.

La plantilla maestra unificada ([`templates/plantilla-sap-2026.pptx`](../templates/plantilla-sap-2026.pptx)) ya trae estas instrucciones integradas (sin meta-texto en pantalla).

| Diapositiva | Instrucción exacta para Copilot en las Notas del orador |
| :--- | :--- |
| **1. Portada** | *"Incluir siempre al inicio. Portada M01_Cover_Dark sobre `#0F1D2E`. Tu logotipo primero, sin alterar proporciones. Título de máximo 2 líneas orientado al resultado con SAP."* |
| **2. Gancho inmediato y Tesis central** | *"Titular Assertion-Evidence. Mostrar impacto antes que teoría, recuadro con la Pregunta/Tesis central y máximo 3 números ancla comparados (Antes vs. Después / Meta vs. Real). Guardar parámetros FUE y CPEA en Notas del orador."* |
| **3. Arquitectura de referencia SAP BTP** | *"Titular como conclusión. Flujo izquierda a derecha con iconos oficiales SAP BTP dentro de áreas L0/L1, micro-justificación Clean Core y siglas explicadas al pie en su primera mención."* |
| **4. Comparativa (Actual vs. S/4HANA + SAP BTP)** | *"Titular como conclusión. Estructura Antes vs. Después con máximo 4 criterios aplicando Dato -> Significado -> Impacto y delta claro."* |
| **5. Seguridad y Gobierno** | *"Titular como conclusión. Organizar en 4 capas (Identidad/IAS, Red/Private Link, Secretos/Credential Store, Auditoría/Cloud Logging) con viñetas de máximo 12 palabras."* |
| **6. Costos, TCO y FinOps** | *"Titular declarando ahorro y retorno. Usar gráfico de barras limpio, nunca circulares ni 3D. Costo en `#0070F2` y ahorro en `#188918`. Incluir inversión inicial, payback y fecha; dejar supuestos CPEA/FUE en Notas del orador."* |
| **7. Hoja de ruta de implementación** | *"Titular como conclusión. Línea de tiempo con 4 fases secuenciales (Descubrimiento, Piloto Clean Core, Extensión/Migración, Operación Cloud ALM) y entregables concretos."* |
| **8. Cierre circular y Próximos pasos** | *"Incluir siempre al final. Responder directamente la Tesis central (cierre circular) y listar 3 decisiones inmediatas con responsable y semana objetivo más créditos oficiales en notas."* |
