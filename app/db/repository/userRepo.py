from .base import BaseRepository
from app.db.models.user import User
from app.db.schema.user import UserCreate, UserLogin


class UserRepository(BaseRepository):
    def create_user(self, user: UserCreate):
        new_user = User(user.model_dump())

        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)
        return new_user

    def get_user_by_email(self, email: str):
        return self.db.query(User).filter(User.email == email).first()

    def user_exist_by_email(self, email: str):
        return self.db.query(User).filter(User.email == email).first() is not None

    def get_user_by_id(self, user_id: int):
        return self.db.query(User).filter(User.id == user_id).first()