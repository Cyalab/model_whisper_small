# Entorno de referencia de Aurora Voz

Decisión de María (16 dic 2026): **el entorno de Tubalkaal es la referencia.** Lo que
corre ahí, con estas versiones, es lo que se reporta en los artículos. Tubalkaal es el
entorno de **desarrollo y evaluación**, no de producción.

| Elemento | Valor |
|---|---|
| Equipo | Tubalkaal, CNS-IPICyT (partición `nodos_standard`, 16 núcleos, sin GPU) |
| Código | rama `loinc-estudio`, commit `f9009ce` (sin cambios en el código) |
| Modelo | `openai/whisper-small`, revisión `973afd24965f72e36ca33b3055d56a652f456b4d` |
| Copia del modelo | local, en `auroravoz/modelos/hf` (`HF_HOME`); al correr no se consulta Hugging Face (`HF_HUB_OFFLINE=1`) |
| Python | 3.11 (entorno de conda en `auroravoz/env`, canal conda-forge, con ffmpeg) |
| torch | 2.16.0, versión solo procesador |
| transformers | 5.27.1 |
| Dispositivo | procesador (`device=-1` en `servidor.py`) |

Estructura en Tubalkaal:

```
auroravoz/
├── modelos/model_whisper_small/   este repositorio
├── modelos/hf/                     copia local de Whisper Small
├── datos/                          datos de evaluación
├── evaluacion_dental/              scripts (repositorio aurora-analisis)
└── env/                            entorno de conda
```

Pendiente: fijar las versiones de soundfile, fastapi, uvicorn, pydantic y
python-multipart con `pip freeze` en el entorno de Tubalkaal.
