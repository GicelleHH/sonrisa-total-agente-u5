---
name: registro-dictamen-cita
description: Audita expediente de cita o reprogramación y guarda un dictamen o comprobante administrativo en salidas/ previa aprobación humana explícita.
categoria: citas
version: "1.0"
owner: "Gicelle Hernández Hernández"
origen: "interno-sonrisa-total"
herramientas:
  - validar_paciente
  - leer_expediente
  - calcular_cotizacion_y_politica
  - guardar_dictamen_cita
recursos:
  - plantilla_dictamen_cita.md
red: false
aprobada: true
ejemplos:
  - "audita la cita de ST-1002 y guarda el dictamen en salidas"
  - "registra la solicitud de limpieza dental para ST-1001 y guarda archivo"
---
1. Verifica siempre el folio con `validar_paciente` y lee el expediente con `leer_expediente`.
2. Si el paciente tiene estatus `Suspendido`, PROHIBIDO llamar a `guardar_dictamen_cita`.
3. Calcula costos o regla de 12 horas con `calcular_cotizacion_y_politica`.
4. Si piden guardar archivo/dictamen en `salidas/`, llama a `guardar_dictamen_cita` usando la plantilla de nivel 3; el sistema exigirá aprobación humana `[s/n]`.
