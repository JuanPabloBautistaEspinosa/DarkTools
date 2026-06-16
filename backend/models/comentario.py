from pydantic import BaseModel

class Comentario(BaseModel):
    usuario_id: int
    manga_id: int
    contenido: str