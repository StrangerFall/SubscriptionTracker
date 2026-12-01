from sqlalchemy import select, update, delete
from sqlalchemy.orm import joinedload

from core.security import hash_your_password
from db.database import SessionDep
from db.models.models import User, Role
from db.schemas.UserSchema import UserSchema, UserUpdateSchema, RoleSchema


class UserService:
    def __init__(self, session: SessionDep):
        self.session = session

    async def get_user_by_id(self, user_id: int):
        query = (
            select(User, Role)
            .options(joinedload(User.roles))
            .where(User.id == user_id)
        )

        res = await self.session.execute(query)
        return res.unique().scalars().one_or_none()

    async def add_user(self, user: UserSchema):
        stmt = (
            select(Role).where(Role.role == user.role)
        )
        role = (await self.session.execute(stmt)).scalar_one_or_none()

        new_user = User(
            user_name = user.user_name,
            password_hash = hash_your_password(user.password_hash),
            roles = [role] if role else []
        )

        self.session.add(new_user)
        await self.session.commit()
        return new_user

    async def update_user(self, user_id: int, user: UserUpdateSchema):
        query = (
            update(User).where(User.id == user_id).values(
                user_name = user.user_name
            )
        )
        await self.session.execute(query)
        return await self.session.commit()

    async def delete_user(self, user_id: int):
        query = (
            delete(User).where(User.id == user_id)
        )
        await self.session.execute(query)
        return await self.session.commit()
