from fastapi import APIRouter, HTTPException
from models.manga import Manga
from database import mangas_db
router = APIRouter()

mangas = []

# Obtener todos los mangas
@router.get("/")
def obtener_mangas():
    return mangas

# Obtener manga por ID
@router.get("/{id}")
def obtener_manga(id: int):

    if id >= len(mangas):
        raise HTTPException(
            status_code=404,
            detail="Manga no encontrado"
        )

    return mangas[id]

# Crear manga
@router.post("/")
def crear_manga(manga: Manga):

    mangas.append(manga.dict())

    return {
        "mensaje": "Manga agregado correctamente"
    }

# Actualizar manga
@router.put("/{id}")
def actualizar_manga(id: int, manga: Manga):

    if id >= len(mangas):
        raise HTTPException(
            status_code=404,
            detail="Manga no encontrado"
        )

    mangas[id] = manga.dict()

    return {
        "mensaje": "Manga actualizado correctamente"
    }

# Eliminar manga
@router.delete("/{id}")
def eliminar_manga(id: int):

    if id >= len(mangas):
        raise HTTPException(
            status_code=404,
            detail="Manga no encontrado"
        )

    mangas.pop(id)

    return {
        "mensaje": "Manga eliminado correctamente"
    }