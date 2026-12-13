"""Código LOINC del estudio a partir de la proyección y el lado de la plantilla v0.5.

Capa 2 de Aurora (códigos de estudio LOINC/RSNA Radiology Playbook), decisión de la líder del
proyecto del 19 nov 2026: Aurora Voz asigna el código LOINC del estudio.

Regla: el código se toma de dos campos que la persona ya confirma en la plantilla, la
«Proyección» y el «Lado del estudio». Igual que la plantilla de Excel v0.4, se acepta una
correspondencia exacta o aproximada, y siempre se dice cuál fue (decisión de la líder del
proyecto, 21 nov 2026). Si la combinación no tiene código, no se asigna ninguno y se explica por qué.

Regla 0.3 (decisión de la líder del proyecto, 13 dic 2026): la proyección «Axial (lateral) de
cadera» se resuelve con las propias terminologías, no con la opinión de un radiólogo, igual que el
DeCS decide los sinónimos. LOINC no tiene una vista «axial» de cadera; la axial de cadera es la
proyección axiolateral inferosuperior, que el Playbook nombra por su método, Danelius-Miller
(tipo de vista LP220562-5, RadLex RID43616). La correspondencia es aproximada, porque «axial» no
es un nombre de LOINC y porque el Playbook separa el Danelius-Miller de la lateral con rayo
horizontal y de otras laterales que en la práctica se llaman igual.

Regla 0.4 (13 dic 2026, plantilla v0.5): la lateral, la lateral en rana y la lateral con rayo
horizontal son valores propios de la plantilla y reciben su código exacto del Playbook; la axial
sigue en Danelius-Miller aproximada. Las vistas bilaterales que el Playbook tiene (rana y rayo
horizontal) reciben su código; la axial y la lateral bilaterales no tienen código.

Fuente: LOINC 2.83, LOINC/RSNA Radiology Playbook. El subconjunto completo de cadera, pelvis
y fémur (230 códigos) está en el repositorio de análisis del proyecto
(capa2_loinc/estudios_cadera_pelvis_loinc_2_83.json). Aquí solo van los códigos que
corresponden a los valores de la plantilla.

Licencia de LOINC: el código se muestra siempre junto con su nombre LOINC y con el aviso
AVISO_LOINC, en pantalla y en el expediente.
"""
from __future__ import annotations

VERSION_LOINC = "2.83"
VERSION_REGLA = "0.4"

AVISO_LOINC = (
    "This material contains content from LOINC (http://loinc.org). LOINC is copyright © "
    "Regenstrief Institute, Inc. and the Logical Observation Identifiers Names and Codes (LOINC) "
    "Committee and is available at no cost under the license at http://loinc.org/license. "
    "LOINC® is a registered United States trademark of Regenstrief Institute, Inc."
)

# Códigos del Playbook (LOINC 2.83) para los valores de la plantilla v0.5.
# Clave -> (código, nombre LOINC, correspondencia, nota). Correspondencias como en la hoja
# «Códigos LOINC» de la plantilla de Excel v0.4.
CODIGOS = {
    "pelvis_ap": ("37622-8", "XR Pelvis AP", "exacta", None),
    "cadera_izq_ap": ("36582-5", "XR Hip - left AP", "exacta", None),
    "cadera_der_ap": ("37726-7", "XR Hip - right AP", "exacta", None),
    "cadera_ap_sin_lado": ("36581-7", "XR Hip AP", "exacta", "Lateralidad no especificada."),
    "cadera_bilateral": ("26400-2", "XR Hip - bilateral Single view", "aproximada",
                         "El Playbook no tiene AP bilateral de cadera; el código es de una vista "
                         "bilateral sin tipo de vista."),
    "cadera_axial_izq": ("69141-0", "XR Hip - left Danelius Miller", "aproximada", None),
    "cadera_axial_der": ("39514-5", "XR Hip - right Danelius Miller", "aproximada", None),
    "cadera_axial_sin_lado": ("69132-9", "XR Hip Danelius Miller", "aproximada",
                              "Lateralidad no especificada."),
    "cadera_lat_izq": ("36603-9", "XR Hip - left Lateral", "exacta", None),
    "cadera_lat_der": ("37730-9", "XR Hip - right Lateral", "exacta", None),
    "cadera_lat_sin_lado": ("36602-1", "XR Hip Lateral", "exacta", "Lateralidad no especificada."),
    "cadera_rana_izq": ("36994-2", "XR Hip - left Lateral frog", "exacta", None),
    "cadera_rana_der": ("37729-1", "XR Hip - right Lateral frog", "exacta", None),
    "cadera_rana_bilateral": ("36993-4", "XR Hip - bilateral Lateral frog", "exacta", None),
    "cadera_rana_sin_lado": ("30786-8", "XR Hip Lateral frog", "exacta", "Lateralidad no especificada."),
    "cadera_rayo_izq": ("36987-6", "XR Hip - left Lateral crosstable", "exacta", None),
    "cadera_rayo_der": ("37727-5", "XR Hip - right Lateral crosstable", "exacta", None),
    "cadera_rayo_bilateral": ("36986-8", "XR Hip - bilateral Lateral crosstable", "exacta", None),
    "cadera_rayo_sin_lado": ("36985-0", "XR Hip Lateral crosstable", "exacta", "Lateralidad no especificada."),
}

NOTA_AXIAL = ("LOINC no tiene una vista «axial» de cadera; se usa la axiolateral inferosuperior "
              "(Danelius-Miller) del Playbook.")

# (Proyección, Lado del estudio) -> clave de CODIGOS. Lado None = cualquier lado.
TABLA = {
    ("AP de pelvis", None): "pelvis_ap",
    ("AP de cadera", "Izquierdo"): "cadera_izq_ap",
    ("AP de cadera", "Derecho"): "cadera_der_ap",
    ("AP de cadera", "Sin lado"): "cadera_ap_sin_lado",
    ("AP de cadera", "Bilateral"): "cadera_bilateral",
    ("Axial de cadera", "Izquierdo"): "cadera_axial_izq",
    ("Axial de cadera", "Derecho"): "cadera_axial_der",
    ("Axial de cadera", "Sin lado"): "cadera_axial_sin_lado",
    ("Lateral de cadera", "Izquierdo"): "cadera_lat_izq",
    ("Lateral de cadera", "Derecho"): "cadera_lat_der",
    ("Lateral de cadera", "Sin lado"): "cadera_lat_sin_lado",
    ("Lateral en rana de cadera", "Izquierdo"): "cadera_rana_izq",
    ("Lateral en rana de cadera", "Derecho"): "cadera_rana_der",
    ("Lateral en rana de cadera", "Bilateral"): "cadera_rana_bilateral",
    ("Lateral en rana de cadera", "Sin lado"): "cadera_rana_sin_lado",
    ("Lateral con rayo horizontal de cadera", "Izquierdo"): "cadera_rayo_izq",
    ("Lateral con rayo horizontal de cadera", "Derecho"): "cadera_rayo_der",
    ("Lateral con rayo horizontal de cadera", "Bilateral"): "cadera_rayo_bilateral",
    ("Lateral con rayo horizontal de cadera", "Sin lado"): "cadera_rayo_sin_lado",
}

# Por qué no hay código, cuando no lo hay.
MOTIVOS = {
    ("AP de cadera", None): "Falta el lado del estudio.",
    ("Axial de cadera", None): "Falta el lado del estudio.",
    ("Axial de cadera", "Bilateral"): "La axial es de un solo lado; el Playbook no tiene "
                                      "Danelius-Miller bilateral.",
    ("Lateral de cadera", None): "Falta el lado del estudio.",
    ("Lateral de cadera", "Bilateral"): "El Playbook no tiene una lateral bilateral de una vista.",
    ("Lateral en rana de cadera", None): "Falta el lado del estudio.",
    ("Lateral con rayo horizontal de cadera", None): "Falta el lado del estudio.",
    ("Otra", None): "La proyección «Otra» no tiene código asignado.",
}


def codigo_estudio(proyeccion: str | None, lado: str | None) -> dict:
    """Código LOINC del estudio, o None con el motivo. Nunca lanza excepciones."""
    base = {"loinc": None, "nombre_loinc": None, "correspondencia": None, "nota": None,
            "motivo": None, "proyeccion": proyeccion or None,
            "lado": lado or None, "version_loinc": VERSION_LOINC, "version_regla": VERSION_REGLA}
    if not proyeccion:
        return {**base, "motivo": "Falta la proyección."}
    clave = TABLA.get((proyeccion, lado or None)) or TABLA.get((proyeccion, None))
    if clave:
        codigo, nombre, corresp, nota = CODIGOS[clave]
        if clave.startswith("cadera_axial"):
            nota = " ".join(x for x in (NOTA_AXIAL, nota) if x)
        return {**base, "loinc": codigo, "nombre_loinc": nombre, "correspondencia": corresp, "nota": nota}
    motivo = (MOTIVOS.get((proyeccion, lado or None)) or MOTIVOS.get((proyeccion, None))
              or "No hay código LOINC para esta combinación.")
    return {**base, "motivo": motivo}
