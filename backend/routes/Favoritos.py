from fastapi import APIRouter
from models.favorito import Favorito

router = APIRouter()

favoritos = []

@router.get("/")
def obtener_favoritos():
    return favoritos

@router.post("/")
def agregar_favorito(favorito: Favorito):

    favoritos.append(favorito.dict())

    return {
        "mensaje": "Manga agregado a favoritos"
    }

@router.delete("/{id}")
def eliminar_favorito(id: int):

    favoritos.pop(id)

    return {
        "mensaje": "Favorito eliminado"
    }