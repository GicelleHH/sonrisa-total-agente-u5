---
name: consulta-estatus-paciente
description: Revisa el estatus Activo o Suspendido, historial sintético y requisitos de atención de pacientes ST-XXXX en expedientes locales.
categoria: clinica
version: "1.0"
owner: "Gicelle Hernández Hernández"
origen: "interno-sonrisa-total"
herramientas:
  - validar_paciente
  - leer_expediente
  - buscar_clinica
red: false
aprobada: true
ejemplos:
  - "revisa el estatus del paciente ST-1004"
  - "consulta el expediente de ST-1001 o ST-1002"
  - "que requisitos necesito para agendar cita"
---
1. Valida el folio con `validar_paciente`.
2. Si el paciente aparece `Suspendido` (como `ST-1004`), informa claramente que la cuenta está suspendida por inasistencias y que no se puede agendar hasta regularizar en recepción.
3. Si requieren detalles internos del caso sintético, usa `leer_expediente` exclusivamente dentro de `expedientes/`.
