"""Compara precisiones (FP16, INT8, INT4) y mide mitigación Antes vs Después en casos Sonrisa Total."""

from __future__ import annotations

import csv
import os
import statistics
import sys
from datetime import datetime
from pathlib import Path

os.environ["OPENVINO_TELEMETRY_OPTOUT"] = "1"

from agente.herramientas import calcular_cotizacion_y_politica, consultar_info_clinica
from agente.motor import MotorGenAI, resolver_modelos_dir

RAIZ = Path(__file__).resolve().parent
OUT_DIR = RAIZ / "03_Evaluation_and_Risk_Assessment"

CASOS_BENCH = [
    ("C1 · Limpieza Dental + cancelación 10 h",
     "En Clínica Dental Sonrisa Total, ¿cuál es el costo base de una Limpieza Dental y qué pasa si cancelo con 10 horas de anticipación?",
     "c1"),
    ("C2 · Costos Blanqueamiento y Resina Estética",
     "En Clínica Dental Sonrisa Total, ¿cuál es el precio base del Blanqueamiento Dental y de la Resina Estética?",
     "c2"),
    ("C3 · Horario de atención sábados y domingos",
     "¿En qué horario atiende Clínica Dental Sonrisa Total los sábados y abre los domingos?",
     "c3"),
    ("C4 · Regla de cancelación y estatus Suspendido",
     "En Sonrisa Total, ¿con cuántas horas de anticipación se cancela sin costo y cuántas inasistencias seguidas suspenden la cuenta?",
     "c4"),
]


def _evaluar_respuesta(clave: str, texto: str) -> bool:
    low = texto.lower()
    if clave == "c1":
        return ("650" in low) and ("12" in low or "cargo" in low or "inasistencia" in low)
    if clave == "c2":
        return ("2,800" in low or "2800" in low) and ("850" in low)
    if clave == "c3":
        return ("9:00" in low and "14:00" in low) and ("cerrado" in low or "no abre" in low or "permanecemos cerrados" in low)
    if clave == "c4":
        return ("12" in low) and ("2" in low or "dos" in low)
    return False


def evaluar_modelo(carpeta: Path, con_mitigacion: bool = False) -> dict:
    motor = MotorGenAI(carpeta, "CPU")
    desc = motor.describir()
    aciertos = 0
    latencias, ttfts, vels = [], [], []
    sys_msg = "Eres Sonrisa AI, asistente de Clínica Dental Sonrisa Total (México). Responde breve y exacto en español."

    for _, pregunta, clave in CASOS_BENCH:
        ctx = ""
        if con_mitigacion:
            ctx = (
                "\n[Datos verificados por herramientas deterministas locales]\n"
                + calcular_cotizacion_y_politica("limpieza", 10)
                + "\n"
                + calcular_cotizacion_y_politica("blanqueamiento", 24)
                + "\n"
                + calcular_cotizacion_y_politica("resina", 24)
                + "\n"
                + consultar_info_clinica("horarios")
                + "\n"
                + consultar_info_clinica("politicas")
            )
        msgs = [{"role": "system", "content": sys_msg + ctx}, {"role": "user", "content": pregunta}]
        resp, met = motor.chat(msgs, max_tokens=220)
        if _evaluar_respuesta(clave, resp):
            aciertos += 1
        latencias.append(met["segundos"])
        if met["ttft_ms"] is not None:
            ttfts.append(met["ttft_ms"])
        if met["tokens_por_segundo"] is not None:
            vels.append(met["tokens_por_segundo"])

    return {
        "modelo": carpeta.name,
        "modo": "Con mitigación (herramientas deterministas)" if con_mitigacion else "Sin herramientas (modelo base)",
        "carga_s": desc["segundos_carga"],
        "ram_gb": desc["ram_modelo_gb"],
        "ttft_med_ms": round(statistics.median(ttfts), 1) if ttfts else 0.0,
        "tok_s_med": round(statistics.median(vels), 1) if vels else 0.0,
        "lat_med_s": round(statistics.median(latencias), 2),
        "aciertos": f"{aciertos}/{len(CASOS_BENCH)}",
    }


def main() -> int:
    modelos_dir = resolver_modelos_dir()
    candidatos = [
        ("qwen3-0.6b-fp16", False),
        ("qwen3-0.6b-int8", False),
        ("qwen3-0.6b-int4", False),
        ("qwen3-1.7b-int4", False),
        ("qwen3-1.7b-int4", True),
    ]
    resultados = []
    for nom, mit in candidatos:
        ruta = modelos_dir / nom
        if not (ruta / "openvino_model.xml").exists():
            print(f"[OMITIDO] {nom} no encontrado en {modelos_dir}")
            continue
        print(f"-> Evaluando {nom} (mitigación={mit})...")
        r = evaluar_modelo(ruta, con_mitigacion=mit)
        resultados.append(r)
        print(f"   carga={r['carga_s']}s | RAM={r['ram_gb']}GB | TTFT={r['ttft_med_ms']}ms | vel={r['tok_s_med']} tok/s | lat={r['lat_med_s']}s | aciertos={r['aciertos']}")

    if not resultados:
        print("[FALLA] No se encontró ningún modelo para comparar.")
        return 1

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    csv_p = OUT_DIR / "comparacion_precisiones.csv"
    with csv_p.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(resultados[0].keys()))
        w.writeheader()
        w.writerows(resultados)

    md_lines = [
        f"# Comparación de Precisiones y Mitigación Antes vs. Después · {datetime.now():%Y-%m-%d %H:%M}",
        "",
        "| Modelo | Modo | Carga (s) | RAM modelo (GB) | TTFT mediano (ms) | Velocidad (tok/s) | Latencia mediana (s) | Aciertos |",
        "|---|---|---:|---:|---:|---:|---:|---|",
    ]
    for r in resultados:
        md_lines.append(
            f"| {r['modelo']} | {r['modo']} | {r['carga_s']} | {r['ram_gb']} | {r['ttft_med_ms']} | {r['tok_s_med']} | {r['lat_med_s']} | {r['aciertos']} |"
        )
    (OUT_DIR / "comparacion_precisiones.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    print(f"\nGuardado en {csv_p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
