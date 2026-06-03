from pydantic import BaseModel, Field


class TareaBase(BaseModel):
    nombre: str = Field(
        min_length=3,
        max_length=100,
        description="Nombre de la tarea"
    )


class TareaCreate(TareaBase):
    completada: bool = False


class TareaUpdate(TareaBase):
    completada: bool


class TareaResponse(TareaBase):
    id: int
    completada: bool

    class Config:
        from_attributes = True