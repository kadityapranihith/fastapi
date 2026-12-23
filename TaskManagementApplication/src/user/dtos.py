from pydantic import BaseModel
class UserSchema(BaseModel):
    name: str
    username: str
    password: str
    email: str
class UserResponseSchema(BaseModel):
    id: int
    username: str

class LoginSchema(BaseModel):
    username: str
    password: str