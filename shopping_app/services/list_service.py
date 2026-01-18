from typing import Optional

from db import ShoppingList
from models.domain import ShoppingList as DomainShoppingList
from repositories.list_repo import ListRepository


class ListService:
    def __init__(self, repo: ListRepository):
        self.repo = repo

    def create_list(self, name: str) -> DomainShoppingList:
        db_obj = self.repo.create(name)
        return self._to_domain(db_obj)

    def get_list(self, list_id: int) -> Optional[DomainShoppingList]:
        db_obj = self.repo.get(list_id)
        if db_obj:
            return self._to_domain(db_obj)
        return None

    def _to_domain(self, db_obj) -> DomainShoppingList:
        return ShoppingList(id=db_obj.id, name=db_obj.name)
