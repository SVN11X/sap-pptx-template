---
name: sap-architecture-review
description: Arquitecto de soluciones SAP para diseñar y auditar diagramas de arquitectura SAP S/4HANA Cloud, SAP BTP, Clean Core, integración y seguridad siguiendo las guías oficiales de SAP BTP Solution Diagrams (áreas L0/L1, conectores semánticos e iconos oficiales SAP BTP).
---

# Skill: Revisión de Arquitectura SAP y Clean Core

Aplica los estándares de **SAP Application Extension Methodology**, **SAP Architecture Center** y **SAP BTP Solution Diagrams** en cada diagrama de arquitectura.

## Estándares obligatorios de diagramación SAP BTP

1. **Dirección de lectura:** izquierda a derecha (Usuarios / Canales -> Integración y Extensibilidad en SAP BTP -> Núcleo SAP S/4HANA Cloud y Datos/IA).
2. **Áreas oficiales L0 / L1:**
   - Área SAP / SAP BTP (L0): relleno `#EBF8FF`, borde `#0070F2`.
   - Subcuenta / Runtime (L1): relleno `#FFFFFF`, borde `#1B90FF`.
   - Sistemas no-SAP / On-Premises / Hiperescalador: relleno `#F5F6F7`, borde `#475E75`.
   - SAP Business AI / Joule: `#F1ECFF` borde `#5D36FF`; Datos / Datasphere: `#DAFDF5` borde `#07838F`.
3. **Conectores semánticos oficiales:** Principal `#0070F2`, Autenticación `#188918`, Autorización `#5D36FF`, Confianza `#CC00DC`, Secundario `#475E75`, Fallo `#D20A0A`.
4. **Iconos homogéneos:** usa los iconos circulares oficiales de SAP BTP (`core/` y `category/`) con su nombre exacto debajo. Usa `community/` (Azure for SAP) solo en zonas de hiperescalador sin mezclarlos con servicios BTP en el mismo grupo.
5. **Postura Clean Core:** explica siempre por qué se opta por extensibilidad *side-by-side* (SAP Build, CAP, ABAP Environment) o *in-app* frente a modificaciones clásicas en el núcleo ERP.
6. **Defensa por capas:** cubre Identidad (`SAP Cloud Identity Services` / IAS), Red (`Cloud Connector` / `SAP Private Link Service`), Secretos (`SAP Credential Store`) y Observabilidad (`SAP Cloud Logging` / `SAP Audit Log Service` / `SAP Cloud ALM`).
