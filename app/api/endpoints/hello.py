from fastapi import APIRouter
from app.core.config import settings

router = APIRouter()

@router.get("/hello")
def say_hello():
    return {"message": "Hello World", "project": settings.PROJECT_NAME}
