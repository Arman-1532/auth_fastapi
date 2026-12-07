from fastapi import APIRouter
from app.db.schema.user import UserCreate, UserLogin

authRouter = APIRouter()

@authRouter.post("/login")
def login(loginDetails: UserLogin):
    return {"data": loginDetails}


@authRouter.post("/signup")
def signup(user: UserCreate):
    return {"message": user}