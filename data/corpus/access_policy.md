# NexusOps — Política de Acceso y Credenciales

**Versión:** 2.1 · **Ámbito:** Global · **Propietario:** CISO Office

## Principios

Todo acceso a sistemas NexusOps debe seguir el principio de mínimo privilegio. Las cuentas personales no se comparten bajo ninguna circunstancia.

## Autenticación

- MFA obligatorio para VPN, consolas cloud y repositorios de código.
- Las contraseñas deben rotarse cada 90 días en sistemas legacy; SSO corporativo donde esté disponible.
- Los tokens de API se almacenan únicamente en el gestor de secretos aprobado (HashiCorp Vault).

## Onboarding / Offboarding

1. HR abre ticket en ServiceNow categoría `IAM-ACCESS`.
2. El manager aprueba el rol solicitado en 24 h laborables.
3. Al offboarding, IAM revoca accesos en menos de 4 h desde la baja efectiva.

## Excepciones

Las excepciones temporales requieren aprobación del CISO y expiran automáticamente a los 14 días.

## Incidentes

Cualquier sospecha de credencial comprometida debe reportarse de inmediato al canal `#security-incidents` y a `security@nexusops.example`.
