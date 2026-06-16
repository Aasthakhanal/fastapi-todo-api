from fastapi import APIRouter
from schema import TodosCreate, TodosUpdate

from services.todo_service import (
    get_all_todos,
    create_todo,
    update_todo,
    delete_todo
)

router = APIRouter(
    prefix="/todos",
    tags=["Todos"]
)
@router.get("/")
def get_todos():
    return get_all_todos()


@router.post("/")
def add_todo(todo: TodosCreate):
    return create_todo(todo)

@router.put("/{todo_id}")
def update(todo_id: int, todo: TodosUpdate):

    updated_todo = update_todo(todo_id, todo)

    if not updated_todo:
        return {"message": "Todo not found"}

    return updated_todo

@router.delete("/{todo_id}")
def delete(todo_id: int):

    deleted_todo = delete_todo(todo_id)

    if not deleted_todo:
        return {"message": "Todo not found"}

    return deleted_todo