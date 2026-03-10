from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Dict, Any

class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserPublic(BaseModel):
    id: str = Field(alias="_id")
    email: EmailStr
    username: str
    role: str = "user"
    profile: Optional[Dict[str, Any]] = None