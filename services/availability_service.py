from sqlalchemy.orm import Session

from repositories.availability_repository import (
    set_availability,
    get_availability
)


def update_availability(
    db: Session,
    user_id: int,
    day_of_week: int,
    available_hours: float
):
    if day_of_week < 0 or day_of_week > 6:
        return None, "Invalid day."

    if available_hours < 0:
        return None, "Available hours cannot be negative."

    if available_hours > 24:
        return None, "Available hours cannot exceed 24."

    availability = set_availability(
        db,
        user_id,
        day_of_week,
        available_hours
    )

    return availability, "Availability saved successfully."


def list_availability(
    db: Session,
    user_id: int
):
    return get_availability(
        db,
        user_id
    )