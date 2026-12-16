# Ámbito 4: Estilo visual e iconografía (*Visual Styles & Icons*)

Referencia complementaria para la configuración visual del **Kit de marcas de Microsoft Copilot** y diagramación técnica SAP en PowerPoint.

---

> - **Estética general:** Limpia, luminosa y modular (inspirada en **SAP Fiori Horizon** y **SAP BTP Solution Diagrams**). Abundante espacio en blanco (`#FFFFFF`), bordes sutiles (`#D5DADD`) y acentos de color con intención semántica.
> - **Sistema oficial de iconos SAP BTP:** Usa los **31 iconos Core** y **97 iconos de Categoría** provenientes de [`SAP/btp-solution-diagrams`](https://github.com/SAP/btp-solution-diagrams) (Apache 2.0), sin deformarlos ni recolorearlos. Acompaña siempre cada icono con el nombre oficial del servicio SAP debajo o al lado.
> - **Iconos UI SAP Fiori Horizon (`sap-icons`):** Utiliza los **160 iconos vectoriales oficiales de SAP Fiori Horizon** (Apache 2.0, de [`SAP/theming-base-content`](https://github.com/SAP/theming-base-content)) para capítulos, actores, dispositivos, seguridad genérica, FinOps, alertas y navegación. Se dibujan como **formas vectoriales nativas recoloreables** (`scripts/svg_icons.py`) que se funden con el color del capítulo o del texto.
> - **Iconos de capítulo:** Son iconos SAP Fiori Horizon (clave `icono` en `capitulos`), recoloreados según contexto: blanco sobre el color del capítulo en la píldora, color del capítulo sobre círculo tintado en la agenda y sobre círculo blanco en la portadilla.
> - **Iconos comunitarios y de hiperescalador (`community/`):** Contiene los iconos **Azure for SAP** (`azure-center-for-sap`, `azure-monitor-for-sap`, etc.) y variantes vectoriales SAP. Úsalos exclusivamente para infraestructura de hiperescalador o referencia histórica, sin mezclarlos dentro de una misma zona de servicios SAP BTP.
> - **Decoración original:** Los prismas diagonales y degradados son 100 % originales, generados en código (`cover_decoration`, `section_decoration` en `scripts/sap_design.py`), cubiertos por la licencia MIT del repositorio.
> - **Diagramas de arquitectura SAP BTP:** Organiza los flujos de izquierda a derecha (usuarios/canales -> SAP BTP integración/extensibilidad -> núcleo SAP S/4HANA y datos/IA). Agrupa los recursos en áreas L0 (`#EBF8FF` borde `#0070F2`), subcuentas L1 (`#FFFFFF` borde `#1B90FF`) y sistemas no-SAP (`#F5F6F7` borde `#475E75`).

---

## Paquetes listos para Copilot (`copilot-upload/`)

- [`brand-kit/copilot-upload/03_Icons_PNG/`](copilot-upload/03_Icons_PNG): **128 iconos PNG oficiales de SAP BTP** (`31` `core-*.png` + `97` `category-*.png`), listos para seleccionar con `Ctrl+A`.
- [`brand-kit/copilot-upload/03_Icons_UI_SVG/`](copilot-upload/03_Icons_UI_SVG): **160 iconos UI SAP Fiori Horizon SVG** ligeros con atributo `fill="#556B82"` explícito.

Consulta el mapeo completo de servicios en [`docs/catalogo-iconos-sap.md`](../docs/catalogo-iconos-sap.md) y [`docs/catalogo-sap-icons.md`](../docs/catalogo-sap-icons.md).
