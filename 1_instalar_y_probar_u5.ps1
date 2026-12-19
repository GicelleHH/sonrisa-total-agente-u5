<#
.SYNOPSIS
    Instalador y ejecutor integral de Sonrisa Total Local Soberano (Unidad 5).
.DESCRIPTION
    1. Crea el entorno virtual en C:\IA\unidad5\.venv (fuera de Documents/OneDrive y fuera del repo).
    2. Instala requirements.txt y desactiva telemetría de OpenVINO (OPENVINO_TELEMETRY_OPTOUT=1).
    3. Descarga los modelos OpenVINO IR desde Hugging Face en C:\IA\unidad5\modelos\.
    4. Ejecuta perfil_equipo, convertir_modelo, comparar_precisiones, revisar_red, validar_skills,
       prueba_soberania, empaquetar, diagrama y el reporte DOCX/PDF con tus métricas reales.
#>

$ErrorActionPreference = "Continue"
$Proyecto = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Proyecto

Write-Host "`n=== Sonrisa Total Local Soberano (U5) · Instalación y Pruebas Reales ===" -ForegroundColor Cyan

function Run-Checked([string]$StepName, [scriptblock]$Action) {
    & $Action
    if ($LASTEXITCODE -ne 0) {
        throw "Falló el paso: $StepName (código $LASTEXITCODE)"
    }
}

# 1. Buscar Python 3.10 - 3.13 (sin fallar si py escribe en stderr)
$PyCmd = $null
if (Get-Command py -ErrorAction SilentlyContinue) {
    foreach ($ver in @("-3.12", "-3.13", "-3.11", "-3")) {
        cmd /c "py $ver --version >nul 2>nul"
        if ($LASTEXITCODE -eq 0) { $PyCmd = @("py", $ver); break }
    }
}
if (-not $PyCmd -and (Get-Command python -ErrorAction SilentlyContinue)) {
    cmd /c "python --version >nul 2>nul"
    if ($LASTEXITCODE -eq 0) { $PyCmd = @("python") }
}
if (-not $PyCmd) {
    throw "No se encontró Python en PATH. Instala Python 3.12 desde python.org y vuelve a ejecutar."
}
Write-Host "[OK] Python detectado: $($PyCmd -join ' ')" -ForegroundColor Green

$VenvDir = "C:\IA\unidad5\.venv"
$ModelosDir = "C:\IA\unidad5\modelos"
New-Item -ItemType Directory -Force -Path "C:\IA\unidad5", $ModelosDir | Out-Null

if (-not (Test-Path "$VenvDir\Scripts\python.exe")) {
    Write-Host "-> Creando entorno virtual en $VenvDir..." -ForegroundColor Yellow
    if ($PyCmd.Count -eq 2) { & $PyCmd[0] $PyCmd[1] -m venv $VenvDir } else { & $PyCmd[0] -m venv $VenvDir }
}

$Py = "$VenvDir\Scripts\python.exe"
$Pip = "$VenvDir\Scripts\pip.exe"

Write-Host "-> Instalando dependencias de requirements.txt..." -ForegroundColor Yellow
Run-Checked "pip upgrade" { & $Py -m pip install --upgrade pip }
Run-Checked "pip install -r requirements.txt" { & $Pip install -r requirements.txt }

$env:OPENVINO_TELEMETRY_OPTOUT = "1"
if (Test-Path "$VenvDir\Scripts\opt_in_out.exe") {
    & "$VenvDir\Scripts\opt_in_out.exe" --opt_out | Out-Null
}

if (-not (Test-Path ".env")) {
    Copy-Item "env_example.txt" ".env"
    Write-Host "[OK] Archivo .env local creado desde env_example.txt" -ForegroundColor Green
}

# 2. Descarga inicial de modelos desde Hugging Face (declarada en README)
Write-Host "-> Descargando modelos OpenVINO IR en $ModelosDir (solo primera vez)..." -ForegroundColor Yellow
$PyDownload = @'
from pathlib import Path
from huggingface_hub import snapshot_download

base = Path(r"C:\IA\unidad5\modelos")
lista = [
    ("OpenVINO/Qwen3-1.7B-int4-ov", base / "qwen3-1.7b-int4", "openvino_model.xml"),
    ("Qwen/Qwen3-0.6B", base / "originales" / "Qwen3-0.6B", "config.json"),
    ("OpenVINO/Qwen3-0.6B-fp16-ov", base / "qwen3-0.6b-fp16", "openvino_model.xml"),
    ("OpenVINO/Qwen3-0.6B-int8-ov", base / "qwen3-0.6b-int8", "openvino_model.xml"),
    ("OpenVINO/Qwen3-0.6B-int4-ov", base / "qwen3-0.6b-int4", "openvino_model.xml"),
]
for repo, dest, clave in lista:
    if (dest / clave).exists():
        print(f"[LISTO] {repo} -> {dest}")
        continue
    print(f"-> Descargando {repo} en {dest}...")
    dest.mkdir(parents=True, exist_ok=True)
    snapshot_download(repo_id=repo, local_dir=str(dest))
print("[OK] Todos los modelos descargados.")
'@
Run-Checked "Descarga modelos Hugging Face" { $PyDownload | & $Py - }

# 3. Validar política firmada (y regenerar candado si hiciera falta)
& $Py -m agente.politica
if ($LASTEXITCODE -ne 0) {
    Run-Checked "Firmar politica" { & $Py -m agente.politica --firmar "Gicelle Hernández Hernández" }
}

# 4. Ejecutar mediciones reales en tu equipo (Ryzen 5 7600 / 16 GB RAM)
Write-Host "`n-> Paso 1/8: Perfilando hardware real..." -ForegroundColor Cyan
Run-Checked "perfil_equipo.py" { & $Py perfil_equipo.py }

Write-Host "`n-> Paso 2/8: Convirtiendo Qwen3-0.6B a INT4 (--sym)..." -ForegroundColor Cyan
Run-Checked "convertir_modelo.py" { & $Py convertir_modelo.py }

Write-Host "`n-> Paso 3/8: Comparando precisiones FP16/INT8/INT4 y mitigación..." -ForegroundColor Cyan
Run-Checked "comparar_precisiones.py" { & $Py comparar_precisiones.py }

Write-Host "`n-> Paso 4/8: Revisando red y netstat -ano..." -ForegroundColor Cyan
Run-Checked "revisar_red.py" { & $Py revisar_red.py }

Write-Host "`n-> Paso 5/8: Validando skills aprobadas y rechazadas..." -ForegroundColor Cyan
Run-Checked "validar_skills.py" { & $Py validar_skills.py }

Write-Host "`n-> Paso 6/8: Ejecutando prueba integral de soberanía (SinRed + frío/caliente)..." -ForegroundColor Cyan
Run-Checked "prueba_soberania.py" { & $Py prueba_soberania.py }

Write-Host "`n-> Paso 7/8: Generando diagrama y empaquetando ZIP + SBOM + carpeta limpia..." -ForegroundColor Cyan
Run-Checked "generar_diagrama_u5.py" { & $Py generar_diagrama_u5.py }
Run-Checked "empaquetar.py" { & $Py empaquetar.py --version 1.0.0 }

Write-Host "`n-> Paso 8/8: Generando reporte DOCX/PDF con tus mediciones reales..." -ForegroundColor Cyan
Run-Checked "generar_reporte_u5_gicelle.py" { & $Py generar_reporte_u5_gicelle.py }

Write-Host "`n=== TODO LISTO ===" -ForegroundColor Green
Write-Host "Reporte generado: hernandez_gicelle_unidad5.pdf"
Write-Host "Para probar manualmente en vivo antes de grabar:"
Write-Host "  C:\IA\unidad5\.venv\Scripts\Activate.ps1"
Write-Host "  python agente_soberano.py"
