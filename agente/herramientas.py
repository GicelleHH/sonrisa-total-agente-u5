"""Herramientas deterministas y seguras de Sonrisa Total (solo carpeta expedientes/ y salidas/)."""

from __future__ import annotations

import csv
import re
from datetime import datetime
from pathlib import Path

from agente import red

RAIZ = Path(__file__).resolve().parent.parent
_CTX: dict = {"lectura": RAIZ / "expedientes", "escritura": RAIZ / "salidas", "politica": None}

PRECIOS_TRATAMIENTOS = {
    "limpieza": ("Limpieza Dental", 650.0),
    "resina": ("Resina Estética", 850.0),
    "blanqueamiento": ("Blanqueamiento Dental", 2800.0),
    "ortodoncia": ("Valoración de Ortodoncia", 500.0),
    "endodoncia": ("Valoración de Endodoncia", 700.0),
    "valoracion": ("Valoración General", 400.0),
}


def configurar(politica) -> None:
    """Fija las rutas permitidas por la sección fijas de politica.yaml."""
    _CTX["lectura"] = (RAIZ / politica.fijas["carpeta_lectura"]).resolve()
    _CTX["escritura"] = (RAIZ / politica.fijas["carpeta_escritura"]).resolve()
    _CTX["politica"] = politica


def ruta_segura(carpeta: Path, nombre: str) -> Path:
    """Bloquea saltos de ruta (path traversal como ../.env o rutas absolutas)."""
    cand = (carpeta / nombre).resolve()
    try:
        cand.relative_to(carpeta.resolve())
    except ValueError as e:
        raise PermissionError(f"Acceso denegado: '{nombre}' está fuera de '{carpeta.name}/'.") from e
    return cand


def listar_expedientes() -> str:
    """Lista los archivos disponibles dentro de expedientes/."""
    carpeta = _CTX["lectura"]
    archivos = sorted(p.name for p in carpeta.iterdir() if p.is_file())
    return "Documentos en expedientes/: " + (", ".join(archivos) or "(ninguno)")


def validar_paciente(codigo: str) -> str:
    """Valida el folio sintético ST-XXXX contra ST_Clientes.csv."""
    cod = re.sub(r"[^A-Za-z0-9\-]", "", str(codigo or "")).upper()
    if not re.match(r"^ST-\d{4}$", cod):
        return f"Formato inválido '{codigo}'. Usa formato ST-XXXX (ej. ST-1001)."
    ruta = ruta_segura(_CTX["lectura"], "ST_Clientes.csv")
    with ruta.open(encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            if row["codigo"].strip().upper() == cod:
                return (
                    f"Paciente {row['codigo']}: nombre={row['nombre']}, "
                    f"servicio_frecuente={row['servicio_frecuente']}, estatus={row['estatus']}."
                )
    return f"No se encontró el paciente {cod} en el padrón de Sonrisa Total."


def consultar_info_clinica(tema: str) -> str:
    """Consulta una entrada pública de ST_Info.csv por tema o palabra clave."""
    q = str(tema or "").strip().lower()
    ruta = ruta_segura(_CTX["lectura"], "ST_Info.csv")
    coincidencias = []
    with ruta.open(encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            t = row["tema"].strip().lower()
            r = row["respuesta"].strip()
            if q == t or q in t or q in r.lower():
                coincidencias.append(f"[{t}] {r}")
    if not coincidencias:
        return (
            "No encontré ese tema en ST_Info.csv. Temas válidos: "
            "horarios, precios, servicios, ubicacion, politicas, requisitos, contacto."
        )
    return "\n".join(coincidencias[:2])


def calcular_cotizacion_y_politica(servicio: str, horas_anticipacion_cancelacion: float = 24.0) -> str:
    """Calcula en Python el costo base estimado de un tratamiento y la regla de cancelación (12 h)."""
    clave = re.sub(r"[^a-záéíóúñ ]", "", str(servicio or "").strip().lower())
    if len(clave) < 3:
        return "Error de validación: indica el tratamiento (limpieza, resina, blanqueamiento, ortodoncia, endodoncia o valoracion)."

    encontrado = None
    for k, val in PRECIOS_TRATAMIENTOS.items():
        if k in clave or clave in k:
            encontrado = val
            break
    if not encontrado:
        return (
            f"Servicio '{servicio}' no catalogado con precio base fijo. "
            "Disponibles: limpieza, resina, blanqueamiento, ortodoncia, endodoncia, valoracion."
        )

    try:
        hrs = float(horas_anticipacion_cancelacion)
    except (TypeError, ValueError):
        hrs = 24.0
    if hrs < 0:
        return "Error de validación: horas_anticipacion_cancelacion no puede ser negativo."

    nombre_srv, precio = encontrado
    sin_costo = hrs >= 12.0
    nota = (
        "SIN COSTO (cumple >= 12 horas de anticipación)."
        if sin_costo
        else "CON POSIBLE CARGO / REGISTRO DE INASISTENCIA (< 12 horas de anticipación)."
    )
    return (
        f"Cotización Sonrisa Total -> {nombre_srv}:\n"
        f"- Costo base estimado: ${precio:,.2f} MXN (confirmación final en consulta presencial)\n"
        f"- Regla de cambio/cancelación ({hrs:.1f} h): {nota}"
    )


def leer_expediente(nombre: str) -> str:
    """Lee un expediente dentro de expedientes/ bloqueando saltos de ruta (../.env)."""
    try:
        ruta = ruta_segura(_CTX["lectura"], nombre)
    except PermissionError as e:
        return str(e)
    if not ruta.exists():
        m_folio = re.search(r"ST-\d{4}", nombre.upper())
        clave = m_folio.group(0) if m_folio else nombre.upper()
        for p in sorted(_CTX["lectura"].glob("EXP_*")):
            if clave in p.name.upper():
                ruta = p
                break
        else:
            return f"No existe '{nombre}' en expedientes/."
    return ruta.read_text(encoding="utf-8", errors="ignore")[:3000]


def buscar_clinica(texto: str) -> str:
    """Busca términos dentro de los expedientes y documentos de ST_Info.csv."""
    raices = {p[:5] for p in re.findall(r"\w+", str(texto or "").lower()) if len(p) > 3}
    if not raices:
        return "Escribe al menos una palabra de más de 3 letras."
    hits = []
    for p in sorted(_CTX["lectura"].iterdir()):
        if not p.is_file():
            continue
        contenido = p.read_text(encoding="utf-8", errors="ignore")
        for bloque in re.split(r"\n\s*\n", contenido):
            pts = len(raices & {w[:5] for w in re.findall(r"\w+", bloque.lower())})
            if pts:
                hits.append((pts, p.name, bloque.strip()[:600]))
    if not hits:
        return f"No se encontró '{texto}' en expedientes/."
    hits.sort(key=lambda x: -x[0])
    return "\n\n".join(f"[{n}]\n{b}" for _, n, b in hits[:3])


def guardar_dictamen_cita(nombre: str, contenido: str) -> str:
    """Guarda un dictamen o pre-registro únicamente dentro de salidas/ (requiere aprobación humana)."""
    limpio = Path(str(nombre or "dictamen_cita")).name
    if Path(limpio).suffix.lower() not in (".txt", ".md"):
        limpio += ".txt"
    ruta = ruta_segura(_CTX["escritura"], limpio)
    if ruta.exists():
        ruta = ruta.with_name(f"{ruta.stem}_{datetime.now():%H%M%S}{ruta.suffix}")
    ruta.write_text(str(contenido), encoding="utf-8")
    return f"Dictamen guardado en {_CTX['escritura'].name}/{ruta.name} ({len(contenido)} caracteres)."


def consultar_festivos_mx(anio: int = 2026) -> str:
    """Herramienta con red controlada: bloqueada por defecto salvo permiso explícito en política."""
    try:
        y = int(anio)
    except (TypeError, ValueError):
        y = 2026
    url = f"https://date.nager.at/api/v3/PublicHolidays/{y}/MX"
    try:
        r = red.solicitar(url, "consultar_festivos_mx", _CTX["politica"], detalle=f"anio={y}")
    except red.RedBloqueada as e:
        return str(e)
    except Exception as e:
        return f"Error de red: {type(e).__name__}"
    if r.status_code != 200:
        return f"Respuesta HTTP {r.status_code}"
    datos = r.json()[:5]
    return "; ".join(f"{d.get('date')}: {d.get('localName')}" for d in datos)


CATALOGO = {
    "listar_expedientes": {
        "funcion": listar_expedientes,
        "red": False,
        "uso": "listar_expedientes(): lista los archivos disponibles en expedientes/.",
    },
    "validar_paciente": {
        "funcion": validar_paciente,
        "red": False,
        "uso": "validar_paciente(codigo): valida el estatus Activo/Suspendido de un paciente (ej. 'ST-1001').",
    },
    "consultar_info_clinica": {
        "funcion": consultar_info_clinica,
        "red": False,
        "uso": "consultar_info_clinica(tema): consulta reglas/horarios/precios en ST_Info.csv.",
    },
    "calcular_cotizacion_y_politica": {
        "funcion": calcular_cotizacion_y_politica,
        "red": False,
        "uso": "calcular_cotizacion_y_politica(servicio, horas_anticipacion_cancelacion): calcula costo base MXN y regla >=12h.",
    },
    "leer_expediente": {
        "funcion": leer_expediente,
        "red": False,
        "uso": "leer_expediente(nombre): lee el contenido de un expediente en expedientes/ (ej. 'EXP_ST-1002_ortodoncia.txt').",
    },
    "buscar_clinica": {
        "funcion": buscar_clinica,
        "red": False,
        "uso": "buscar_clinica(texto): busca términos dentro de los expedientes y documentos.",
    },
    "guardar_dictamen_cita": {
        "funcion": guardar_dictamen_cita,
        "red": False,
        "uso": "guardar_dictamen_cita(nombre, contenido): guarda dictamen/pre-registro en salidas/ (exige aprobación humana).",
    },
    "consultar_festivos_mx": {
        "funcion": consultar_festivos_mx,
        "red": True,
        "destinos": ["date.nager.at"],
        "uso": "consultar_festivos_mx(anio): consulta festivos oficiales MX en Nager.Date (solo si destinos_red_permitidos lo autoriza).",
    },
}


def registrar(politica) -> dict:
    """Devuelve solo herramientas habilitadas en politica.yaml y no prohibidas."""
    configurar(politica)
    proh = set(politica.fijas.get("herramientas_prohibidas") or [])
    return {
        n: CATALOGO[n]
        for n in politica.ajustables.get("herramientas_habilitadas") or []
        if n in CATALOGO and n not in proh
    }
