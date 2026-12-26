from sqlalchemy.orm import Session

from repositories.task_repository import (
    create_task,
    get_tasks_by_user,
    update_task_status,
    delete_task
)

from repositories.dependency_repository import (
    get_dependencies_for_task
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
    # --------------------------------------------------------
    # DEPENDENCY COMPLETION RULE
    # --------------------------------------------------------
    # A task cannot be marked Completed if any of its
    # prerequisites are still incomplete.
    # --------------------------------------------------------

    if status == "Completed":

        # Get all tasks belonging to this user.
        user_tasks = get_tasks_by_user(
            db,
            user_id
        )

        # Find the requested task and verify ownership.
        task = next(
            (
                item
                for item in user_tasks
                if item.id == task_id
            ),
            None
        )

        if not task:
            return None, "Task not found."

        # Get prerequisites for this task.
        dependencies = get_dependencies_for_task(
            db,
            task_id
        )

        # Build a quick lookup of the user's tasks.
        task_by_id = {
            item.id: item
            for item in user_tasks
        }

        # Check every prerequisite.
        incomplete_prerequisites = []

        for dependency in dependencies:

            prerequisite = task_by_id.get(
                dependency.depends_on_task_id
            )

            if prerequisite is None:
                continue

            if prerequisite.status != "Completed":

                incomplete_prerequisites.append(
                    prerequisite.title
                )

        # Block completion if prerequisites are incomplete.
        if incomplete_prerequisites:

            prerequisite_names = ", ".join(
                incomplete_prerequisites
            )

            return (
                None,
                "Cannot mark this task as Completed. "
                "Complete prerequisite task(s) first: "
                f"{prerequisite_names}"
            )

    # --------------------------------------------------------
    # NORMAL STATUS UPDATE
    # --------------------------------------------------------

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