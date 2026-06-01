from pydantic import BaseModel, Field


# =====================
# BASE
# =====================

class TareaBase(BaseModel):

    nombre: str = Field(
        min_length=3,
        max_length=100,
        description="Nombre de la tarea"
    )


# =====================
# CREATE
# =====================

class TareaCreate(TareaBase):

    completada: bool = False


# =====================
# UPDATE
# =====================

class TareaUpdate(TareaBase):

    completada: bool


# =====================
# RESPONSE
# =====================

class TareaResponse(TareaBase):

    id: int
    completada: bool