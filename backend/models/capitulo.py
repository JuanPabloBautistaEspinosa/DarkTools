from pydantic import BaseModel

class Capitulo(BaseModel):
    titulo: str
    contenido: str
    numero: int
    titulo :str
    paguinas: list = [str]