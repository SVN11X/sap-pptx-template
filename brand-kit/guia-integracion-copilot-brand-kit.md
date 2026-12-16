# Guía de integración en Microsoft Copilot Brand Kit (SAP Horizon 2026)

Microsoft 365 Copilot **no** lee repositorios de GitHub ni carpetas locales por enlace. Todos los activos se suben una sola vez en las **8 tarjetas** de `https://m365.cloud.microsoft/create/brandkit`.

> **Kit Personal vs. Kit Corporativo:** si no tienes rol de *Brand Manager*, puedes crear, compartir (**Share**) y publicar (**Publish**) el Brand Kit como **Personal** sin permisos de administrador TI.

## Preparación automática

Ejecuta en el repositorio:

```bash
python scripts/build_template.py
python scripts/prepare_copilot_upload.py
```

Esto regenera `brand-kit/copilot-upload/` con carpetas 100 % limpias (sin `.md`, `.txt` ni `.json` mezclados) para usar `Ctrl+A` sin errores.

## Mapa 1 a 1 con las 8 tarjetas de Copilot Brand Kit

| # | Tarjeta en Copilot | Carpeta o origen | Contenido exacto |
| :-: | :--- | :--- | :--- |
| 1 | **Templates** | `brand-kit/copilot-upload/01_Templates/` | `plantilla-sap-2026.pptx` (12 masters M01 a M12, 24 láminas modulares) |
| 2 | **Images** | `brand-kit/copilot-upload/02_Images/` (`Ctrl+A`) | Fondos editoriales SAP Horizon + diagramas y capturas oficiales SAP (`< 10 MB`) |
| 3 | **Icons** | `brand-kit/copilot-upload/03_Icons_PNG/` (`Ctrl+A`) | 128 iconos PNG oficiales de SAP BTP (`core-*` y `category-*`). Opcional UI: `03_Icons_UI_SVG/` (160 SVGs SAP Fiori Horizon con `fill="#556B82"`) |
| 4 | **Logos** | Logotipo propio (`.png` transparente) | Sube primero tu logotipo corporativo. Los logotipos SAP referenciales están en `assets/logos/` (usar solo con reglas de co-branding) |
| 5 | **Colors** | Tabla de [`brand-kit/01-colores.md`](01-colores.md) | Los 12 colores del tema SAP Horizon Executive (`Color name` + `Hex code`) |
| 6 | **Fonts** | `brand-kit/copilot-upload/05_Fonts/` (`Ctrl+A`) | 12 fuentes `.ttf` estáticas oficiales SAP (`72 Brand`, `72` y `72 Mono`, sin `fvar`) |
| 7 | **Brand voice** | Bloque de texto plano en [`brand-kit/05-voz-y-terminologia.md`](05-voz-y-terminologia.md) | Copiar y pegar sin Markdown |
| 8 | **Plugins -> Skills** | `brand-kit/copilot-upload/07_Skills/` | Subir una a una las 6 Skills `.zip` (`sap-executive-decks.zip`, `sap-learning-study-decks.zip`, `sap-architecture-review.zip`, `sap-finops-business-case.zip`, `sap-slide-auditor-qa.zip`, `sap-visual-assets-guide.zip`) |

## Activación en PowerPoint

1. Pulsa **Publish** en tu Brand Kit de Microsoft 365.
2. En **PowerPoint**, abre el panel de **Copilot**:
   - Pulsa **`+` -> Select brand** y elige tu Brand Kit **SAP Horizon**.
   - Pulsa **`+` -> Choose skills** y activa las Skills que necesites.
3. Usa cualquiera de los prompts listos en [`ai/prompts/copilot-powerpoint.md`](../ai/prompts/copilot-powerpoint.md).
