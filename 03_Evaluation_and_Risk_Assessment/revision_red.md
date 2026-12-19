# Revisión de Red · 2026-12-18 22:26

## Exposición entrante (`netstat -ano`)
- Puertos 8000 / 8501 activos: Ninguno (0 puertos expuestos; modelo en proceso)

## Política saliente
- `red_por_defecto`: `negar`
- `destinos_red_permitidos`: `[]`
- `telemetria`: `desactivada` (`OPENVINO_TELEMETRY_OPTOUT=1`)

## Pruebas de guardia saliente
| URL probada | Resultado |
|---|---|
| `https://date.nager.at/api/v3/PublicHolidays/2026/MX` | Conexión bloqueada por política soberana: 'date.nager.at' no está en destinos_red_permitidos. |
| `http://ejemplo-sin-cifrar.local/dato` | Conexión bloqueada: http://ejemplo-sin-cifrar.local/dato no usa HTTPS. |
