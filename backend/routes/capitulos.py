from fastapi import APIRouter, HTTPException
from models.capitulo import Capitulo

router = APIRouter()

capitulos = []

# Obtener todos
@router.get("/")
def obtener_capitulos():
    return capitulos

# Obtener uno
@router.get("/{id}")
def obtener_capitulo(id: int):

    if id >= len(capitulos):
        raise HTTPException(
            status_code=404,
            detail="Capítulo no encontrado"
        )

    return capitulos[id]

# Crear
@router.post("/")
def crear_capitulo(capitulo: Capitulo):

    capitulos.append(capitulo.dict())

    return {
        "mensaje": "Capítulo agregado correctamente"
    }

# Actualizar
@router.put("/{id}")
def actualizar_capitulo(id: int, capitulo: Capitulo):

    if id >= len(capitulos):
        raise HTTPException(
            status_code=404,
            detail="Capítulo no encontrado"
        )

    capitulos[id] = capitulo.dict()

    return {
        "mensaje": "Capítulo actualizado correctamente"
    }

# Eliminar
@router.delete("/{id}")
def eliminar_capitulo(id: int):

    if id >= len(capitulos):
        raise HTTPException(
            status_code=404,
            detail="Capítulo no encontrado"
        )

    capitulos.pop(id)

    return {
        "mensaje": "Capítulo eliminado correctamente"
    }