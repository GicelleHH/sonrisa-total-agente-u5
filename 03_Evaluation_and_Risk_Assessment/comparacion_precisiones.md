# Comparación de Precisiones y Mitigación Antes vs. Después · 2026-12-18 22:26

| Modelo | Modo | Carga (s) | RAM modelo (GB) | TTFT mediano (ms) | Velocidad (tok/s) | Latencia mediana (s) | Aciertos |
|---|---|---:|---:|---:|---:|---:|---|
| qwen3-0.6b-fp16 | Sin herramientas (modelo base) | 3.13 | 1.2 | 92.2 | 19.0 | 1.53 | 0/4 |
| qwen3-0.6b-int8 | Sin herramientas (modelo base) | 2.96 | 0.64 | 52.3 | 35.9 | 0.86 | 0/4 |
| qwen3-0.6b-int4 | Sin herramientas (modelo base) | 3.25 | 0.5 | 57.5 | 47.8 | 0.85 | 1/4 |
| qwen3-1.7b-int4 | Sin herramientas (modelo base) | 3.71 | 1.25 | 111.8 | 20.9 | 2.9 | 0/4 |
| qwen3-1.7b-int4 | Con mitigación (herramientas deterministas) | 2.92 | 1.24 | 152.4 | 21.6 | 1.95 | 4/4 |
