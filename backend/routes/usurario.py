from fastapi import APIRouter, HTTPException
from models.usuario import Usuario

router = APIRouter()

usuarios = []

# Obtener todos los usuarios
@router.get("/")
def obtener_usuarios():
    return usuarios

# Obtener usuario por ID
@router.get("/{id}")
def obtener_usuario(id: int):

    if id >= len(usuarios):
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    return usuarios[id]

# Crear usuario
@router.post("/")
def crear_usuario(usuario: Usuario):

    usuarios.append(usuario.dict())

    return {
        "mensaje": "Usuario registrado correctamente"
    }

# Actualizar usuario
@router.put("/{id}")
def actualizar_usuario(id: int, usuario: Usuario):

    if id >= len(usuarios):
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    usuarios[id] = usuario.dict()

    return {
        "mensaje": "Usuario actualizado correctamente"
    }

# Eliminar usuario
@router.delete("/{id}")
def eliminar_usuario(id: int):

    if id >= len(usuarios):
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    usuarios.pop(id)

    return {
        "mensaje": "Usuario eliminado correctamente"
    }