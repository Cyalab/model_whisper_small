# Código LOINC del estudio (capa 2)

Rama `loinc-estudio`, sobre `ocr-notas`. Pedido por la líder del proyecto el 19 nov 2026.

## Qué hace

Aurora Voz asigna a cada expediente el **código LOINC del estudio** (LOINC/RSNA Radiology Playbook, versión 2.83) a partir de dos campos que la persona ya confirma en la plantilla v0.4: la **Proyección** y el **Lado del estudio**.

| Proyección | Lado del estudio | Código LOINC | Nombre LOINC | Correspondencia |
|---|---|---|---|---|
| AP de pelvis | cualquiera | 37622-8 | XR Pelvis AP | exacta |
| AP de cadera | Izquierdo | 36582-5 | XR Hip - left AP | exacta |
| AP de cadera | Derecho | 37726-7 | XR Hip - right AP | exacta |
| AP de cadera | Sin lado | 36581-7 | XR Hip AP | exacta (lateralidad no especificada) |
| AP de cadera | Bilateral | 26400-2 | XR Hip - bilateral Single view | **aproximada**: el Playbook no tiene AP bilateral de cadera |
| AP de cadera | vacío | sin código | — | falta el lado |
| Axial (lateral) de cadera | cualquiera | sin código | — | **Pendiente**: los radiólogos deciden a qué vista del Playbook corresponde |
| Otra | cualquiera | sin código | — | — |

**Regla 0.2 (21 nov 2026, decisión de la líder del proyecto):** igual que la plantilla de Excel v0.4, se acepta una correspondencia exacta o aproximada, y el expediente y la pantalla dicen siempre cuál fue (`correspondencia` y `nota`). Antes (regla 0.1) solo se asignaban códigos exactos. Si la combinación no tiene código, no se asigna ninguno y se muestra el motivo.

## Dónde aparece

1. **En la pantalla**, debajo de la plantilla: el código, su nombre LOINC y de qué proyección y lado salió. Se recalcula cada vez que la persona cambia la proyección o el lado.
2. **En el prellenado** (`/api/transcribir`, `/api/ocr`, `/api/prellenar`): `estudio_loinc` con el código **propuesto** a partir de la proyección y el lado propuestos.
3. **En el expediente** (`/api/guardar`): `plantilla.estudio_loinc` con el código **definitivo**, calculado con lo que **confirmó** la persona, no con lo que propuso el sistema. Guarda la versión de LOINC (`2.83`) y de la regla (`0.1`).
4. `/api/loinc` (POST `{proyeccion, lado}`): el código y el aviso de licencia, para la pantalla.

## Licencia de LOINC

La licencia pide mostrar el código junto con su nombre LOINC y el aviso de Regenstrief. Las dos cosas aparecen en la pantalla (`loinc.AVISO_LOINC`).

## Fuente

Los tres códigos salen del subconjunto de cadera, pelvis y fémur (230 códigos) que extrajo la líder del proyecto de LOINC 2.83, en el repositorio de análisis (`capa2_loinc/estudios_cadera_pelvis_loinc_2_83.json`). La prueba `test_codigos_existen_en_el_subconjunto_del_playbook` comprueba, si ese archivo está disponible, que cada código existe, está activo y tiene el mismo nombre.

## Pendientes

- **Axial (lateral) de cadera**: los radiólogos dicen a qué vista corresponde (en el Playbook hay lateral, lateral en rana, lateral con rayo horizontal y lateral verdadera).
- **Lista corta**: los radiólogos marcan qué estudios se usan en sus hospitales; si aparece otra proyección, se agrega a la plantilla y a la tabla.
- **Integración con Aurora**: cuando Aurora envíe la proyección y la lateralidad del DICOM, el código podrá proponerse desde ahí.

## Pruebas

```bash
python tests/test_loinc.py
```

Solo usan textos inventados.

## Regla 0.3 (13 dic 2026)

Decisión de la líder del proyecto: la axial de cadera se resuelve con las terminologías, no con la opinión de un radiólogo (mismo criterio que el DeCS para los sinónimos).

- LOINC 2.83 no tiene una vista «axial» de cadera. La axial de cadera es la proyección axiolateral inferosuperior, que el Playbook nombra Danelius-Miller (LP220562-5; RadLex RID43616).
- «Axial (lateral) de cadera»: izquierda 69141-0, derecha 39514-5, sin lado 69132-9; correspondencia **aproximada**, con nota.
- Bilateral: sin código (la axial es de un lado; no hay Danelius-Miller bilateral). Lado vacío: sin código.
- Pruebas: 2 nuevas (38 en total); los códigos se verifican contra el subconjunto de 230 códigos del Playbook.
- Pendiente de diseño: la plantilla v0.4 tiene un solo valor «Axial (lateral)». Para dar código exacto a la lateral, la lateral en rana y la lateral con rayo horizontal (todas existen en el Playbook) hay que separar esos valores en la plantilla.

## Regla 0.4 y plantilla v0.5 (13 dic 2026)

Decisión de la líder del proyecto: separar las vistas laterales en la plantilla (v0.5).

- Proyección: «AP de pelvis», «AP de cadera», «Axial de cadera», «Lateral de cadera», «Lateral en rana de cadera», «Lateral con rayo horizontal de cadera», «Otra».
- Axial: Danelius-Miller, aproximada (sin cambio desde la 0.3).
- Lateral: 36603-9 izq., 37730-9 der., 36602-1 sin lado; exacta. Bilateral sin código.
- Lateral en rana: 36994-2 izq., 37729-1 der., 36993-4 bilateral, 30786-8 sin lado; exacta.
- Lateral con rayo horizontal: 36987-6 izq., 37727-5 der., 36986-8 bilateral, 36985-0 sin lado; exacta.
- Diccionario v0.2: «proyección lateral» deja de ser sinónimo de la axial; la axial lleva RID43616 (Danelius-Miller) y el sinónimo «axiolateral»; términos nuevos «proyección lateral» (RID10523), «lateral en posición de rana» (RID50107) y «lateral con rayo horizontal» (RID45782). 39 términos, 32 con RID, 25 sinónimos, 4 abreviaturas.
- Pruebas: 40 (2 nuevas).

## Diccionario v0.3 (14 dic 2026)

- «Multifragmentaria» deja de ser sinónimo de «conminuta» y pasa a término propio (hallazgo, sin RID). Definición del Dr. Gener Avilés Rodríguez (decisión de María): multifragmentaria = tres o más fragmentos; conminuta = astillamiento o trituración, como el DeCS «Fracturas Conminutas». No llena la casilla «Conminución».
- 40 términos, 32 con RID, 24 sinónimos, 4 abreviaturas. Pruebas: 42.
