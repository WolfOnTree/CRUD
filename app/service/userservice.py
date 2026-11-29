from fastapi import Depends, HTTPException, status

from app.core.security import create_jwt_token
from app.repos.user_repo import UserRepo
from app.models.user import User
from app.core.hash import hash_password
from app.core.hash import verify_password


class UserService:
    def __init__(self, repo: UserRepo = Depends(UserRepo)):
        self.repo = repo

    async def register_user(self, data: dict) -> User:
        exist = await self.repo.get_by_email(data['email'])
        if exist is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered")
        user = await self.repo.create(data['name'], data['email'], hash_password(data['password']))
        return user

    async def get_by_id(self, user_id) -> User | None:
        user = await self.repo.get_by_id(user_id)
        return user

    async def login(self, data: dict) -> str:
        user = await self.repo.get_by_email(data['email'])
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email")
        if not verify_password(data['password'], user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect password"
            )
        token = create_jwt_token(user.id)
        return token

    async def change_user_data(self, data: dict, user_id: int) -> User:
        user = await self.repo.get_by_id(user_id)
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        exist = await self.repo.get_by_email(data['email'])
        if exist is not None and exist.id != user_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered"
            )
        user = await self.repo.update(data['name'], data['email'], hash_password(data['password']), user_id)
        return user

    async def delete_user(self, user_id: int):
        deleted = await self.repo.delete(user_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )