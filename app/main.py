from fastapi import FastAPI

from app.routes import tareas

from app.database import Base, engine
from app.models.tarea import Tarea

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Manager API",
    description="API profesional de gestión de tareas",
    version="1.0.0"
)

app.include_router(tareas.router)


@app.get("/")
def home():

    return {
        "mensaje": "API funcionando correctamente"
    }