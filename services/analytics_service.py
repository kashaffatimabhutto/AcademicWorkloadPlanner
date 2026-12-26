from datetime import datetime


def get_task_statistics(tasks):
    """
    Calculate basic task statistics.
    """

    total_tasks = len(tasks)

    completed_tasks = sum(
        1
        for task in tasks
        if task.status == "Completed"
    )

    pending_tasks = sum(
        1
        for task in tasks
        if task.status == "Pending"
    )

    in_progress_tasks = sum(
        1
        for task in tasks
        if task.status == "In Progress"
    )

    today = datetime.now().date()

    overdue_tasks = sum(
        1
        for task in tasks
        if task.status != "Completed"
        and task.deadline.date() < today
    )

    return {
        "total": total_tasks,
        "completed": completed_tasks,
        "pending": pending_tasks,
        "in_progress": in_progress_tasks,
        "overdue": overdue_tasks
    }


def calculate_completion_percentage(tasks):
    """
    Calculate percentage of completed tasks.
    """

    total_tasks = len(tasks)

    if total_tasks == 0:
        return 0

    completed_tasks = sum(
        1
        for task in tasks
        if task.status == "Completed"
    )

    return (
        completed_tasks / total_tasks
    ) * 100


def calculate_remaining_workload(tasks):
    """
    Calculate remaining estimated work
    for incomplete tasks.
    """

    remaining_hours = sum(
        task.estimated_hours
        for task in tasks
        if task.status != "Completed"
    )

    return remaining_hours


def get_overdue_tasks(tasks):
    """
    Return all overdue incomplete tasks.
    """

    today = datetime.now().date()

    return [
        task
        for task in tasks
        if task.status != "Completed"
        and task.deadline.date() < today
    ]