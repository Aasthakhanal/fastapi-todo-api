from models import Todo


def get_all_todos(db):
    return db.query(Todo).all()


def create_todo(db, todo):
    new_todo = Todo(
        title=todo.title,
        description=todo.description,
        is_completed=todo.is_completed
    )

    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)

    return new_todo


def get_todo_by_id(db, todo_id: int):
    return db.query(Todo).filter(Todo.id == todo_id).first()


def update_todo(db, todo_id: int, todo_data):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        return None

    if todo_data.title is not None:
        todo.title = todo_data.title

    if todo_data.description is not None:
        todo.description = todo_data.description

    if todo_data.is_completed is not None:
        todo.is_completed = todo_data.is_completed

    db.commit()
    db.refresh(todo)

    return todo


def delete_todo(db, todo_id: int):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        return None

    db.delete(todo)
    db.commit()

    return todo