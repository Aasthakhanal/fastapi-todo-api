from schema import TodosResponse
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schema import TodosCreate, TodosUpdate
from services.todo_service import (
    get_all_todos,
    create_todo,
    get_todo_by_id,
    update_todo,
    delete_todo
)

router = APIRouter(
    prefix="/todos",
    tags=["Todos"]
)


@router.get("/",
    response_model=list[TodosResponse])
def get_todos(db: Session = Depends(get_db)):
    return get_all_todos(db)


@router.post("/",
    response_model=TodosResponse)
def add_todo(
    todo: TodosCreate,
    db: Session = Depends(get_db)
):
    return create_todo(db, todo)


@router.get("/{todo_id}",
    response_model=TodosResponse)
def get_todo(
    todo_id: int,
    db: Session = Depends(get_db)
):
    todo = get_todo_by_id(db, todo_id)

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    return todo


@router.put("/{todo_id}",
    response_model=TodosResponse)
def update(
    todo_id: int,
    todo: TodosUpdate,
    db: Session = Depends(get_db)
):
    updated_todo = update_todo(db, todo_id, todo)

    if not updated_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    return updated_todo


@router.delete("/{todo_id}",
    response_model=TodosResponse)
def delete(
    todo_id: int,
    db: Session = Depends(get_db)
):
    deleted_todo = delete_todo(db, todo_id)

    if not deleted_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    return {
        "message": "Todo deleted successfully"
    }
    