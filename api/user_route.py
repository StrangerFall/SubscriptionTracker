from fastapi import APIRouter, Depends

from db.models.models import Role
from db.schemas.UserSchema import UserSchema, UserUpdateSchema, RoleSchema
from db.services.user_service import UserService

user_router = APIRouter(
    prefix = "/api/v1/user",
    tags = ["User"]
)

@user_router.get("/{user_id}")
async def get_user_by_id(user_id: int, service: UserService = Depends(UserService)):
    return await service.get_user_by_id(user_id)

@user_router.post("/")
async def add_user(user: UserSchema, service: UserService = Depends(UserService)):
    return await service.add_user(user)

@user_router.put("/{user_id}")
async def update_user(user_id: int, user: UserUpdateSchema, service: UserService = Depends(UserService)):
    return await service.update_user(user_id, user)

@user_router.delete("/{user_id}")
async def delete_user(user_id: int, service: UserService = Depends(UserService)):
    return await service.delete_user(user_id)
