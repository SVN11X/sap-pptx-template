[Read this page in English](README.en.md)

# Plantilla PowerPoint para SAP

Una plantilla de presentaciones sobre productos de SAP, con diseños, iconos y letras listos para usar.

> Es una plantilla de la comunidad. **No es un producto oficial de SAP SE ni cuenta con su respaldo.** Las marcas de SAP pertenecen a SAP SE ([créditos](docs/credits.md)).

![Tres formas de usar la plantilla: a mano en PowerPoint, con un asistente de IA o con un programa que lee un archivo.](docs/images/three-ways.es.svg)

## La idea en un minuto

El viernes presentas a tu jefatura un cambio en un sistema SAP. Tienes las ideas, pero cada lámina te toma tiempo: buscar iconos, alinear cajas y elegir colores.

Con esta plantilla:

1. **📂 Abre** el archivo en PowerPoint.
2. **🧩 Elige** uno de sus 12 diseños, como la portada, el antes y después o el plan por fases.
3. **✍️ Escribe** tu contenido y agrega los iconos de SAP que incluye.
4. **✅ Revisa** el resultado antes de enviarlo.

## Palabras que vas a encontrar

| Palabra | Qué significa |
| --- | --- |
| Plantilla | Un archivo con el diseño hecho, donde tú pones el contenido. |
| SAP | La empresa que hace programas de gestión para otras empresas. |
| Asistente de IA | Un programa que escribe a partir de lo que le pides, como Copilot o Claude. |
| JSON | Un archivo de texto con datos ordenados, que un programa puede leer. |
| Terminal | La ventana donde se dan órdenes escritas al computador. |

## Inicio rápido

**Sin programar.** Descarga [la plantilla](templates/plantilla-sap-2026.pptx) e instala las letras de las carpetas [72 Brand](assets/fonts/sap-72-brand), [72](assets/fonts/sap-72) y [72 Mono](assets/fonts/sap-72-mono). Abre el archivo: trae 24 láminas de ejemplo para copiar y cambiar.

**Con un programa.** Necesitas [Git](https://git-scm.com/downloads) y [Python](https://www.python.org/downloads/) 3.11 o superior. Escribe esto en una terminal:

```bash
git clone https://github.com/SVN11X/sap-pptx-template
cd sap-pptx-template
python -m pip install -e .
python scripts/render_from_json.py --input ai/ejemplo-estudio-sap.json --output dist/estudio-sap.pptx
```

El programa responde con la ruta del archivo creado:

```text
Presentacion generada: ...estudio-sap.pptx (19 diapositivas)
```

## Un paso más: qué pasa por dentro

![Escribes el contenido en un archivo, un programa arma la presentación y otro programa la revisa.](docs/images/how-it-works.es.svg)

Escribes el contenido en un archivo JSON y un programa arma las láminas con los diseños de la plantilla. Otro programa revisa cosas como el contraste, la cantidad de texto y los iconos:

```bash
python scripts/ux_lint.py templates/plantilla-sap-2026.pptx
```

El repositorio también trae instrucciones para asistentes de IA y un servidor MCP. MCP es una forma estándar de que un asistente use herramientas de tu equipo.

## Para profundizar

| Si quieres | Lee |
| --- | --- |
| Ver los 12 diseños, los colores, Copilot y todos los comandos | [Referencia (en inglés)](docs/reference.md) |
| Usar la plantilla paso a paso | [Guía de usuario](docs/guia-usuario.md) |
| Elegir un icono | [Catálogo de iconos](docs/catalogo-iconos-sap.md) |
| Conectar un asistente de IA | [Integraciones MCP](docs/mcp-integraciones.md) |

## Contribuir

Abre una tarea en la pestaña Issues del repositorio. Las reglas para los cambios están en [AGENTS.md](AGENTS.md).

## Licencia

El código y la plantilla usan la licencia [MIT](LICENSE), que permite usarlos y modificarlos. Las letras, los iconos y las imágenes de SAP tienen sus propias condiciones, descritas en los [créditos](docs/credits.md).
