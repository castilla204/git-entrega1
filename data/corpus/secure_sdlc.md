# NexusOps — Política de Desarrollo Seguro (SDLC)

**Versión:** 3.0 · **Ámbito:** Engineering · **Propietario:** Platform Security

## Repositorios

- Todo código productivo vive en GitLab Enterprise con branch protection en `main`.
- PRs requieren al menos una revisión y pipeline verde (lint, tests, SAST).
- No se permiten secretos en el repositorio; pre-commit hooks escanean con Gitleaks.

## Entornos

| Entorno | Datos | Despliegue |
|---------|-------|------------|
| dev | Sintéticos / anonimizados | Automático desde feature branches |
| staging | Subconjunto anonimizado de prod | Manual tras QA sign-off |
| prod | Datos reales | Change Advisory Board los viernes |

## Dependencias

- Dependabot activo en todos los repos activos.
- CVE críticas (CVSS ≥ 9) deben parchearse en 72 h en producción.

## IA y LLM en producto

Los equipos que integren modelos generativos deben:

1. Documentar el proveedor y el flujo de datos en el registro de AI Systems.
2. Evitar enviar datos Restricted a APIs externas sin anonimización.
3. Implementar evaluación offline de alucinaciones antes de GA.

## Observabilidad

Toda API expuesta externamente debe emitir trazas OpenTelemetry y métricas RED (Rate, Errors, Duration).
