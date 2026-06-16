from fastapi import FastAPI
from routers.todo_router import router as todo_router

app = FastAPI()

app.include_router(todo_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Todo Backend API"
    }