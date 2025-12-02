from pydantic import BaseModel
from datetime import datetime


class UserBase(BaseModel):
    full_name: str
    email: str
    phone: str
    password: str


class UserBaseCreate(UserBase):
    pass


class UserBaseRead(UserBase):
    id: int

    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    email: str
    password: str


class OrganizationCreate(BaseModel):
    name: str
    user: UserBase