# Guía de diagramas de arquitectura SAP BTP (SAP Horizon)

Basada directamente en los estándares oficiales de [`SAP/btp-solution-diagrams`](https://github.com/SAP/btp-solution-diagrams) (Apache 2.0) y en la plantilla de referencia [`docs/references/SAP_BTP_Solution_Diagram_Templates_and_Shapes_v1_public.pptx`](references/SAP_BTP_Solution_Diagram_Templates_and_Shapes_v1_public.pptx).

## 1. Principios de composición

- **Dirección de lectura:** de izquierda a derecha (Usuarios / Canales -> SAP BTP Integración y Extensibilidad -> Núcleo SAP S/4HANA Cloud, Datos e IA).
- **Esquinas redondeadas consistentes:** radio uniforme equivalente a 16 px en áreas contenedoras.
- **Uso proporcional del color:** el azul SAP (`#0070F2` / `#EBF8FF`) marca áreas SAP; el gris Horizon (`#475E75` / `#F5F6F7`) marca sistemas no-SAP u on-premises; los acentos (`#5D36FF`, `#07838F`, `#CC00DC`) se usan con moderación para destacar IA, datos o confianza.

## 2. Áreas oficiales (L0 y L1)

| Nivel / Tipo | Relleno HEX | Borde HEX | Cuándo usar |
| :--- | :---: | :---: | :--- |
| **SAP / SAP BTP (L0)** | `#EBF8FF` | `#0070F2` | Contenedor principal de plataforma SAP BTP o paisaje SAP Cloud |
| **Subcuenta / Runtime (L1)** | `#FFFFFF` | `#1B90FF` | Subaccount, Cloud Foundry, Kyma o ABAP Environment dentro de L0 |
| **No-SAP / On-Premises** | `#F5F6F7` | `#475E75` | Sistemas legados, terceros, nube del cliente o red corporativa |
| **SAP Business AI / Joule** | `#F1ECFF` | `#5D36FF` | Zona destacada de SAP AI Core, Generative AI Hub y agentes Joule |
| **Datos y Analítica** | `#DAFDF5` | `#07838F` | Zona destacada de SAP Datasphere, Business Data Cloud y SAC |
| **Confianza e Identidad** | `#FFF0FA` | `#CC00DC` | Zona destacada de IAS/IPS, federación SAML/OIDC o Trust |

## 3. Conectores semánticos oficiales

| Tipo de flujo | Color HEX | Estilo | Significado estándar SAP BTP |
| :--- | :---: | :--- | :--- |
| **Principal** | `#0070F2` | Sólido 2 pt | Flujo de negocio, llamadas OData/REST o replicación principal |
| **Secundario / Firewall** | `#475E75` | Sólido 1.5–3 pt | Dependencia auxiliar o barrera de red / firewall |
| **Asíncrono / Opcional** | `#556B82` | Punteado 1.5 pt | Eventos SAP Event Mesh o flujo opcional |
| **Autenticación** | `#188918` | Sólido 2 pt | Flujo de autenticación SSO / MFA |
| **Autorización** | `#5D36FF` | Sólido 2 pt | Validación de roles, XSUAA y políticas |
| **Confianza (Trust)** | `#CC00DC` | Sólido 2 pt | Relación de confianza mutua SAML/OIDC o túnel Cloud Connector |
| **Fallo / Bloqueo** | `#D20A0A` | Sólido 2 pt | Ruta bloqueada o manejo de error |

## 4. Talleres de partes interesadas (SAP AppHaus)

Antes de cerrar el diagrama de arquitectura con negocio y TI, puedes apoyarte en la guía oficial incluida en [`docs/references/StakeholderMatrix.pdf`](references/StakeholderMatrix.pdf) (*SAP AppHaus: Map Architecture Stakeholders*) para clasificar a cada actor (*Key Player*, *Keep Satisfied*, *Keep Informed*, *Minimal Effort*) y adaptar el nivel de detalle de tus láminas y respaldos Q&A.
