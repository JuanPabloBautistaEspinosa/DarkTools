from pydantic import BaseModel

class Manga(BaseModel):
    titulo: str
    descripcion: str
    genero: str
    autor: str
    portada: str