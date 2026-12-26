from datetime import datetime


def find_deadline_conflicts(tasks):
    """
    Find days where multiple pending tasks
    have the same deadline.
    """

    deadline_groups = {}

    for task in tasks:

        if task.status == "Completed":
            continue

        deadline = task.deadline.date()

        if deadline not in deadline_groups:
            deadline_groups[deadline] = []

        deadline_groups[deadline].append(task)

    conflicts = []

    for deadline, deadline_tasks in deadline_groups.items():

        if len(deadline_tasks) > 1:

            total_hours = sum(
                task.estimated_hours
                for task in deadline_tasks
            )

            conflicts.append(
                {
                    "date": deadline,
                    "tasks": deadline_tasks,
                    "task_count": len(deadline_tasks),
                    "total_hours": total_hours
                }
            )

    return conflicts


def find_close_deadlines(tasks, days=2):
    """
    Find pending tasks whose deadlines
    are very close to each other.
    """

    pending_tasks = [
        task
        for task in tasks
        if task.status != "Completed"
    ]

    pending_tasks.sort(
        key=lambda task: task.deadline
    )

    close_deadlines = []

    for index in range(
        len(pending_tasks) - 1
    ):

        current_task = pending_tasks[index]

        next_task = pending_tasks[index + 1]

        difference = (
            next_task.deadline.date()
            - current_task.deadline.date()
        ).days

        if difference <= days:

            close_deadlines.append(
                {
                    "task1": current_task,
                    "task2": next_task,
                    "days_apart": difference
                }
            )

    return close_deadlines


def find_insufficient_preparation(
    tasks,
    availability
):
    """
    Detect tasks whose estimated effort
    is greater than the total available
    study time before the deadline.

    This is a simple preparation check.
    """

    available_by_day = {
        item.day_of_week: item.available_hours
        for item in availability
    }

    today = datetime.now().date()

    warnings = []

    for task in tasks:

        if task.status == "Completed":
            continue

        deadline = task.deadline.date()

        if deadline < today:
            continue

        total_available = 0

        current_day = today

        while current_day <= deadline:

            day_of_week = current_day.weekday()

            total_available += available_by_day.get(
                day_of_week,
                0
            )

            current_day = (
                current_day.fromordinal(
                    current_day.toordinal() + 1
                )
            )

        if task.estimated_hours > total_available:

            warnings.append(
                {
                    "task": task,
                    "required_hours": task.estimated_hours,
                    "available_hours": total_available
                }
            )

    return warnings