from fastapi import FastAPI
from routers.todo_router import router as todo_router
# from database import engine
# from models import Todo
# from database import Base

app = FastAPI()
# Base.metadata.create_all(bind=engine)

app.include_router(todo_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Todo Backend API"
    }