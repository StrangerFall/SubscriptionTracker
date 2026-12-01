from pydantic import BaseModel


class UserSchema(BaseModel):
    user_name: str
    password_hash: str
    role: str

class UserUpdateSchema(BaseModel):
    user_name: str

class RoleSchema(BaseModel):
    role: str

