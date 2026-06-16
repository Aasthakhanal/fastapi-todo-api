from pydantic import BaseModel

class TodosCreate(BaseModel):
    title: str
    description: str
    is_completed: bool

class TodosUpdate(BaseModel):
    title: str
    description: str
    is_completed: bool
