from fastapi import (
    APIRouter,
    HTTPException,
    status
)

from app.models.tarea import (
    TareaCreate,
    TareaUpdate,
    TareaResponse
)

from app.services.tarea_service import (
    cargar_tareas,
    guardar_tareas,
    generar_id,
    buscar_tarea
)

router = APIRouter(
    prefix="/tareas",
    tags=["Tareas"]
)


# =====================
# CREATE
# =====================

@router.post(
    "",
    response_model=TareaResponse,
    status_code=status.HTTP_201_CREATED
)
def crear_tarea(
    tarea: TareaCreate
):

    tareas = cargar_tareas()

    nueva_tarea = {
        "id": generar_id(tareas),
        "nombre": tarea.nombre,
        "completada": tarea.completada
    }

    tareas.append(nueva_tarea)

    guardar_tareas(tareas)

    return nueva_tarea


# =====================
# READ ALL
# =====================

@router.get(
    "",
    response_model=list[TareaResponse]
)
def obtener_tareas():

    return cargar_tareas()


# =====================
# READ COMPLETADAS
# =====================

@router.get(
    "/completadas",
    response_model=list[TareaResponse]
)
def obtener_completadas():

    tareas = cargar_tareas()

    return [
        tarea
        for tarea in tareas
        if tarea["completada"]
    ]


# =====================
# READ PENDIENTES
# =====================

@router.get(
    "/pendientes",
    response_model=list[TareaResponse]
)
def obtener_pendientes():

    tareas = cargar_tareas()

    return [
        tarea
        for tarea in tareas
        if not tarea["completada"]
    ]


# =====================
# READ ONE
# =====================

@router.get(
    "/{id}",
    response_model=TareaResponse
)
def obtener_tarea(id: int):

    tareas = cargar_tareas()

    tarea = buscar_tarea(id, tareas)

    if not tarea:

        raise HTTPException(
            status_code=404,
            detail="Tarea no encontrada"
        )

    return tarea


# =====================
# UPDATE
# =====================

@router.put(
    "/{id}",
    response_model=TareaResponse
)
def actualizar_tarea(
    id: int,
    tarea_actualizada: TareaUpdate
):

    tareas = cargar_tareas()

    tarea = buscar_tarea(id, tareas)

    if not tarea:

        raise HTTPException(
            status_code=404,
            detail="Tarea no encontrada"
        )

    tarea["nombre"] = tarea_actualizada.nombre
    tarea["completada"] = tarea_actualizada.completada

    guardar_tareas(tareas)

    return tarea


# =====================
# COMPLETAR
# =====================

@router.patch(
    "/{id}/completar",
    response_model=TareaResponse
)
def completar_tarea(id: int):

    tareas = cargar_tareas()

    tarea = buscar_tarea(id, tareas)

    if not tarea:

        raise HTTPException(
            status_code=404,
            detail="Tarea no encontrada"
        )

    tarea["completada"] = True

    guardar_tareas(tareas)

    return tarea


# =====================
# DELETE
# =====================

@router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def eliminar_tarea(id: int):

    tareas = cargar_tareas()

    tarea = buscar_tarea(id, tareas)

    if not tarea:

        raise HTTPException(
            status_code=404,
            detail="Tarea no encontrada"
        )

    tareas.remove(tarea)

    guardar_tareas(tareas)

    return None