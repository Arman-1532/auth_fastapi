from fastapi import FastAPI
from app.util.init_db import create_tables
from contextlib import asynccontextmanager
from app.routers.auth import authRouter

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Created database tables...")
    create_tables()
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(router=authRouter, prefix="/auth", tags=["auth"])

@app.get("/health")
def health_check():
    return {"status": "healthy"}