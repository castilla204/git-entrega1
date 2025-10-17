# NexusOps — Continuidad de Negocio y DR

**Versión:** 1.2 · **Ámbito:** Infraestructura crítica · **Propietario:** SRE

## Objetivos

- **RPO** (Recovery Point Objective): 15 minutos para servicios Tier-1.
- **RTO** (Recovery Time Objective): 60 minutos para servicios Tier-1.

## Tiers de servicio

**Tier-1:** API de facturación, portal de clientes, autenticación SSO.  
**Tier-2:** CRM, data warehouse analítico.  
**Tier-3:** Herramientas internas no críticas.

## Backups

- Bases de datos Tier-1: réplicas multi-región (eu-west-1, eu-central-1).
- Pruebas de restore documentadas trimestralmente; último informe archivado en Confluence.

## Incidentes mayores

1. Declarar SEV-1 en PagerDuty.
2. Activar war room en Slack `#incident-bridge`.
3. Comunicado externo solo vía VP Engineering + Legal.

## Mantenimiento

Ventanas de mantenimiento programado: martes 02:00–04:00 UTC. Clientes Tier-1 reciben aviso con 72 h de antelación.
