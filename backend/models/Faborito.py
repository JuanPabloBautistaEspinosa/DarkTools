from pydantic import BaseModel

class Favorito(BaseModel):
    usuario_id: int
    manga_id: int