from datetime import datetime
from typing import Dict, Optional
from ..models import UserResponse, UserCreate, UserUpdate, UserListResponse

class UserRepository:

    def __init__(self):
        self.users: Dict[str, UserResponse] = {}
        self.counter: int = 1

    def get_by_id(self, user_id) -> Optional[UserResponse]:
        return self.users.get(str(user_id))

    def create(self, user_create: UserCreate):

        user = UserResponse(
            id = self.counter,
            name=user_create.name,
            email=user_create.email,
            age=user_create.age,
            role=user_create.role,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        self.users[str(self.counter)] = user
        self.counter += 1
        return user

    def update(self, user_id: int, data: UserUpdate) -> Optional[UserResponse]:

        if str(user_id) not in self.users:
            return None

        changed_val = data.model_dump(exclude_unset=True)
        changed_val["updated_at"] = datetime.now()

        updated_val : UserResponse = self.users[str(user_id)].model_copy(update=changed_val)
        self.users[str(user_id)] = updated_val
        return updated_val

    def list_users(self, offset: int = 0, limit: int = 10) -> UserListResponse:

        user_list = [user for user in self.users.values()]
        return UserListResponse(users=user_list[offset: offset + limit + 1],
                                total=len(user_list),
                                offset=offset,
                                limit=limit)

    def replace_user(self, user_id: int, user_data: UserCreate) -> Optional[UserResponse]:
        self.get_by_id(user_id)

        update_user = UserResponse(
            id=user_id,
            name=user_data.name,
            email=user_data.email,
            age=user_data.age,
            role=user_data.role,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )

        self.users[str(user_id)] = update_user
        return update_user

    def delete(self, user_id: int) -> bool:
        if str(user_id) not in self.users:
            return False

        del self.users[str(user_id)]
        return True

