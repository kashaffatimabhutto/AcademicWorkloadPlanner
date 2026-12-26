from sqlalchemy.orm import Session

from models.task import Task


def create_task(
    db: Session,
    user_id: int,
    course_id: int,
    title: str,
    deadline,
    importance: int,
    estimated_hours: float
):
    task = Task(
        user_id=user_id,
        course_id=course_id,
        title=title,
        deadline=deadline,
        importance=importance,
        estimated_hours=estimated_hours,
        status="Pending"
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    return task


def get_tasks_by_user(
    db: Session,
    user_id: int
):
    return (
        db.query(Task)
        .filter(Task.user_id == user_id)
        .all()
    )


def update_task_status(
    db: Session,
    task_id: int,
    user_id: int,
    status: str
):
    task = (
        db.query(Task)
        .filter(
            Task.id == task_id,
            Task.user_id == user_id
        )
        .first()
    )

    if task:
        task.status = status
        db.commit()
        db.refresh(task)
        return task

    return None


def delete_task(
    db: Session,
    task_id: int,
    user_id: int
):
    task = (
        db.query(Task)
        .filter(
            Task.id == task_id,
            Task.user_id == user_id
        )
        .first()
    )

    if task:
        db.delete(task)
        db.commit()
        return True

    return False