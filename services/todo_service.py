todos_db = []


def get_all_todos():
    return todos_db


def create_todo(todo):
    new_todo = {
        "id": len(todos_db) + 1,
        "title": todo.title,
        "description": todo.description,
        "is_completed": todo.is_completed
    }

    todos_db.append(new_todo)

    return new_todo


def update_todo(todo_id: int, todo_data):
    for todo in todos_db:
        if todo["id"] == todo_id:

            if todo_data.title is not None:
                todo["title"] = todo_data.title

            if todo_data.description is not None:
                todo["description"] = todo_data.description

            if todo_data.is_completed is not None:
                todo["is_completed"] = todo_data.is_completed

            return todo

    return None


def delete_todo(todo_id: int):
    for todo in todos_db:
        if todo["id"] == todo_id:
            todos_db.remove(todo)
            return todo

    return None