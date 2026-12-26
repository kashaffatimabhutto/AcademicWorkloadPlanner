from datetime import datetime, timedelta


def calculate_daily_workload(tasks):
    """
    Calculate total estimated work for each deadline day.
    """

    workload = {}

    for task in tasks:

        if task.status == "Completed":
            continue

        day = task.deadline.date()

        if day not in workload:
            workload[day] = 0

        workload[day] += task.estimated_hours

    return workload


def get_daily_available_hours(availability, day_of_week):
    """
    Get available study hours for a specific day.
    """

    for item in availability:

        if item.day_of_week == day_of_week:
            return item.available_hours

    return 0


def analyze_workload(tasks, availability):
    """
    Compare daily task workload with available study hours.
    """

    daily_workload = calculate_daily_workload(tasks)

    results = []

    for day, total_hours in sorted(
        daily_workload.items()
    ):

        day_of_week = day.weekday()

        available_hours = get_daily_available_hours(
            availability,
            day_of_week
        )

        if total_hours > available_hours:

            status = "Overloaded"

        else:

            status = "Within Capacity"

        results.append(
            {
                "date": day,
                "workload_hours": total_hours,
                "available_hours": available_hours,
                "status": status
            }
        )

    return results


def get_overload_warnings(tasks, availability):
    """
    Return only days where workload exceeds capacity.
    """

    analysis = analyze_workload(
        tasks,
        availability
    )

    warnings = []

    for item in analysis:

        if item["status"] == "Overloaded":

            warnings.append(item)

    return warnings