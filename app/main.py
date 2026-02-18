from fastapi import FastAPI
from app.api.endpoints import hello, users
from app.core.config import settings

from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title=settings.PROJECT_NAME, lifespan=lifespan)

from app.db.session import engine
from app.db.base import Base

app.include_router(hello.router, prefix=settings.API_V1_STR, tags=["hello"])
app.include_router(users.router, prefix=f"{settings.API_V1_STR}/users", tags=["users"])

@app.get("/")
def root():
    return {"message": "hello world"}
