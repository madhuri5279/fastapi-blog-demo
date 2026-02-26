from fastapi import FastAPI
from core.config import settings

app = FastAPI(title=settings.PROJECT_TITLE, version=settings.PROJECT_VERSION, description=settings.PROJECT_DESCRIPTION)

@app.get("/")
def hello():
    return {"message": "Welcome to the Blog API!"}