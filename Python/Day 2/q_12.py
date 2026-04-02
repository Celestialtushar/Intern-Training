from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class Address(BaseModel):
    street: str
    city: str
    zip_code: str = Field(..., min_length=6, max_length=6)

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str = Field(..., min_length=8)
    age: int = Field(..., ge=18, le=120)
    address: Address

class UserResponse(BaseModel):
    username: str
    email: EmailStr
    age: int
    address: Address


data = {"username": "alice", "email": "alice@mail.com", 

  "password": "securepass", "age": 25, 

  "address": {"street": "MG Road", "city": "Bangalore", "zip_code": "560001"}} 

user = UserCreate(**data) 

print(UserResponse(**user.model_dump())) 

