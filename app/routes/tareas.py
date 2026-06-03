from fastapi import (
    APIRouter,
    HTTPException,
    status,
    Depends
)

from sqlalchemy.orm import Session

from app.schemas.tarea import (
    TareaCreate,
    TareaUpdate,
    TareaResponse
)

from app.models.tarea import Tarea

from app.database import get_db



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
    tarea: TareaCreate,
    db: Session = Depends(get_db)
):

    nueva_tarea = Tarea(
        nombre=tarea.nombre,
        completada=tarea.completada
    )

    db.add(nueva_tarea)

    db.commit()

    db.refresh(nueva_tarea)

    return nueva_tarea


# =====================
# READ ALL
# =====================

@router.get(
    "",
    response_model=list[TareaResponse]
)
def obtener_tareas(
    db: Session = Depends(get_db)
):

    return db.query(Tarea).all()


# =====================
# READ COMPLETADAS
# =====================

@router.get(
    "/completadas",
    response_model=list[TareaResponse]
)
def obtener_completadas(
    db: Session = Depends(get_db)
):

    return db.query(Tarea).filter(
        Tarea.completada == True
    ).all()


# =====================
# READ PENDIENTES
# =====================

@router.get(
    "/pendientes",
    response_model=list[TareaResponse]
)
def obtener_pendientes(
    db: Session = Depends(get_db)
):

    return db.query(Tarea).filter(
        Tarea.completada == False
    ).all()

# =====================
# READ ONE
# =====================

@router.get(
    "/{id}",
    response_model=TareaResponse
)
def obtener_tarea(
    id: int,
    db: Session = Depends(get_db)
):

    tarea = db.query(Tarea).filter(
        Tarea.id == id
    ).first()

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
    tarea_actualizada: TareaUpdate,
    db: Session = Depends(get_db)
):

    tarea = db.query(Tarea).filter(
        Tarea.id == id
    ).first()

    if not tarea:

        raise HTTPException(
            status_code=404,
            detail="Tarea no encontrada"
        )

    tarea.nombre = tarea_actualizada.nombre
    tarea.completada = tarea_actualizada.completada

    db.commit()

    db.refresh(tarea)

    return tarea


# =====================
# COMPLETAR
# =====================

@router.patch(
    "/{id}/completar",
    response_model=TareaResponse
)
def completar_tarea(
    id: int,
    db: Session = Depends(get_db)
):

    tarea = db.query(Tarea).filter(
        Tarea.id == id
    ).first()

    if not tarea:

        raise HTTPException(
            status_code=404,
            detail="Tarea no encontrada"
        )

    tarea.completada = True

    db.commit()

    db.refresh(tarea)

    return tarea


# =====================
# DELETE
# =====================

@router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def eliminar_tarea(
    id: int,
    db: Session = Depends(get_db)
):

    tarea = db.query(Tarea).filter(
        Tarea.id == id
    ).first()

    if not tarea:

        raise HTTPException(
            status_code=404,
            detail="Tarea no encontrada"
        )

    db.delete(tarea)

    db.commit()