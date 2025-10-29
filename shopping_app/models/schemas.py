from pydantic import BaseModel
from typing import List, Optional

class ShoppingListCreate(BaseModel):
    name: str

class ShoppingListRead(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True