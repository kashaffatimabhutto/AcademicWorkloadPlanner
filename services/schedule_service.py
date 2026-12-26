from datetime import datetime, timedelta


def _build_dependency_map(tasks, dependencies):
    """
    Build a dependency map.

    Format:
        task_id -> [prerequisite_task_id, ...]
    """

    task_ids = {task.id for task in tasks}

    dependency_map = {
        task_id: []
        for task_id in task_ids
    }

    if not dependencies:
        return dependency_map

    for dependency in dependencies:

        task_id = dependency.task_id
        prerequisite_id = dependency.depends_on_task_id

        if (
            task_id in task_ids
            and prerequisite_id in task_ids
        ):
            dependency_map[task_id].append(
                prerequisite_id
            )

    return dependency_map


def _topological_sort(tasks, dependency_map):
    """
    Return tasks in dependency order.

    A prerequisite always appears before the task
    that depends on it.

    Returns:
        ordered_tasks, has_cycle
    """

    task_by_id = {
        task.id: task
        for task in tasks
    }

    visited = set()
    visiting = set()
    ordered = []

    def visit(task_id):

        if task_id in visiting:
            return False

        if task_id in visited:
            return True

        visiting.add(task_id)

        for prerequisite_id in dependency_map.get(
            task_id,
            []
        ):

            if prerequisite_id not in task_by_id:
                continue

            if not visit(prerequisite_id):
                return False

        visiting.remove(task_id)
        visited.add(task_id)

        ordered.append(
            task_by_id[task_id]
        )

        return True

    for task in tasks:

        if task.id not in visited:

            if not visit(task.id):

                return [], True

    return ordered, False


def generate_schedule(
    tasks,
    availability,
    dependencies=None
):
    """
    Generate a dependency-aware study schedule.

    Rules:
    - Completed tasks are ignored.
    - Tasks with prerequisites are scheduled after
      their prerequisites.
    - Earlier deadlines receive higher scheduling priority.
    - Higher importance receives higher priority.
    - Estimated effort is considered.
    - Daily study capacity is never exceeded.
    - Work is scheduled from today toward the deadline.
    - Tasks that cannot fit are reported.
    - Zero-hour schedule entries are never created.
    """

    # --------------------------------------------------------
    # AVAILABLE HOURS
    # --------------------------------------------------------

    available_hours = {
        item.day_of_week: float(item.available_hours)
        for item in availability
    }

    # --------------------------------------------------------
    # TASKS
    # --------------------------------------------------------

    pending_tasks = [
        task
        for task in tasks
        if task.status != "Completed"
        and float(task.estimated_hours) > 0
    ]

    if not pending_tasks:
        return [], []

    # --------------------------------------------------------
    # DEPENDENCIES
    # --------------------------------------------------------

    dependency_map = _build_dependency_map(
        pending_tasks,
        dependencies
    )

    # --------------------------------------------------------
    # DEPENDENCY ORDER
    # --------------------------------------------------------

    ordered_tasks, has_cycle = _topological_sort(
        pending_tasks,
        dependency_map
    )

    if has_cycle:

        return [], [
            {
                "task_id": None,
                "task_title": "Circular dependency detected",
                "remaining_hours": 0
            }
        ]

    # --------------------------------------------------------
    # PRIORITY ORDER
    # --------------------------------------------------------

    task_position = {
        task.id: index
        for index, task in enumerate(ordered_tasks)
    }

    ordered_tasks.sort(
        key=lambda task: (
            task_position.get(task.id, 0),
            task.deadline,
            -task.importance,
            -task.estimated_hours
        )
    )

    # --------------------------------------------------------
    # SCHEDULE
    # --------------------------------------------------------

    schedule = []
    unscheduled = []

    today = datetime.now().date()

    # Track the latest day on which each prerequisite
    # was scheduled.
    task_last_scheduled_day = {}

    for task in ordered_tasks:

        remaining_hours = round(
            float(task.estimated_hours),
            2
        )

        # Ignore extremely small floating-point values.
        if remaining_hours <= 0.01:
            continue

        deadline = task.deadline.date()

        # ----------------------------------------------------
        # DEPENDENCY CHECK
        # ----------------------------------------------------

        prerequisites = dependency_map.get(
            task.id,
            []
        )

        prerequisite_end_day = today - timedelta(days=1)

        for prerequisite_id in prerequisites:

            if prerequisite_id in task_last_scheduled_day:

                prerequisite_day = (
                    task_last_scheduled_day[
                        prerequisite_id
                    ]
                )

                if prerequisite_day > prerequisite_end_day:

                    prerequisite_end_day = (
                        prerequisite_day
                    )

        earliest_allowed_day = max(
            today,
            prerequisite_end_day + timedelta(days=1)
        )

        # ----------------------------------------------------
        # CHECK DEADLINE
        # ----------------------------------------------------

        if earliest_allowed_day > deadline:

            unscheduled.append(
                {
                    "task_id": task.id,
                    "task_title": task.title,
                    "remaining_hours": round(
                        remaining_hours,
                        2
                    )
                }
            )

            continue

        # ----------------------------------------------------
        # SCHEDULE FROM EARLIEST AVAILABLE DAY
        # ----------------------------------------------------

        current_day = earliest_allowed_day

        scheduled_any = False
        last_scheduled_day = None

        while (
            remaining_hours > 0.01
            and current_day <= deadline
        ):

            day_of_week = current_day.weekday()

            capacity = float(
                available_hours.get(
                    day_of_week,
                    0
                )
            )

            used_hours = sum(
                float(item["hours"])
                for item in schedule
                if item["date"] == current_day
            )

            remaining_capacity = round(
                capacity - used_hours,
                2
            )

            if remaining_capacity > 0.01:

                hours_to_schedule = min(
                    remaining_hours,
                    remaining_capacity
                )

                hours_to_schedule = round(
                    hours_to_schedule,
                    2
                )

                # Never create a 0.0-hour schedule entry.
                if hours_to_schedule <= 0:
                    current_day += timedelta(days=1)
                    continue

                schedule.append(
                    {
                        "task_id": task.id,
                        "task_title": task.title,
                        "date": current_day,
                        "hours": hours_to_schedule
                    }
                )

                remaining_hours = round(
                    remaining_hours - hours_to_schedule,
                    2
                )

                # Remove tiny floating-point leftovers.
                if remaining_hours <= 0.01:
                    remaining_hours = 0

                scheduled_any = True
                last_scheduled_day = current_day

            current_day += timedelta(days=1)

        # ----------------------------------------------------
        # UNSCHEDULABLE TASK
        # ----------------------------------------------------

        if remaining_hours > 0.01:

            unscheduled.append(
                {
                    "task_id": task.id,
                    "task_title": task.title,
                    "remaining_hours": round(
                        remaining_hours,
                        2
                    )
                }
            )

        elif scheduled_any:

            task_last_scheduled_day[
                task.id
            ] = last_scheduled_day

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

        summary[day] += float(item["hours"])

    # Keep displayed totals clean.
    for day in summary:
        summary[day] = round(
            summary[day],
            2
        )

    return summary