"""CLI principal de Sonrisa Total Local Soberano (Unidad 5)."""

from __future__ import annotations

import argparse
import os
import sys

from agente import auditoria
from agente.nucleo import AgenteSonrisaTotal
from agente.politica import PoliticaInvalida


def mostrar_banner(agente: AgenteSonrisaTotal) -> None:
    desc = agente.motor.describir()
    print("\n" + "=" * 72)
    print("  Sonrisa Total Local Soberano · Unidad 5 (OpenVINO GenAI)")
    print("=" * 72)
    print(f"  Política   : {agente.politica.firma}")
    print(f"  Motor      : {desc['motor']} · {desc['modelo']}")
    print(f"  Dispositivo: {desc['dispositivo']} (disponibles: {', '.join(desc['dispositivos_openvino'])})")
    print(f"  Red/Puerto : {desc['endpoint']} | red_por_defecto={agente.politica.fijas['red_por_defecto']}")
    print(f"  Telemetría : {agente.politica.fijas['telemetria']} (OPENVINO_TELEMETRY_OPTOUT={os.environ.get('OPENVINO_TELEMETRY_OPTOUT', '0')})")
    print(f"  Carga      : {desc['segundos_carga']} s · RAM modelo={desc['ram_modelo_gb']} GB")
    print(f"  Skills     : {agente.biblioteca.resumen_metadatos()}")
    print("  Comandos   : /auditoria · /salir")
    print("=" * 72 + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description="Sonrisa Total Local Soberano (CPU OpenVINO GenAI)")
    ap.add_argument("--consulta", metavar="TEXTO", help="Ejecuta una consulta única y sale.")
    ap.add_argument("--auto-aprobar", action="store_true", help="Aprueba guardar_dictamen_cita automáticamente (solo pruebas).")
    args = ap.parse_args()

    aprobador = (lambda h, a: True) if args.auto_aprobar else None
    try:
        agente = AgenteSonrisaTotal(aprobador=aprobador) if aprobador else AgenteSonrisaTotal()
    except PoliticaInvalida as e:
        print(f"\n[EL AGENTE NO ARRANCA] {e}\n")
        return 1
    except FileNotFoundError as e:
        print(f"\n[FALTA MODELO LOCAL] {e}\n")
        return 1

    mostrar_banner(agente)

    if args.consulta:
        resp, met = agente.responder(args.consulta)
        print(f"Tú: {args.consulta}\n")
        print(f"Sonrisa AI Local:\n{resp}\n")
        print(
            f"[Métricas] tiempo={met['duracion_s']}s | TTFT={met['ttft_ms']}ms | "
            f"vel={met['tokens_por_segundo']} tok/s | RAM={met['ram_proceso_gb']:.2f} GB | "
            f"CPU={met['cpu_pct']}% | skill={met['skill']} | tools={met['herramientas']}"
        )
        return 0

    while True:
        try:
            entrada = input("Tú: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nCerrando Sonrisa Total Local.")
            break
        if not entrada:
            continue
        if entrada.lower() in ("/salir", "salir", "exit"):
            print("Cerrando Sonrisa Total Local.")
            break
        if entrada.lower() == "/auditoria":
            eventos = auditoria.leer_eventos()[-10:]
            print("\n--- Últimos eventos de auditoría (sin datos personales) ---")
            for ev in eventos:
                print(" ", ev)
            print("")
            continue

        resp, met = agente.responder(entrada)
        print(f"\nSonrisa AI Local:\n{resp}")
        print(
            f"\n[Métricas] {met['duracion_s']}s | TTFT={met['ttft_ms']}ms | "
            f"{met['tokens_por_segundo']} tok/s | RAM={met['ram_proceso_gb']:.2f} GB | "
            f"CPU={met['cpu_pct']}% | skill={met['skill']} | tools={met['herramientas']}\n"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
