from fastapi.security import HTTPAuthorizationCredentials
from fastapi import Depends, HTTPException, status

from app.core.security import validate_jwt_token, bearer_scheme
from app.service.userservice import UserService


async def get_current_user(
        credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
        service: UserService = Depends(UserService)
):
    token = credentials.credentials

    user_id = validate_jwt_token(token)

    user = await service.get_by_id(user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
        )

    return user

async def get_admin_user(
        user = Depends(get_current_user),
):
    if user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to perform this action"
        )
    return user