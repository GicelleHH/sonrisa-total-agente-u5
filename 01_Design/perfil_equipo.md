# Perfil de Máquina y Ajuste al Hardware · 2026-12-18 22:24

## Hardware medido
- **Sistema operativo:** Windows 11 (build 10.0.26300)
- **Python:** 3.15.3 · **OpenVINO:** 2026.5.1-23908-ab249a03430-releases/2026/5.1
- **CPU:** AMD Ryzen 5 7600 6-Core Processor (6 núcleos físicos / 12 hilos)
- **RAM total:** 15.14 GB (libre actual: 3.89 GB · presupuesto máximo 75%: **11.36 GB**)
- **GPU del equipo:** AMD Radeon RX 6750 XT, AMD Radeon(TM) Graphics *(inferencia ejecutada en CPU con OpenVINO GenAI)*
- **NPU:** No detectada (equipo sin NPU Intel dedicada)
- **Disco (C:\):** 131.72 GB libres de 930.55 GB

## Dispositivos que ve el Runtime de OpenVINO
- `CPU`: AMD Ryzen 5 7600 6-Core Processor              
- `GPU.0`: gfx1031 (dGPU)
- `GPU.1`: gfx1036 (iGPU)

## Cálculo de memoria (`M = P × (Q ÷ 8) × 1.2 GB`)
| Modelo | Parámetros (B) | Precisión | Memoria estimada (GB) | ¿Cabe en presupuesto (11.4 GB)? |
|---|---:|---|---:|---|
| Qwen3-0.6B | 0.6B | FP16 | 1.44 GB | Cabe con holgura |
| Qwen3-0.6B | 0.6B | INT8 | 0.72 GB | Cabe con holgura |
| Qwen3-0.6B | 0.6B | INT4 | 0.36 GB | Cabe con holgura |
| Qwen3-1.7B | 1.7B | FP16 | 4.08 GB | Cabe con holgura |
| Qwen3-1.7B | 1.7B | INT4 | 1.02 GB | Cabe con holgura |
| Qwen3-8B | 8.2B | INT4 | 4.92 GB | Cabe |
