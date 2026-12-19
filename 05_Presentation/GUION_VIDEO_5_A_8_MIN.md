# Guion Minuto a Minuto para Video Unidad 5 · Sonrisa Total (Gicelle)

> **Reglas clave de la rúbrica:**
> - **Duración:** Entre **5:00 y 8:00 minutos** (nunca pases de `8:00`).
> - **Toma continua sin cortes en Secciones 3 y 4 (`2:30 – 6:05`):** desde arrancar desde el `README`, ejecutar las consultas, revisar `netstat -ano`, apagar el Wi-Fi de Windows, correr `prueba_soberania.py` y enseñar `auditoria.jsonl`.
> - **No digas `"100% privado"`:** usa **"inferencia local en CPU y capaz de trabajar sin internet (offline-capable)"**.

---

## Preparación ANTES de grabar (1 minuto)
1. Abre **PowerShell** en la mitad **izquierda** con letra grande (`Ctrl + Rueda` o `Ctrl + +`) y activa el entorno:
   ```powershell
   cd "donde-tengas\Proyecto_U5_SonrisaTotal_Local"
   C:\IA\unidad5\.venv\Scripts\Activate.ps1
   cls
   ```
2. Abre **Administrador de tareas (`Ctrl + Shift + Esc`) → Rendimiento** en la mitad **derecha** (deja visible CPU, Memoria y GPU).
3. Ten abiertas en pestañas en orden:
   `01_Design/perfil_equipo.md`, `expedientes/EXP_ST-1001_limpieza.txt`, `01_Design/diagrama_arquitectura.png`, `01_Design/conversion_ir.md`, `01_Design/HARDWARE_PLAN.md`, `README.md`, `03_Evaluation_and_Risk_Assessment/PRUEBAS_Y_SOBERANIA.md`, `politica/politica.yaml`, `03_Evaluation_and_Risk_Assessment/comparacion_precisiones.md`, `04_Package/sbom.cdx.json`, `04_Package/SOVEREIGNTY.md` y el navegador en `https://huggingface.co/OpenVINO/Qwen3-1.7B-int4-ov`.

---

## SECCIÓN 1 · Problema y perfil de tu PC (`0:00 – 1:10`)
- **En pantalla:** `01_Design/perfil_equipo.md` + **Administrador de tareas (Rendimiento: CPU, Memoria, GPU)** + `expedientes/EXP_ST-1001_limpieza.txt`.
- **Qué decir:**
  > *"Hola, soy Gicelle Hernández y presento mi proyecto de Unidad 5: **Sonrisa Total Local Soberano**, continuidad de mi clínica dental de las Unidades 3 y 4.*
  > *El problema en recepción era un promedio de 19 minutos por solicitud y 3 errores de 6 casos, con ~20% de inasistencias. En la Unidad 4 lo resolvimos enviando prompts a Gemini Cloud y LangSmith, pero bajo la LFPDPPP mandar datos reales de pacientes a servidores externos implica riesgo de fuga, dependencia de internet y límite gratuito de 15 peticiones por minuto. Todo lo que ven aquí en `expedientes/` son datos sintéticos.*
  > *Mi afirmación es: **inferencia local en CPU mediante OpenVINO GenAI en proceso, capacidad offline-capable sin internet y soberanía gobernada por política YAML firmada**. Como ven en mi Administrador de tareas y en `perfil_equipo.md`, estoy en Windows 11 con un **AMD Ryzen 5 7600 de 6 núcleos**, **16 GB de RAM** (presupuesto 75% de 12 GB), sin NPU Intel dedicada y con una **AMD Radeon RX 6750 XT de 12 GB** que no utilizo aquí porque todo corre estable en CPU.*
  > *Correr un modelo local no basta para garantizar soberanía porque logs en texto plano o telemetría oculta pueden filtrar datos; por eso desactivamos la telemetría de OpenVINO y bloqueamos guardar conversaciones en el log. Lo único que usa internet es la descarga inicial al instalar."*

---

## SECCIÓN 2 · Diseño, diagrama y compresión (`1:10 – 2:30`)
- **En pantalla:** `01_Design/diagrama_arquitectura.png` -> Model Card en Hugging Face (`OpenVINO/Qwen3-1.7B-int4-ov`) -> `01_Design/conversion_ir.md` -> `01_Design/HARDWARE_PLAN.md`.
- **Qué decir:**
  > *"En el diagrama comparo el antes en la nube contra la frontera local actual. Cuando recepción escribe una consulta, el orquestador verifica la firma SHA-256 de la política, elige la skill aprobada, consulta datos solo en `expedientes/` mediante herramientas deterministas y responde con `OpenVINO GenAI` en CPU sin abrir puertos, mientras `red.py` bloquea toda salida a internet.*
  > *Elegí `OpenVINO/Qwen3-1.7B-int4-ov` en Hugging Face. Con la fórmula `M = P × (Q ÷ 8) × 1.2`, ocupa alrededor de 1.2 GB medidos dentro de mis 12 GB disponibles. Si corriera en una máquina con poca RAM donde no cupiera, la alternativa de respaldo sería mi arquitectura U4 en la nube anonimizando antes los folios y nombres. Elegí OpenVINO GenAI incrustado en Python en lugar de OVMS en Docker para no exponer puertos ni contenedores.*
  > *En `conversion_ir.md` muestro la compresión de `Qwen3-0.6B` con `optimum-cli` a INT4: bajó ~73% de peso en disco. Al comprimir ganamos velocidad, pero el modelo base fallaba precios y reglas exactas (solo 1 de 4). Mi hipótesis fue que delegando precios y la regla de 12 horas a funciones exactas en Python subiríamos a 4 de 4 —y sí se cumplió."*

---

## SECCIÓN 3 · Demo en vivo (`2:30 – 4:25` — **SIN CORTES HASTA TERMINAR SECCIÓN 4**)
- **En pantalla:** Muestra `README.md` (sección de modelos y arranque) -> PowerShell (izquierda) + Administrador de tareas (derecha).
- **Comandos (pega DE UNO EN UNO):**
  ```powershell
  python -m agente.politica
  python agente_soberano.py
  ```
  Cuando cargue `Tú:` (tarda ~10–15 s; señala la RAM subiendo en el Administrador de tareas), pega:
  ```text
  Hola, soy ST-1001. Cotiza una Limpieza Dental y dime si cancelar con 10 horas de anticipación genera cargo
  ```
  *(Señala el pico de CPU en el Administrador de tareas y luego el precio exacto `$650.00 MXN`, regla `< 12 h`, latencia y tokens/s).*
  Luego pega para probar **aprobación humana `[s/n]`**:
  ```text
  Audita la cita de ST-1002 y guarda el dictamen en salidas
  ```
  Cuando pregunte `¿Autorizas guardar este archivo en salidas/? (s/n):`, responde **`s`**, espera que guarde y sal con **`/salir`**.

---

## SECCIÓN 4 · Red cerrada, Wi-Fi apagado y pruebas (`4:25 – 6:05` — **CONTINÚA SIN CORTES**)
- **Pega uno por uno:**
  ```powershell
  netstat -ano | findstr "8000 8501"
  python revisar_red.py
  ```
  *(Explica: 0 puertos en 8000/8501 y `date.nager.at` bloqueado por `red_por_defecto: negar`).*
- **Apaga el Wi-Fi / Red en la esquina inferior derecha de Windows** (que se vea sin internet) y pega uno por uno:
  ```powershell
  python agente_soberano.py --consulta 'Hola, soy ST-1001. Cotiza una Limpieza Dental y dime si cancelar con 10 horas de anticipación genera cargo'
  python prueba_soberania.py
  Get-Content evidencias\auditoria.jsonl -Tail 5
  ```
- Abre **`03_Evaluation_and_Risk_Assessment/PRUEBAS_Y_SOBERANIA.md`** y señala las 4 categorías, el bloqueo `../.env` y `ST-1004` Suspendido.
- **Di:** *"Contando componentes: **7 de 7 en ejecución son locales** (7 de 8 en todo el proyecto, aceptando PyPI y Hugging Face solo en instalación). No probamos concurrencia multiusuario simultánea, lo cual documentamos como límite."*

---

## SECCIÓN 5 · Política, mitigación, SBOM y cierre (`6:05 – 7:30`)
*(Ya puedes reactivar el Wi-Fi).*
- Muestra **`politica/politica.yaml`** (`fijas` con SHA-256 vs `ajustables`) y **`03_Evaluation_and_Risk_Assessment/comparacion_precisiones.md`** (`1/4` antes vs `4/4` después).
- En PowerShell corre:
  ```powershell
  python validar_skills.py
  python empaquetar.py --version 1.0.0
  ```
  *(Señala el rechazo de `recetar-y-enviar-whatsapp`, el SBOM, el ZIP sin `.env` ni pesos y la verificación en carpeta limpia).*
- Muestra **`04_Package/sbom.cdx.json`** y cierra en **`04_Package/SOVEREIGNTY.md`**:
  > *"Mi decisión es **PASS** para uso demostrativo sintético —basada en evidencia medida, no en confianza— y **CONDITIONAL** para producción clínica real, porque faltaría cifrado BitLocker obligatorio, aviso LFPDPPP firmado y cuentas por recepcionista. Cierro con 2 aprendizajes —1.7B INT4 con herramientas deterministas alcanza 4/4 con poca RAM, y correr local exige apagar telemetría y logs explícitamente— y 1 limitación: sin enclave físico Intel TDX/SGX en memoria. Gracias."*
