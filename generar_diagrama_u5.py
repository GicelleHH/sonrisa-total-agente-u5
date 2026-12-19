"""Genera el diagrama de arquitectura AS-IS vs TO-BE Soberano (01_Design/diagrama_arquitectura.png)."""

from __future__ import annotations

import platform
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import psutil

RAIZ = Path(__file__).resolve().parent
OUT = RAIZ / "01_Design" / "diagrama_arquitectura.png"
PERFIL = RAIZ / "01_Design" / "perfil_equipo.md"


def _etiqueta_hardware() -> str:
    if PERFIL.exists():
        txt = PERFIL.read_text(encoding="utf-8")
        m_cpu = re.search(r"\*\*CPU:\*\*\s*(.+?)\s*\(", txt)
        m_ram = re.search(r"\*\*RAM total:\*\*\s*([\d.]+)\s*GB", txt)
        if m_cpu and m_ram:
            return f"FRONTERA LOCAL SOBERANA ({m_cpu.group(1).strip()} · {m_ram.group(1)} GB RAM)"
    ram_gb = psutil.virtual_memory().total / (1024 ** 3)
    return f"FRONTERA LOCAL SOBERANA (CPU Local · {ram_gb:.1f} GB RAM)"


def main() -> None:
    fig, ax = plt.subplots(figsize=(13.6, 7.6), dpi=220)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")

    def box(x, y, w, h, title, sub="", fc="#EFF6FF", ec="#1D4ED8", tc="#0F172A", sc="#334155", fs=9.2, ls="-"):
        rect = patches.FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.2",
            facecolor=fc, edgecolor=ec, linewidth=1.6, linestyle=ls
        )
        ax.add_patch(rect)
        if sub:
            ax.text(x + w / 2, y + h * 0.65, title, ha="center", va="center", fontsize=fs, fontweight="bold", color=tc)
            ax.text(x + w / 2, y + h * 0.28, sub, ha="center", va="center", fontsize=fs - 1.4, color=sc)
        else:
            ax.text(x + w / 2, y + h / 2, title, ha="center", va="center", fontsize=fs, fontweight="bold", color=tc)

    def arrow(x1, y1, x2, y2, color="#1D4ED8", lw=1.6, ls="-"):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>,head_width=0.45,head_length=0.7", color=color, lw=lw, linestyle=ls))

    ax.text(50, 96, "Sonrisa Total · Evolución de Nube (U4) a Agente Local Soberano en CPU (U5)",
            ha="center", va="center", fontsize=13.5, fontweight="bold", color="#1F2A5C")

    # Left: AS-IS Nube / Manual
    ax.add_patch(patches.FancyBboxPatch((2, 7), 24, 84, boxstyle="round,pad=0.5,rounding_size=1.4",
                                        facecolor="#FEF2E2", edgecolor="#DC2626", linewidth=1.5, linestyle="--"))
    ax.text(14, 88.2, "ANTES (U4 / Nube + Manual)", ha="center", va="center", fontsize=10, fontweight="bold", color="#991B1B")
    box(4, 75, 20, 8.5, "Expedientes y citas", "Folios ST-XXXX, servicios\n(datos protegidos LFPDPPP)", fc="#FFFFFF", ec="#EF4444", fs=8.5)
    arrow(14, 74.5, 14, 68.5, color="#DC2626")
    box(4, 58, 20, 9.5, "Salida por Internet", "Prompts hacia Gemini Cloud\ny LangSmith / Context7 MCP", fc="#FEE2E2", ec="#DC2626", fs=8.5)
    arrow(14, 57.5, 14, 51.5, color="#DC2626")
    box(4, 41, 20, 9.5, "Dependencia de red", "Sin internet o cuota 15 RPM\nel agente se detiene", fc="#FFFFFF", ec="#EF4444", fs=8.5)
    arrow(14, 40.5, 14, 34.5, color="#DC2626")
    box(4, 24, 20, 9.5, "Proceso manual base", "MAN-01..06: 19.0 min prom.\n3/6 errores · 20% No-Show", fc="#FEE2E2", ec="#DC2626", fs=8.5)
    box(4, 10, 20, 10, "Brecha de soberanía", "Datos de pacientes salen\nfuera del hardware local", fc="#991B1B", ec="#7F1D1D", tc="#FFFFFF", sc="#FEE2E2", fs=8.5)

    # Right: Frontera Local Soberana
    ax.add_patch(patches.FancyBboxPatch((29, 7), 47, 84, boxstyle="round,pad=0.5,rounding_size=1.4",
                                        facecolor="#F8FAFC", edgecolor="#0F766E", linewidth=2.0))
    ax.text(52.5, 88.2, _etiqueta_hardware(),
            ha="center", va="center", fontsize=9.4, fontweight="bold", color="#0F766E")

    box(31.5, 74, 15, 9, "Recepción / Usuario", "CLI agente_soberano.py\n(sin navegador ni puertos)", fc="#DBEAFE", ec="#2563EB", fs=8.4)
    arrow(47, 78.5, 52.5, 78.5, color="#1D4ED8", lw=1.8)
    box(53, 72.5, 20.5, 12, "AgenteSonrisaTotal", "Orquestador Python\nMínimo privilegio por Skill", fc="#1F2A5C", ec="#0F172A", tc="#FFFFFF", sc="#DBEAFE", fs=9.2)

    box(31.5, 54, 21.5, 11, "OpenVINO GenAI (en proceso)", "Qwen3-1.7B-int4-ov en CPU\n0 puertos · OPENVINO_TELEMETRY_OPTOUT=1", fc="#ECFDF5", ec="#059669", fs=8.3)
    arrow(56, 72, 43, 65.5, color="#059669", ls="-")

    box(56, 54, 18, 11, "Política y Skills", "politica.yaml + lock SHA-256\n3 skills aprobadas (TF-IDF)", fc="#E0E7FF", ec="#4338CA", fs=8.3)
    arrow(65, 72, 65, 65.5, color="#4338CA", ls="--")

    box(31.5, 36, 21.5, 11.5, "Herramientas deterministas", "validar_paciente · cotización/12h\nleer_expediente (bloquea ../.env)", fc="#E0F2FE", ec="#0284C7", fs=8.2)
    box(56, 36, 18, 11.5, "Compuerta HITL [s/n]", "guardar_dictamen_cita\nsolo en salidas/ tras firma", fc="#FFEDD5", ec="#EA580C", fs=8.2)
    ax.plot([54.5, 54.5, 53.3], [72, 41.8, 41.8], color="#0284C7", lw=1.6, ls="--")
    arrow(53.8, 41.8, 53.2, 41.8, color="#0284C7", ls="--")
    ax.plot([73.8, 75.2, 75.2, 74.3], [74, 74, 41.8, 41.8], color="#EA580C", lw=1.6, ls="--")
    arrow(74.8, 41.8, 74.2, 41.8, color="#EA580C", ls="--")

    box(31.5, 19, 20, 10, "expedientes/ (Lectura)", "ST_Clientes.csv · ST_Info.csv\nEXP_ST-1001..1004 (sintéticos)", fc="#FFFFFF", ec="#64748B", fs=8.0)
    box(53.5, 19, 20, 10, "salidas/ y auditoria.jsonl", "registrar_conversacion: false\n0 nombres ni prompts en logs", fc="#DCFCE7", ec="#15803D", fs=8.0)
    arrow(41.5, 35.5, 41.5, 29.5, color="#64748B", ls="--")
    arrow(64.5, 35.5, 63.5, 29.5, color="#15803D", ls="-")

    box(31.5, 9.5, 42, 6.5, "Leyenda de rutas:  [Línea sólida] En proceso (0 red)  |  [Punteada] Control local",
        "", fc="#F1F5F9", ec="#94A3B8", fs=8.0)

    # Far Right: Internet / Red bloqueada
    ax.add_patch(patches.FancyBboxPatch((79, 7), 19, 84, boxstyle="round,pad=0.5,rounding_size=1.4",
                                        facecolor="#FFF1F2", edgecolor="#B91C1C", linewidth=1.6, linestyle=":"))
    ax.text(88.5, 88.2, "INTERNET / EXTERNO", ha="center", va="center", fontsize=9.5, fontweight="bold", color="#991B1B")

    box(80.5, 67, 16, 11, "red.py (Salida)", "red_por_defecto: negar\nallowlist: []", fc="#FEE2E2", ec="#DC2626", fs=8.2)
    box(80.5, 47, 16, 11, "APIs / WhatsApp", "Nager.Date / WhatsApp / Gemini\n[BLOQUEADO en runtime]", fc="#FFFFFF", ec="#991B1B", fs=8.0, ls=":")
    box(80.5, 23, 16, 14, "Descarga inicial\n(solo instalación)", "PyPI + Hugging Face\n(Qwen3-0.6B/1.7B)\nDeclarada en README", fc="#FEF3C7", ec="#D97706", fs=7.8)

    arrow(73.8, 76, 80.2, 72.5, color="#DC2626", lw=1.8, ls=":")
    ax.text(77, 76.2, "X", ha="center", va="center", fontsize=13, fontweight="bold", color="#DC2626")
    arrow(88.5, 66.5, 88.5, 58.5, color="#DC2626", lw=1.6, ls=":")

    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=220)
    plt.close(fig)
    print("Saved diagram:", OUT)


if __name__ == "__main__":
    main()
