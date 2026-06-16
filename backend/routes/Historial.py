from fastapi import APIRouter
from models.historial import Historial

router = APIRouter()

historial = []

@router.get("/")
def obtener_historial():
    return historial

@router.post("/")
def guardar_progreso(registro: Historial):

    historial.append(registro.dict())

    return {
        "mensaje": "Progreso guardado"
    }