from sqlalchemy.orm import Session

from models.availability import Availability


def set_availability(
    db: Session,
    user_id: int,
    day_of_week: int,
    available_hours: float
):
    existing = (
        db.query(Availability)
        .filter(
            Availability.user_id == user_id,
            Availability.day_of_week == day_of_week
        )
        .first()
    )

    if existing:
        existing.available_hours = available_hours

        db.commit()
        db.refresh(existing)

        return existing

    availability = Availability(
        user_id=user_id,
        day_of_week=day_of_week,
        available_hours=available_hours
    )

    db.add(availability)
    db.commit()
    db.refresh(availability)

    return availability


def get_availability(
    db: Session,
    user_id: int
):
    return (
        db.query(Availability)
        .filter(
            Availability.user_id == user_id
        )
        .order_by(
            Availability.day_of_week
        )
        .all()
    )