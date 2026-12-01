from typing import Optional

from ..repositories.user_repository import UserRepository
from ..models import UserCreate, UserResponse, UserUpdate, UserListResponse

class UserService:

    def __init__(self, user_repo: UserRepository):
        self.repo = user_repo

    def create_user(self, data: UserCreate) -> UserResponse:
        return self.repo.create(data)

    def get_user(self, user_id: int) -> Optional[UserResponse]:
        return self.repo.get_by_id(user_id)

    def get_all_users(self, offset: int = 0, limit: int = 10) -> UserListResponse:
        return self.repo.list_users(offset, limit)

    def update_user(self, user_id: int, data: UserUpdate) -> Optional[UserResponse]:
        return self.repo.update(data=data, user_id=user_id)

    def replace_user(self, user_id: int, user_data: UserCreate) -> Optional[UserResponse]:
        return self.repo.replace_user(user_id, user_data)

    def delete_user(self, user_id: int) -> bool:
        return self.repo.delete(user_id)