from sqlalchemy.orm import Session

from repositories.task_repository import (
    create_task,
    get_tasks_by_user,
    update_task_status,
    delete_task
)


def add_task(
    db: Session,
    user_id: int,
    course_id: int,
    title: str,
    deadline,
    importance: int,
    estimated_hours: float
):
    if not title.strip():
        return None, "Task title is required."

    if importance < 1 or importance > 5:
        return None, "Importance must be between 1 and 5."

    if estimated_hours <= 0:
        return None, "Estimated hours must be greater than 0."

    task = create_task(
        db,
        user_id,
        course_id,
        title.strip(),
        deadline,
        importance,
        estimated_hours
    )

    return task, "Task added successfully."


def list_user_tasks(db: Session, user_id: int):
    return get_tasks_by_user(db, user_id)


def change_task_status(
    db: Session,
    task_id: int,
    user_id: int,
    status: str
):
    task = update_task_status(
        db,
        task_id,
        user_id,
        status
    )

    if task:
        return task, "Task status updated."

    return None, "Task not found."


def remove_task(
    db: Session,
    task_id: int,
    user_id: int
):
    deleted = delete_task(
        db,
        task_id,
        user_id
    )

    if deleted:
        return True, "Task deleted successfully."

    return False, "Task not found."