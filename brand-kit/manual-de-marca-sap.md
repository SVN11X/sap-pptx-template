# Manual de Marca: SAP Horizon Executive 2026 (Comunitario)

> **Aviso de marca:** Esta guía y sus plantillas son un proyecto comunitario independiente. **No es un producto oficial ni cuenta con respaldo de SAP SE.** SAP, SAP S/4HANA, SAP BTP, SAP HANA, SAP Fiori, SAP Build, SAP Datasphere, SAP Analytics Cloud y Joule son marcas registradas de SAP SE.

---

## 1. Propósito y principios de diseño

El sistema **SAP Horizon Executive** unifica la identidad visual moderna de **SAP Fiori Horizon** y **SAP BTP Solution Diagrams** con la metodología ejecutiva **Assertion-Evidence**, diseñado tanto para editores en PowerPoint como para flujos asistidos por IA (Copilot, Gemini, Claude y MCP).

- **Regla de los 5 segundos:** cada lámina debe decodificarse de inmediato gracias a un mínimo de 30 % de espacio en blanco en contenido y 50 % en portada y portadillas.
- **Titulares como conclusiones:** leer únicamente los titulares cuenta el 100 % de la historia ejecutiva.
- **Máximo 3 números ancla:** cada cifra visible lleva su referencia comparativa (*Antes vs. Después* o *Meta vs. Real*); los parámetros CPEA/BTPEA, FUE y fórmulas viven en Notas del orador.
- **Cierre circular:** la pregunta central anunciada al inicio se responde explícitamente en la lámina final.

---

## 2. Paleta oficial SAP Horizon Executive (12 colores XML)

| Slot XML | Color name | HEX | Uso |
| :--- | :--- | :---: | :--- |
| `lt1` | Fondo claro 1 (Blanco puro) | `#FFFFFF` | Fondo de contenido y tarjetas |
| `dk1` | Texto oscuro 1 (SAP Deep Horizon Ink) | `#1D2D3E` | Títulos y texto principal (14.0:1) |
| `lt2` | Fondo claro 2 (SAP Horizon Canvas) | `#F5F6F7` | Zonas no-SAP y paneles suaves |
| `dk2` | Texto oscuro 2 (SAP Slate Secondary) | `#475E75` | Texto secundario y pie (6.78:1) |
| `accent1` | Acento 1 (SAP Horizon Blue) | `#0070F2` | Acento principal, áreas SAP BTP y serie 1 |
| `accent2` | Acento 2 (SAP Horizon Positive) | `#188918` | Ahorro, KPIs positivos y autenticación |
| `accent3` | Acento 3 (SAP Mango Critical) | `#E76500` | Atención, remediación y fases |
| `accent4` | Acento 4 (SAP Negative Red) | `#D20A0A` | Riesgos críticos y bloqueos |
| `accent5` | Acento 5 (SAP Joule Indigo) | `#5D36FF` | SAP Business AI, Joule y autorización |
| `accent6` | Acento 6 (SAP Horizon Teal) | `#07838F` | SAP Datasphere, analítica y soporte |
| `hlink` | Hipervínculo (SAP Deep Cobalt) | `#002A86` | Paneles estructurales SAP 2026 y enlaces (13.5:1) |
| `folHlink` | Hipervínculo visitado | `#475E75` | Referencias secundarias |

**Portada y separadores divididos SAP 2026 (`M01_Cover_Dark` y `M02_Section_Break`):** combinación de lienzo blanco editorial (`#FFFFFF`) con bloques estructurales **SAP Deep Cobalt (`#002A86`)** y matriz geométrica de yunques SAP en tonos Electric Blue (`#1B90FF`) y Sky (`#89D1FF`).

---

## 3. Tipografía oficial SAP 72 (Apache 2.0)

- **Títulos y portadas:** `72 Brand` (`Regular`, `Medium`, `Bold`, `Black`).
- **Cuerpo y tarjetas:** `72` (`Regular`, `Semibold`, `Bold`, `Italic`, `Bold Italic`, `Light`).
- **Código, CLI `btp`, ABAP y cifras:** `72 Mono` (`Regular`, `Bold`).

| Nivel | Tamaño | Familia y peso |
| :--- | :---: | :--- |
| Portada | 52 a 60 pt | `72 Brand Medium` |
| Portadilla de capítulo | 48 a 56 pt | `72 Brand Medium` |
| Titular de acción | 26 a 30 pt | `72 Brand Medium` |
| Cifra héroe | 64 a 84 pt | `72 Brand Medium` |
| Título de tarjeta | 15 a 18 pt | `72 Semibold` |
| Cuerpo | 13 a 14 pt | `72 Regular` (mínimo 12 pt) |
| Píldoras y etiquetas | 10 a 11 pt | `72 Semibold` |
| Pie de página | 9 a 10 pt | `72 Regular` en `#556B82` |

---

## 4. Iconografía, áreas y conectores SAP BTP

- **Servicios SAP BTP:** **31 iconos Core** + **97 iconos de Categoría** provenientes de `SAP/btp-solution-diagrams` (Apache 2.0), siempre acompañados por el nombre oficial del servicio.
- **Iconos UI SAP Fiori Horizon:** **160 iconos vectoriales recoloreables** provenientes de `SAP/theming-base-content` (Apache 2.0) para capítulos, actores, dispositivos, FinOps y navegación.
- **Áreas de diagrama (L0 / L1):** SAP BTP L0 (`#EBF8FF` borde `#0070F2`), Subcuenta L1 (`#FFFFFF` borde `#1B90FF`), No-SAP (`#F5F6F7` borde `#475E75`), IA / Joule (`#F1ECFF` borde `#5D36FF`), Datos (`#DAFDF5` borde `#07838F`).
- **Conectores semánticos:** Principal `#0070F2`, Autenticación `#188918`, Autorización `#5D36FF`, Confianza `#CC00DC`, Secundario `#475E75`, Fallo `#D20A0A`.

---

## 5. Los 12 masters (`M01` a `M12`)

`M01_Cover_Dark`, `M02_Section_Break`, `M03_Executive_KPI_Hero`, `M04_Agenda_Pills`, `M05_Architecture_Flow`, `M06_Before_After_Split`, `M07_Layered_Stack_Detail`, `M08_Financial_Chart`, `M09_Phased_Pillars`, `M10_Risk_Cards_Grid`, `M11_Timeline_Roadmap` y `M12_Decision_Closure`.

---

## 6. Reglas de voz y co-branding

- Coloca **tu logotipo primero** y el de SAP después cuando haya co-branding.
- Mantén en inglés los nombres oficiales de productos SAP (`SAP S/4HANA Cloud`, `SAP BTP`, `SAP HANA Cloud`, `SAP Integration Suite`, `SAP Build`, `SAP Datasphere`, `SAP Analytics Cloud`, `Joule`, `SAP Cloud ALM`, `Clean Core`).
- Sin meta-texto en pantalla, sin `;`, `—`, `•`, `·`, `~` ni comillas simples `'` en láminas visibles, y sin cifras inventadas.
