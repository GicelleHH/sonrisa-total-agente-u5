# Plan de Hardware y Ajuste de Memoria (`HARDWARE_PLAN.md`)

## 1. Perfil del hardware objetivo (estación medida en ejecución real)
- **Sistema:** Windows 11 (build 10.0.26300) · Python `3.15.3 · **OpenVINO:** 2026.5.1-23908-ab249a03430-releases/2026/5.1`
- **CPU:** `AMD Ryzen 5 7600 6-Core Processor (6 núcleos físicos / 12 hilos)`
- **RAM total:** 15.14 GB (libre actual: 3.89 GB · presupuesto máximo 75%: **11.36 GB**)
- **GPU / NPU:** AMD Radeon RX 6750 XT, AMD Radeon(TM) Graphics *(inferencia ejecutada en CPU con OpenVINO GenAI)* · Sin NPU Intel dedicada
- **Dispositivo elegido para inferencia:** **`CPU`** con OpenVINO™ GenAI en proceso (0 puertos abiertos).

## 2. Selección del modelo, Model Card y compresión (`optimum-cli` / NNCF)
- **Modelo operativo principal:** `OpenVINO/Qwen3-1.7B-int4-ov` (Apache-2.0, `1.7B` parámetros, **INT4**).
- **Conversión experimental (`Qwen/Qwen3-0.6B` -> INT4 `--sym`):** de `1448.8 MB (1.41 GB)` a `386.6 MB (0.38 GB)` (reducción **73.3%**).

## 3. Estimación de memoria (`M = P × (Q ÷ 8) × 1.2 GB`)
- `Qwen3-1.7B INT4`: **1.02 GB estimados** · **1.24 GB medidos en CPU** (cabe con holgura dentro de **11.36 GB**).

## 4. Elección de Runtime (`OpenVINO GenAI` vs. `OVMS`) y respaldo en la nube
- Se eligió **OpenVINO GenAI incrustado en proceso** sobre OVMS en Docker para no abrir puertos HTTP (`0` en `netstat -ano`) y evitar sobrecarga de contenedores.
- **Opción de respaldo en la nube (si no cupiera en RAM < 8 GB):** Regresar a la arquitectura de Unidad 4 (`sonrisa-total-agente-u4` con LangGraph + Gemini), anonimizando previamente nombres y folios bajo LFPDPPP.

## 5. Impacto medido al comprimir e hipótesis comprobada
- **Antes (`qwen3-1.7b-int4` sin herramientas):** `0/4` aciertos en `2.9 s` (`20.9 tok/s`).
- **Hipótesis:** *Si delego precios y regla de 12 h a herramientas deterministas en Python (`calcular_cotizacion_y_politica` y `ST_Info.csv`), `Qwen3-1.7B INT4` alcanzará `4/4` en los mismos casos.*
- **Después (con mitigación determinista):** **`4/4` aciertos** en `1.95 s` medianos (`21.6 tok/s`).
