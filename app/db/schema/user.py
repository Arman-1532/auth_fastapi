from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    password: str


class UserOutput(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr


class UserUpdate(BaseModel):
    id: int
    first_name: str | None
    last_name: str | None
    email: EmailStr | None
    password: str | None


class UserLogin(BaseModel):
    email: EmailStr
    password: str



class UserToken(BaseModel):
    access_token: str
    token_type: str