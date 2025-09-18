from pydantic import BaseModel

# Esquema para registro/login
class UserCreate(BaseModel):
    username: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str
