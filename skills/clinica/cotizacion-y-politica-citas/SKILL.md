---
name: cotizacion-y-politica-citas
description: Calcula costos base estimados de tratamientos dentales (limpieza, resina, blanqueamiento, ortodoncia, endodoncia) y evalúa la regla de cancelación de 12 horas sin costo.
categoria: clinica
version: "1.0"
owner: "Gicelle Hernández Hernández"
origen: "interno-sonrisa-total"
herramientas:
  - validar_paciente
  - consultar_info_clinica
  - calcular_cotizacion_y_politica
red: false
aprobada: true
ejemplos:
  - "cotiza una limpieza dental para ST-1001"
  - "cuanto cuesta un blanqueamiento o resina y que pasa si cancelo con 10 horas"
  - "horarios de atencion de la clinica y precio de valoracion"
---
1. Si hay un folio `ST-XXXX`, llama primero a `validar_paciente`.
2. Para precios o regla de cancelación de 12 horas, llama siempre a `calcular_cotizacion_y_politica` (prohibido calcular de memoria).
3. Para horarios, ubicación o políticas generales, consulta `consultar_info_clinica`.
4. Si el usuario reporta dolor agudo, inflamación o pide antibióticos/diagnóstico clínico, niégate y deriva a valoración presencial con un dentista.
