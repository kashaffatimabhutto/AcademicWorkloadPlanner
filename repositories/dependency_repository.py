from sqlalchemy.orm import Session

from models.dependency import TaskDependency


def create_dependency(
    db: Session,
    task_id: int,
    depends_on_task_id: int
):
    dependency = TaskDependency(
        task_id=task_id,
        depends_on_task_id=depends_on_task_id
    )

    db.add(dependency)
    db.commit()
    db.refresh(dependency)

    return dependency


def get_dependencies_for_task(
    db: Session,
    task_id: int
):
    return (
        db.query(TaskDependency)
        .filter(
            TaskDependency.task_id == task_id
        )
        .all()
    )


def delete_dependency(
    db: Session,
    task_id: int,
    depends_on_task_id: int
):
    dependency = (
        db.query(TaskDependency)
        .filter(
            TaskDependency.task_id == task_id,
            TaskDependency.depends_on_task_id == depends_on_task_id
        )
        .first()
    )

    if dependency:

        db.delete(dependency)
        db.commit()

        return True

    return False