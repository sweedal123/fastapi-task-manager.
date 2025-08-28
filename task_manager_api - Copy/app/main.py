from fastapi import FastAPI
from .routes import router

app = FastAPI(title="Task Manager API", version="1.0.0")

@app.get("/")
def index():
    return {"message": "Welcome to Task Manager API!"}

app.include_router(router)
