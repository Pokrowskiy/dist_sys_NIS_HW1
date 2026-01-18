from db import get_db
from fastapi import Depends, FastAPI, HTTPException
from models import schemas
from repositories.list_repo import ListRepository
from services.list_service import ListService
from sqlalchemy.orm import Session

app = FastAPI()


# Dependency
def get_service(db: Session = Depends(get_db)):
    repo = ListRepository(db)
    return ListService(repo)


@app.post("/lists/", response_model=schemas.ShoppingListRead)
def create_list(
    item: schemas.ShoppingListCreate, service: ListService = Depends(get_service)
):
    return service.create_list(item.name)


@app.get("/lists/{list_id}", response_model=schemas.ShoppingListRead)
def read_list(list_id: int, service: ListService = Depends(get_service)):
    result = service.get_list(list_id)
    if not result:
        raise HTTPException(status_code=404, detail="List not found")
    return result
