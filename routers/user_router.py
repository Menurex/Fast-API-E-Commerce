from typing import Optional

from fastapi import APIRouter
from starlette import status

from ..models import UserCreate, UserResponse, UserUpdate, UserListResponse
from ..services.user_service import UserService
from ..repositories.user_repository import UserRepository

router = APIRouter(prefix="/users", tags=["User"])

user_service = UserService(user_repo=UserRepository())

@router.post("/",response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate) -> UserResponse:
    return user_service.create_user(data=user)

@router.get("/{user_id}",response_model=UserResponse)
def get_user(user_id: int) -> Optional[UserResponse]:
    return user_service.get_user(user_id)

@router.get("/",response_model=UserListResponse)
def get_all_users(offset: int, limit: int) -> UserListResponse:
    return user_service.get_all_users(offset, limit)

@router.patch("/{user_id}",response_model=UserResponse)
def update_user(user_id: int, data: UserUpdate) -> Optional[UserResponse]:
    return user_service.update_user(user_id, data)

@router.put("/{user_id}",response_model=UserResponse)
def replace_user(user_id: int, user_data: UserCreate) -> Optional[UserResponse]:
    return user_service.replace_user(user_id, user_data)

@router.delete("/{user_id}",response_model=bool)
def delete_user(user_id: int) -> bool:
    return user_service.delete_user(user_id=user_id)