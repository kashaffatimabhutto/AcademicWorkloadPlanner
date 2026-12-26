from datetime import timedelta


def generate_schedule(
    tasks,
    availability
):
    """
    Generate a simple study schedule.

    Rules:
    - Completed tasks are ignored.
    - Higher priority tasks are scheduled first.
    - Tasks are placed before their deadlines.
    - Daily study capacity is never exceeded.
    - If a task cannot fit, it is reported as unschedulable.
    """

    # --------------------------------------------------------
    # AVAILABLE HOURS
    # --------------------------------------------------------

    available_hours = {
        item.day_of_week: item.available_hours
        for item in availability
    }

    # --------------------------------------------------------
    # TASKS
    # --------------------------------------------------------

    pending_tasks = [
        task
        for task in tasks
        if task.status != "Completed"
    ]

    # --------------------------------------------------------
    # SORT TASKS
    # Higher importance first
    # Earlier deadline first
    # --------------------------------------------------------

    pending_tasks.sort(
        key=lambda task: (
            -task.importance,
            task.deadline
        )
    )

    schedule = []

    unscheduled = []

    # --------------------------------------------------------
    # SCHEDULE EACH TASK
    # --------------------------------------------------------

    for task in pending_tasks:

        remaining_hours = task.estimated_hours

        current_day = task.deadline.date()

        scheduled_any = False

        # Look backwards from deadline
        while remaining_hours > 0:

            day_of_week = current_day.weekday()

            capacity = available_hours.get(
                day_of_week,
                0
            )

            # Hours already scheduled on this day
            used_hours = sum(
                item["hours"]
                for item in schedule
                if item["date"] == current_day
            )

            remaining_capacity = (
                capacity - used_hours
            )

            if remaining_capacity > 0:

                hours_to_schedule = min(
                    remaining_hours,
                    remaining_capacity
                )

                schedule.append(
                    {
                        "task_id": task.id,
                        "task_title": task.title,
                        "date": current_day,
                        "hours": hours_to_schedule
                    }
                )

                remaining_hours -= hours_to_schedule

                scheduled_any = True

            # Move one day backwards
            current_day -= timedelta(days=1)

            # Do not schedule indefinitely
            if (
                current_day
                < task.deadline.date() - timedelta(days=30)
            ):

                break

        # ----------------------------------------------------
        # UNSCHEDULABLE TASK
        # ----------------------------------------------------

        if remaining_hours > 0:

            unscheduled.append(
                {
                    "task_id": task.id,
                    "task_title": task.title,
                    "remaining_hours": remaining_hours
                }
            )

    return schedule, unscheduled


def get_schedule_summary(schedule):
    """
    Group scheduled hours by date.
    """

    summary = {}

    for item in schedule:

        day = item["date"]

        if day not in summary:

            summary[day] = 0

        summary[day] += item["hours"]

    return summary