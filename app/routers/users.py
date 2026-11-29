from fastapi import APIRouter, status, Depends

from app.schemas.user_schema import UserResponce, UserCreate, UserUpdate, UserLogin
from app.service.userservice import UserService
from app.core.auth import get_current_user
from app.models.user import User
from app.core.auth import get_admin_user

router = APIRouter(prefix="/users", tags=["users"])


@router.post(
    "/",
    response_model=UserResponce,
    status_code=status.HTTP_201_CREATED,
)
async def register(
        data: UserCreate,
        service: UserService = Depends(UserService),
):
    return await service.register_user(data.model_dump())

@router.post(
    "/login",
    response_model=str,
    status_code=status.HTTP_200_OK,
)
async def login(
        data: UserLogin,
        service: UserService = Depends(UserService),
):
    return await service.login(data.model_dump())

@router.put(
    "/me",
    response_model=UserResponce,
    status_code=status.HTTP_200_OK,
)
async def update(
    data: UserUpdate,
    current_user: User = Depends(get_current_user),
    service: UserService = Depends(UserService),
):
    return await service.change_user_data(data.model_dump(), current_user.id)

@router.delete(
    "/me",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete(
        current_user: User = Depends(get_current_user),
        service: UserService = Depends(UserService),
):
    return await service.delete_user(current_user.id)

@router.put(
    "/",
    response_model=UserResponce,
    status_code=status.HTTP_200_OK,
)
async def update(
    user_id: int,
    data: UserUpdate,
    current_user: User = Depends(get_admin_user),
    service: UserService = Depends(UserService),
):
    return await service.change_user_data(data.model_dump(), user_id)

@router.delete(
    "/",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete(
        user_id: int,
        current_user: User = Depends(get_admin_user),
        service: UserService = Depends(UserService),
):
    return await service.delete_user(user_id)