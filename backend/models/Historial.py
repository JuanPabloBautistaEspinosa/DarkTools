from pydantic import BaseModel

class Historial(BaseModel):
    usuario_id: int
    manga_id: int
    capitulo_actual: str
    