from datetime import datetime


def calculate_priority(task):
    """
    Calculate a smart priority score for a task.

    Factors:
    - Urgency: closer deadline = higher score
    - Importance: 1 to 5
    - Effort: larger effort slightly increases priority
    """

    today = datetime.now().date()

    days_left = (
        task.deadline.date() - today
    ).days

    # Urgency score
    if days_left <= 0:
        urgency = 10
    elif days_left <= 1:
        urgency = 9
    elif days_left <= 3:
        urgency = 8
    elif days_left <= 7:
        urgency = 6
    elif days_left <= 14:
        urgency = 4
    else:
        urgency = 2

    # Importance score
    importance = task.importance * 2

    # Effort score
    if task.estimated_hours >= 8:
        effort = 4
    elif task.estimated_hours >= 4:
        effort = 3
    elif task.estimated_hours >= 2:
        effort = 2
    else:
        effort = 1

    priority_score = (
        urgency + importance + effort
    )

    return priority_score


def get_priority_label(score):

    if score >= 18:
        return "🔴 High Priority"

    elif score >= 12:
        return "🟠 Medium Priority"

    else:
        return "🟢 Low Priority"