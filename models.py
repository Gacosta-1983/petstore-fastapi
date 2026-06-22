from pydantic import BaseModel
from typing import Optional

class Pet(BaseModel):
    id: int
    name: str
    status: Optional[str] = "available"


class Order(BaseModel):
    id: int
    petId: int
    quantity: int
    status: Optional[str] = "placed"
    complete: Optional[bool] = False


class User(BaseModel):
    id: int
    username: str
    firstName: Optional[str] = None
    lastName: Optional[str] = None
    email: Optional[str] = None
    password: str
    phone: Optional[str] = None
    userStatus: Optional[int] = 1