# Ámbito 1: Paleta de colores (*Colors*)

Copia estos colores en la sección **Colors** de tu **Kit de marcas de Microsoft Copilot** o en el tema XML de PowerPoint (`ppt/theme/theme1.xml`). Corresponden al sistema visual **"SAP Horizon Executive"** basado en los tokens oficiales de **SAP Fiori Horizon (`sap_horizon`)**, **SAP Colors 2023** y **SAP BTP Solution Diagrams** (tokens en [`brand-tokens.json`](brand-tokens.json)).

## Copia rápida para la tarjeta **Colors** de Copilot (`Color name` + `Código HEX`)

Si ingresas la paleta manualmente en `m365.cloud.microsoft` -> **Colors**, completa los dos campos (**`Color name`** y **`Hex code`**) con los 12 valores de la tabla: `Fondo claro 1` `#FFFFFF`, `Texto oscuro 1` `#1D2D3E`, `Fondo claro 2` `#F5F6F7`, `Texto oscuro 2` `#556B82`, `Acento 1 (Primario)` `#0070F2`, `Acento 2 (Éxito / Positivo)` `#188918`, `Acento 3 (Alerta / Foco)` `#E76500`, `Acento 4 (Crítico / Riesgo)` `#D20A0A`, `Acento 5 (IA / Joule)` `#5D36FF`, `Acento 6 (Datos / Teal)` `#07838F`, `Hipervínculo` `#0057D2` e `Hipervínculo visitado` `#556B82`.

---

## Tabla completa de 12 espacios XML (`Color name` para Copilot y PowerPoint)

| Color name | Slot XML | Nombre de referencia SAP | Código HEX | Uso recomendado en presentaciones SAP |
| :--- | :--- | :--- | :---: | :--- |
| **Fondo claro 1** | `lt1` | Blanco puro | `#FFFFFF` | Base principal de diapositivas y tarjetas (máxima limpieza) |
| **Texto oscuro 1** | `dk1` | SAP Deep Horizon Ink | `#1D2D3E` | Títulos principales y cuerpo de alto contraste (14.0:1) |
| **Fondo claro 2** | `lt2` | SAP Horizon Canvas | `#F5F6F7` | Zonas no-SAP, columnas secundarias y retícula técnica |
| **Texto oscuro 2** | `dk2` | SAP Slate Secondary | `#556B82` | Subtítulos, evidencia, etiquetas técnicas y pies de página |
| **Acento 1 (Primario)** | `accent1` | SAP Horizon Blue | `#0070F2` | Color protagonista: áreas SAP BTP, capas activas y serie 1 |
| **Acento 2 (Éxito / Positivo)** | `accent2` | SAP Horizon Positive | `#188918` | Ahorro TCO, SLAs cumplidos, autenticación y serie 2 |
| **Acento 3 (Alerta / Foco)** | `accent3` | SAP Mango Critical | `#E76500` | Advertencias, fases de migración y remediación |
| **Acento 4 (Crítico / Riesgo)** | `accent4` | SAP Negative Red | `#D20A0A` | Riesgos críticos, código Z bloqueante o incidentes |
| **Acento 5 (IA / Joule)** | `accent5` | SAP Joule Indigo | `#5D36FF` | SAP Business AI, Joule, agentes IA y autorización |
| **Acento 6 (Datos / Teal)** | `accent6` | SAP Horizon Teal | `#07838F` | SAP Datasphere, Business Data Cloud y analítica |
| **Hipervínculo** | `hlink` | SAP Accent Blue | `#0057D2` | Enlaces, texto azul pequeño AA y botones primarios |
| **Hipervínculo visitado** | `folHlink` | SAP Slate Secondary | `#556B82` | Referencias secundarias |

## Tokens adicionales de superficie y contraste oscuro

| Token | HEX | Uso |
| :--- | :---: | :--- |
| Portada oscura SAP | `#0F1D2E` | Fondo de `M01_Cover_Dark` (Deep Navy, 16.9:1 con texto blanco) |
| Situación actual o descartado | `#EAECEE` | Barras de "situación actual", opciones `DESCARTADO` y fondos neutros |
| Borde UI Horizon | `#D5DADD` | Bordes finos de 1 pt y separadores discretos |
| Azul claro soporte | `#89D1FF` | Énfasis sobre portada oscura y extremo luminoso de prismas |
| Verde claro sobre oscuro | `#97DD40` | Destacados positivos sobre portada oscura `#0F1D2E` |
| Confianza / Trust | `#CC00DC` | Conectores de confianza SAML/OIDC y zonas de seguridad |

## Degradados originales (generados en código)

| Degradado | Colores | Uso |
| :--- | :--- | :--- |
| `grad.sap.blue` | `#0070F2` -> `#1B90FF` -> `#89D1FF` | Barras destacadas, capas activas y prismas principales |
| `grad.sap.border` | `#07838F` -> `#0070F2` | Bordes de 1.75 a 2 pt de tarjetas destacadas |
| `grad.sap.prism` | `#5D36FF` -> `#0070F2` -> `#89D1FF` | Prismas diagonales originales en portada y portadillas |

Los degradados y prismas son 100 % originales, generados en `scripts/sap_design.py` y cubiertos por la licencia MIT del repositorio.

## Regla de contraste WCAG 2.1 AA para texto

En texto pequeño sobre blanco (`#FFFFFF`) usa los tonos accesibles verificados (> 4.5:1):

| Color | Texto pequeño sobre blanco | Contraste |
| :--- | :---: | :---: |
| Azul SAP | `#0057D2` | 6.65:1 |
| Verde Positivo | `#256F3A` | 5.98:1 |
| Ámbar / Mango | `#B44F00` | 5.05:1 |
| Rojo Negativo | `#AA0808` | 7.73:1 |
| Índigo Joule | `#5D36FF` | 5.66:1 |
| Teal Datos | `#07838F` | 4.63:1 |

**Prohibido** texto `#89D1FF` o amarillo claro sobre blanco `#FFFFFF`.

## Colores oficiales para zonas de diagramas SAP BTP (L0 / L1)

Tomados directamente de la guía oficial `SAP/btp-solution-diagrams`:

- **Área SAP / SAP BTP (L0):** relleno `#EBF8FF`, borde `#0070F2`
- **Subcuenta / Runtime SAP BTP (L1):** relleno `#FFFFFF`, borde `#1B90FF`
- **Sistemas no-SAP / On-Premises / Hiperescalador:** relleno `#F5F6F7`, borde `#475E75`
- **SAP Business AI / Joule:** relleno `#F1ECFF`, borde `#5D36FF`
- **SAP Datasphere / Business Data Cloud:** relleno `#DAFDF5`, borde `#07838F`
- **Identidad y Confianza (IAS / Trust):** relleno `#FFF0FA`, borde `#CC00DC`
- **Clean Core / Positivo / Autenticación:** relleno `#F5FAE5`, borde `#188918`
- **Atención / Remediación:** relleno `#FFF8D6`, borde `#C35500`
- **Riesgo / Crítico:** relleno `#FFEAF4`, borde `#D20A0A`

## Colores de capítulo

Cada capítulo del deck adopta su color SAP Horizon (modificable mediante la clave `color` en `capitulos`):

| Capítulo | Color | HEX | Texto sobre el color |
| :---: | :--- | :---: | :--- |
| 1 | Azul SAP | `#0057D2` | Blanco `#FFFFFF` |
| 2 | Teal Datos | `#07838F` | Blanco `#FFFFFF` |
| 3 | Índigo Joule | `#5D36FF` | Blanco `#FFFFFF` |
| 4 | Verde Positivo | `#256F3A` | Blanco `#FFFFFF` |

Dónde se aplica: fondo de la portadilla de capítulo, píldora de contexto de las láminas de detalle (nombre e icono SAP Horizon del capítulo) y palabras clave `[[...]]` del titular (`{{...}}` se mantiene en verde positivo). Las láminas de detalle conservan fondo blanco.
