# Ámbito 2: Tipografías (*Fonts*)

Configura estas fuentes en la tarjeta **Fonts** del Kit de marcas de Microsoft Copilot y en las diapositivas maestras de PowerPoint. Todas provienen de los repositorios oficiales abiertos de SAP (**Apache License 2.0**) y fueron empaquetadas como archivos `.ttf` estáticos sin tabla `fvar`.

## Jerarquía tipográfica oficial SAP

- **Títulos y portadas:** `72 Brand` (`72Brand-Regular`, `72Brand-Medium`, `72Brand-Bold`, `72Brand-Black`): la misma familia utilizada en las plantillas oficiales de SAP 2023–2026 (`fontScheme: SAP 2023`).
- **Cuerpo y tarjetas:** `72` (`72-Regular`, `72-Semibold`, `72-Bold`, `72-Italic`, `72-BoldItalic`, `72-Light`). Se puede usar también en todo el deck con `--tipografia sap72` (o `"tipografia": "sap72"` en el JSON).
- **Código, CLI `btp`, CDS, ABAP y cifras monoespaciadas:** `72 Mono` (`72Mono-Regular`, `72Mono-Bold`).

## Escala tipográfica

| Token | Tamaño | Uso |
| :--- | :--- | :--- |
| `display.cover` | 52 a 60 pt (`72 Brand Medium`) | Portada (máx. 2 líneas) |
| `display.section` | 48 a 56 pt (`72 Brand Medium`) | Portadilla de capítulo (2 a 4 palabras) |
| `title.action` | 26 a 30 pt (`72 Brand Medium`) | Titular de acción (máx. 14 palabras) |
| `kpi.hero` | 64 a 84 pt (`72 Brand Medium`) | Cifras héroe |
| `title.card` | 15 a 18 pt (`72 Semibold`) | Encabezados de tarjeta y zona |
| `body.default` | 13 a 14 pt (`72 Regular`) | Cuerpo (nunca menos de 12 pt en contenido principal) |
| `label.pill` | 10 a 11 pt (`72 Semibold`) | Píldora de contexto y etiquetas |
| `meta.footer` | 9 a 10 pt en `#556B82` | Pie de página y número de lámina |

## Nombres de familia en Windows y PowerPoint

Al instalar los `.ttf` estáticos incluidos en el repositorio, Windows y PowerPoint reconocen estas familias:

- `72 Brand` (Regular y Bold)
- `72 Brand Medium`
- `72 Brand Black`
- `72` (Regular, Italic, Bold, Bold Italic)
- `72 Semibold`
- `72 Light`
- `72 Mono` (Regular y Bold)

## Fuentes estáticas ya incluidas (sin descarga adicional)

El repositorio incluye **12 archivos `.ttf` estáticos** de texto listos para instalar o subir con `Ctrl+A` a Copilot Brand Kit, más **3 fuentes de iconos SAP** opcionales para diseñadores:

- **Copilot Brand Kit (`Ctrl+A`):** [`brand-kit/copilot-upload/05_Fonts/`](copilot-upload/05_Fonts) (4 `72 Brand` + 6 `72` + 2 `72 Mono`, verificados sin tabla `fvar`).
- **Instalación local (con licencia Apache 2.0):**
  - [`assets/fonts/sap-72-brand/`](../assets/fonts/sap-72-brand)
  - [`assets/fonts/sap-72/`](../assets/fonts/sap-72)
  - [`assets/fonts/sap-72-mono/`](../assets/fonts/sap-72-mono)
  - [`assets/fonts/sap-icon-fonts/`](../assets/fonts/sap-icon-fonts) (`SAP-icons.ttf`, `SAP-icons-TNT.ttf`, `BusinessSuiteInAppSymbols.ttf`: solo instalación local, excluidos de Copilot Brand Kit para no mezclarse con fuentes de texto).

## Licencias y notas técnicas

- **Licencia Apache 2.0:** Las familias `72`, `72 Brand`, `72 Mono` y las fuentes de iconos proceden de [`SAP/theming-base-content`](https://github.com/SAP/theming-base-content) y [`SAP/btp-solution-diagrams`](https://github.com/SAP/btp-solution-diagrams) bajo **Apache License 2.0** (`LICENSE-APACHE-2.0.txt` en cada subcarpeta).
- **Sin `VariableFont`:** Ningún `.ttf` contiene tabla `fvar`, evitando errores `FontFamilyNameValidation` al subir a Microsoft Copilot Brand Kit.
- **Respaldo automático en PowerPoint Web:** si abres el archivo sin fuentes instaladas, PowerPoint recurre a `Segoe UI` / `Aptos` para texto y `Consolas` para código.
