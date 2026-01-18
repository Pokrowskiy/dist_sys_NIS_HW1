from typing import Optional

from db import ShoppingList as DBShoppingList
from sqlalchemy.orm import Session


class ListRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, name: str) -> DBShoppingList:
        db_list = DBShoppingList(name=name)
        self.db.add(db_list)
        self.db.commit()
        self.db.refresh(db_list)
        return db_list

    def get(self, list_id: int) -> Optional[DBShoppingList]:
        return (
            self.db.query(DBShoppingList).filter(DBShoppingList.id == list_id).first()
        )
