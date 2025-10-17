# NexusOps — Política de Datos y Clasificación

**Versión:** 1.4 · **Ámbito:** Global · **Propietario:** Data Governance

## Niveles de clasificación

| Nivel | Descripción | Ejemplos |
|-------|-------------|----------|
| Public | Información publicable | Comunicados de prensa |
| Internal | Uso interno general | Manuales de procedimiento |
| Confidential | Datos de clientes o financieros | Contratos, facturación |
| Restricted | PII, secretos comerciales críticos | Salarios, claves de producción |

## Almacenamiento

- **Confidential** y **Restricted** solo en buckets cifrados (AES-256) con logging habilitado.
- Prohibido almacenar datos Restricted en dispositivos personales o servicios SaaS no aprobados.

## Retención

- Logs de aplicación: 90 días en caliente, 1 año en archivo.
- Datos de clientes: según contrato; mínimo legal aplicable en la jurisdicción del cliente.
- Backups de producción: 30 días rolling.

## Transferencias

Las exportaciones de datos Confidential fuera de la región EU requieren DPA firmado y evaluación de impacto.

## Borrado

Las solicitudes de derecho al olvido se procesan en un plazo máximo de 30 días naturales vía el portal de privacidad.
