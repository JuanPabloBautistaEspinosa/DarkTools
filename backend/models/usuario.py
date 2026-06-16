from pydantic import BaseModel, EmailStr

class Usuario(BaseModel):
    nombre: str
    correo: str
    username: str
    password: str
    foto_perfil: str = ""
    rol: str = "lector"
    favoritos: list = []