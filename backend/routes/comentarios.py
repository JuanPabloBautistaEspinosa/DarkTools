from fastapi import APIRouter, HTTPException
from models.comentario import Comentario

router = APIRouter()

comentarios = []

@router.get("/")
def obtener_comentarios():
    return comentarios

@router.post("/")
def crear_comentario(comentario: Comentario):

    comentarios.append(comentario.dict())

    return {
        "mensaje": "Comentario agregado"
    }

@router.delete("/{id}")
def eliminar_comentario(id: int):

    if id >= len(comentarios):
        raise HTTPException(
            status_code=404,
            detail="Comentario no encontrado"
        )

    comentarios.pop(id)

    return {
        "mensaje": "Comentario eliminado"
    }