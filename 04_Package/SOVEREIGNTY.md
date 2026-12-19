# Revisión de Soberanía y Decisión de Liberación (`SOVEREIGNTY.md`)

**Proyecto:** Sonrisa Total Local Soberano (`sonrisa-total-agente-u5`)
**Responsable:** Gicelle Hernández Hernández · **Fecha:** 2026-12-18
**Afirmación evaluada:** *Inferencia local en CPU (`OpenVINO GenAI` en proceso), operación sin red (`offline-capable`) en las tareas clínicas administrativas definidas y soberanía gobernada por política YAML firmada.*

## 1. Conteo exacto de localidad
- **7 de 7 componentes en tiempo de ejecución** corren 100% local (`agente_soberano.py`, `MotorGenAI`, `politica.yaml/.lock`, `skills/`, `herramientas.py`, `auditoria.jsonl`, `red.py`).
- **7 de 8 componentes del ciclo completo** son locales, excluyendo únicamente la descarga inicial de instalación (`PyPI` + `Hugging Face Hub`) declarada en `README.md`.

## 2. Evidencia de verificación y mitigación
- **Política:** Firmada por Gicelle Hernández Hernández el 2026-12-18 21:26 (SHA-256: 22d4ff7c27fd116d) (5/5 categorías con dueño).
- **Red y SinRed:** `0` puertos en `netstat -ano`; `date.nager.at` bloqueado; intentos_salida=0.
- **Frío/caliente CPU:** fría=8.35s.
- **Mitigación Antes vs. Después:** `0/4` (`2.9 s`) -> **`4/4` (`1.95 s`)**.
- **Paquete y SBOM:** ``dist/sonrisatotal_soberano_v1.0.0.zip` (518.6 KB)` · ``04_Package/sbom.cdx.json` (72 librerías + 3 modelos)` verificado en carpeta temporal limpia sin `.env`, pesos ni logs PII.

## 3. Decisión de liberación
### **Decisión: `PASS` (operación demostrativa con datos sintéticos) · `CONDITIONAL` (clínica real en producción)**
- **Por qué `PASS` (evidencia, no confianza):** Todos los controles medidos aprobaron (`0` puertos abiertos, `0` intentos de salida bajo `SinRed`, `4/4` tras mitigación, `0` PII en `auditoria.jsonl`, firma SHA-256 válida y paquete verificado en limpio).
- **Qué impediría liberar en entorno clínico real de inmediato:** Faltaría cifrado BitLocker obligatorio del disco en reposo, aviso de privacidad LFPDPPP firmado, control de cuentas Windows por recepcionista y validación clínica humana obligatoria.

## 4. Dos aprendizajes y una limitación
1. **Modelos locales `1.7B INT4` + herramientas deterministas:** Un modelo pequeño por sí solo falla precios/reglas exactas (`1/4`), pero acoplado con herramientas Python logra `4/4` usando ~`1.2 GB` de RAM.
2. **Local no equivale automáticamente a soberano:** Fue indispensable desactivar explícitamente `OPENVINO_TELEMETRY_OPTOUT=1` y fijar `registrar_conversacion: false` para no exponer nombres ni prompts.
3. **Limitación restante:** Los datos procesados en RAM durante la inferencia carecen de enclave cifrado por hardware (Intel TDX/SGX) en PC de escritorio y no se probó concurrencia multiusuario.
