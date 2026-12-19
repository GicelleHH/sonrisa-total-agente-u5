# Sonrisa Total Local Soberano · Unidad 5 (OpenVINO GenAI)

Copiloto administrativo y de citas en **Python** para la **Clínica Dental "Sonrisa Total"** (continuidad de Unidades 2, 3 y 4), migrado de la nube (`sonrisa-total-agente-u4`) a ejecución **local en CPU** con **OpenVINO™ GenAI**, compresión **INT4 (NNCF)**, política YAML firmada con huella **SHA-256**, skills gobernadas, guardia de red cerrada (`red_por_defecto: negar`) y paquete verificable con **SBOM CycloneDX 1.5**.

> **Afirmación precisa:** *Inferencia local en CPU (`OpenVINO GenAI` en proceso, 0 puertos abiertos), capacidad de operación sin red (`offline-capable`) en las tareas administrativas definidas y soberanía gobernada por política firmada.*

---

## Estructura del proyecto

```text
Proyecto_U5_SonrisaTotal_Local/
├── agente/                            # Núcleo Python, motor GenAI, política, red, skills y auditoría
├── expedientes/                       # Datos y expedientes sintéticos locales (LFPDPPP)
├── politica/                          # politica.yaml (fijas/ajustables/dueños) y politica.lock (SHA-256)
├── skills/                            # Skills aprobadas (cotizacion-y-politica-citas, consulta-estatus-paciente, registro-dictamen-cita)
├── skills_por_revisar/                # Skill externa insegura rechazada por auditoría (recetar-y-enviar-whatsapp)
├── 01_Design/                         # perfil_equipo.md, HARDWARE_PLAN.md, conversion_ir.md, diagrama_arquitectura.png
├── 03_Evaluation_and_Risk_Assessment/ # comparacion_precisiones.csv/.md, revision_red.md, PRUEBAS_Y_SOBERANIA.md
├── 04_Package/                        # sbom.cdx.json, requirements.lock, MODELOS.md, SOVEREIGNTY.md, VERIFICACION_PAQUETE.md
├── 05_Presentation/                   # GUION_VIDEO_5_A_8_MIN.md
├── 1_instalar_y_probar_u5.ps1         # Script automático todo-en-uno de instalación, modelos y pruebas
├── agente_soberano.py                 # CLI interactivo del agente local
├── perfil_equipo.py                   # Perfil de máquina (CPU, RAM, disco, OpenVINO devices, fórmula M)
├── convertir_modelo.py                # Exportación INT4 con optimum-cli y análisis XML vs BIN
├── comparar_precisiones.py            # Benchmark FP16/INT8/INT4 y mitigación Antes vs Después
├── revisar_red.py                     # Auditoría netstat -ano y guardia de salida HTTP
├── validar_skills.py                  # Auditoría de skills aprobadas/rechazadas y prueba --elegir
├── prueba_soberania.py                # Suite de pruebas en 4 categorías + ejecución SinRed (frío/caliente)
└── empaquetar.py                      # Generador de SBOM, ZIP reproducible y prueba en carpeta limpia
```

*(Por política de seguridad y peso, el repositorio **no incluye** pesos de modelos, `.env`, `.venv/` ni bitácoras `.jsonl`.)*

---

## Instalación reproducible paso a paso (Windows · PowerShell)

1. **Clonar el repositorio:**
   ```powershell
   git clone https://github.com/GicelleHH/sonrisa-total-agente-u5.git
   cd sonrisa-total-agente-u5
   ```

2. **Instalación rápida automática (recomendada):**
   ```powershell
   .\1_instalar_y_probar_u5.ps1
   ```
   O paso a paso manual:
   ```powershell
   python -m venv C:\IA\unidad5\.venv
   C:\IA\unidad5\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   copy env_example.txt .env
   opt_in_out --opt_out
   ```

3. **Dónde descargar los modelos locales (fuera del repositorio):**
   Con internet únicamente durante la instalación inicial, descarga los modelos en `C:\IA\unidad5\modelos\`:
   ```powershell
   python -c "from huggingface_hub import snapshot_download; snapshot_download('OpenVINO/Qwen3-1.7B-int4-ov', local_dir=r'C:\IA\unidad5\modelos\qwen3-1.7b-int4'); snapshot_download('Qwen/Qwen3-0.6B', local_dir=r'C:\IA\unidad5\modelos\originales\Qwen3-0.6B')"
   ```

---

## Cómo ejecutar y verificar (Demo y Pruebas)

```powershell
# 1. Activar entorno virtual (en PowerShell usa Activate.ps1)
C:\IA\unidad5\.venv\Scripts\Activate.ps1

# 2. Validar política firmada (politica.lock) y skills
python -m agente.politica
python validar_skills.py

# 3. Arrancar agente local interactivo (funciona sin red tras instalar modelos)
python agente_soberano.py

# 4. Consulta directa en una línea (usa comillas simples en PowerShell por el signo $)
python agente_soberano.py --consulta 'Hola, soy ST-1001. Cotiza una Limpieza Dental y dime si cancelar con 10 horas de anticipación genera cargo'

# 5. Evidencias de red, pruebas de soberanía SinRed y empaquetado con SBOM
python revisar_red.py
python prueba_soberania.py
python empaquetar.py --version 1.0.0
```
