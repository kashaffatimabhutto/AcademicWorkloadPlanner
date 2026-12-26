from sqlalchemy.orm import Session

from repositories.dependency_repository import (
    create_dependency,
    get_dependencies_for_task,
    delete_dependency
)

from repositories.task_repository import (
    get_tasks_by_user
)


def _creates_circular_dependency(
    db: Session,
    task_id: int,
    depends_on_task_id: int,
    visited=None
):
    """
    Check whether adding:
        task_id -> depends_on_task_id

    would create a circular dependency.
    """

    if visited is None:
        visited = set()

    # We reached the task that would depend on itself.
    if depends_on_task_id == task_id:
        return True

    # Avoid checking the same task repeatedly.
    if depends_on_task_id in visited:
        return False

    visited.add(depends_on_task_id)

    dependencies = get_dependencies_for_task(
        db,
        depends_on_task_id
    )

    for dependency in dependencies:

        if _creates_circular_dependency(
            db,
            task_id,
            dependency.depends_on_task_id,
            visited
        ):
            return True

    return False


def add_dependency(
    db: Session,
    user_id: int,
    task_id: int,
    depends_on_task_id: int
):
    # Same task cannot depend on itself.
    if task_id == depends_on_task_id:
        return None, "A task cannot depend on itself."

    tasks = get_tasks_by_user(
        db,
        user_id
    )

    task_ids = [
        task.id
        for task in tasks
    ]

    # Check both tasks belong to the logged-in user.
    if task_id not in task_ids:
        return None, "Task not found."

    if depends_on_task_id not in task_ids:
        return None, "Dependency task not found."

    # Check duplicate dependency.
    existing = get_dependencies_for_task(
        db,
        task_id
    )

    for dependency in existing:

        if dependency.depends_on_task_id == depends_on_task_id:
            return None, "This dependency already exists."

    # Check circular dependency.
    if _creates_circular_dependency(
        db,
        task_id,
        depends_on_task_id
    ):
        return None, "Circular dependency is not allowed."

    dependency = create_dependency(
        db,
        task_id,
        depends_on_task_id
    )

    return dependency, "Dependency added successfully."


def list_task_dependencies(
    db: Session,
    task_id: int
):
    return get_dependencies_for_task(
        db,
        task_id
    )


def remove_dependency(
    db: Session,
    task_id: int,
    depends_on_task_id: int
):
    deleted = delete_dependency(
        db,
        task_id,
        depends_on_task_id
    )

    if deleted:
        return True, "Dependency removed successfully."

    return False, "Dependency not found."