from datetime import datetime, timedelta


def _build_dependency_map(tasks, dependencies):
    """
    Build:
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
    Generate dependency-aware study schedule.

    Rules:
    - Completed tasks are ignored.
    - Prerequisites must be completed or fully scheduled
      before dependent tasks.
    - Completed prerequisites do not consume schedule time.
    - Daily study capacity is never exceeded.
    - Earlier deadlines get priority.
    - Importance and effort are considered.
    - Tasks that cannot be completed before deadline
      are reported as unscheduled.
    """

    # --------------------------------------------------------
    # AVAILABLE HOURS
    # --------------------------------------------------------

    available_hours = {
        item.day_of_week: float(item.available_hours)
        for item in availability
    }

    # --------------------------------------------------------
    # PENDING TASKS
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
                "remaining_hours": 0,
                "reason": "Circular dependency detected."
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
            -float(task.estimated_hours)
        )
    )

    # --------------------------------------------------------
    # SCHEDULE
    # --------------------------------------------------------

    schedule = []
    unscheduled = []

    today = datetime.now().date()

    # Last day on which a prerequisite was scheduled.
    task_last_scheduled_day = {}

    # Tasks that could not be fully scheduled.
    blocked_tasks = set()

    for task in ordered_tasks:

        task_id = task.id

        remaining_hours = round(
            float(task.estimated_hours),
            2
        )

        deadline = task.deadline.date()

        # ----------------------------------------------------
        # CHECK PREREQUISITES
        # ----------------------------------------------------

        prerequisites = dependency_map.get(
            task_id,
            []
        )

        blocking_prerequisites = []

        prerequisite_end_day = today - timedelta(days=1)

        for prerequisite_id in prerequisites:

            # Find prerequisite task.
            prerequisite_task = next(
                (
                    item
                    for item in tasks
                    if item.id == prerequisite_id
                ),
                None
            )

            if prerequisite_task is None:
                continue

            # Completed prerequisite is already satisfied.
            if prerequisite_task.status == "Completed":
                continue

            # If prerequisite itself could not be fully
            # scheduled, this task must also be blocked.
            if prerequisite_id in blocked_tasks:

                blocking_prerequisites.append(
                    prerequisite_task.title
                )

                continue

            # If prerequisite was fully scheduled,
            # dependent task can start afterward.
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

            else:

                # Safety check:
                # prerequisite is pending but has not
                # been successfully scheduled.
                blocking_prerequisites.append(
                    prerequisite_task.title
                )

        # ----------------------------------------------------
        # BLOCK DEPENDENT TASK
        # ----------------------------------------------------

        if blocking_prerequisites:

            names = ", ".join(
                blocking_prerequisites
            )

            blocked_tasks.add(task_id)

            unscheduled.append(
                {
                    "task_id": task_id,
                    "task_title": task.title,
                    "remaining_hours": remaining_hours,
                    "reason": (
                        "Blocked by incomplete prerequisite task(s): "
                        f"{names}"
                    )
                }
            )

            continue

        # ----------------------------------------------------
        # EARLIEST ALLOWED DAY
        # ----------------------------------------------------

        earliest_allowed_day = max(
            today,
            prerequisite_end_day + timedelta(days=1)
        )

        # ----------------------------------------------------
        # DEADLINE CHECK
        # ----------------------------------------------------

        if earliest_allowed_day > deadline:

            blocked_tasks.add(task_id)

            unscheduled.append(
                {
                    "task_id": task_id,
                    "task_title": task.title,
                    "remaining_hours": remaining_hours,
                    "reason": "No available study time before deadline."
                }
            )

            continue

        # ----------------------------------------------------
        # SCHEDULE TASK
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

            remaining_capacity = (
                capacity - used_hours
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

                if hours_to_schedule > 0:

                    schedule.append(
                        {
                            "task_id": task_id,
                            "task_title": task.title,
                            "date": current_day,
                            "hours": hours_to_schedule
                        }
                    )

                    remaining_hours = round(
                        remaining_hours - hours_to_schedule,
                        2
                    )

                    scheduled_any = True
                    last_scheduled_day = current_day

            current_day += timedelta(days=1)

        # ----------------------------------------------------
        # TASK NOT FULLY SCHEDULED
        # ----------------------------------------------------

        if remaining_hours > 0.01:

            blocked_tasks.add(task_id)

            unscheduled.append(
                {
                    "task_id": task_id,
                    "task_title": task.title,
                    "remaining_hours": round(
                        remaining_hours,
                        2
                    ),
                    "reason": (
                        "Not enough available study time "
                        "before the deadline."
                    )
                }
            )

        elif scheduled_any:

            task_last_scheduled_day[
                task_id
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

        summary[day] += float(
            item["hours"]
        )

    return {
        day: round(hours, 2)
        for day, hours in summary.items()
    }