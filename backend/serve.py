from fastapi import FastAPI
from routes.usurario import router as Usuario_router
from routes.mangas import router as manga_router
from routes.capitulos import router as capitulo_router

app = FastAPI(
    title="Manga API"
)

app.include_router(
    manga_router,
    prefix="/mangas",
    tags=["Mangas"]
)

app.include_router(
    Usuario_router,
    prefix="/usuarios",
    tags=["Usuarios"]
)

app.include_router(
    capitulo_router,
    prefix="/capitulos",
    tags=["Capítulos"]
)

@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido a Manga API"
    }

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "serve:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )