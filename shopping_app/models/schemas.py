from pydantic import BaseModel, ConfigDict


class ShoppingListCreate(BaseModel):
    name: str


class ShoppingListRead(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)
