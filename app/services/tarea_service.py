import json
import os

ARCHIVO = "app/data/tareas.json"


# =====================
# CARGAR TAREAS
# =====================

def cargar_tareas() -> list[dict]:

    if not os.path.exists(ARCHIVO):
        return []

    try:

        with open(
            ARCHIVO,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    except json.JSONDecodeError:
        return []


# =====================
# GUARDAR TAREAS
# =====================

def guardar_tareas(
    tareas: list[dict]
) -> None:

    with open(
        ARCHIVO,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            tareas,
            f,
            indent=4,
            ensure_ascii=False
        )


# =====================
# GENERAR ID
# =====================

def generar_id(
    tareas: list[dict]
) -> int:

    if not tareas:
        return 1

    return max(
        tarea["id"]
        for tarea in tareas
    ) + 1


# =====================
# BUSCAR TAREA
# =====================

def buscar_tarea(
    id: int,
    tareas: list[dict]
) -> dict | None:

    for tarea in tareas:

        if tarea["id"] == id:
            return tarea

    return None