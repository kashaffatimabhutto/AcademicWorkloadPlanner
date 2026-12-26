from sqlalchemy.orm import Session

from models.course import Course


def create_course(
    db: Session,
    user_id: int,
    name: str,
    code: str
):
    course = Course(
        user_id=user_id,
        name=name,
        code=code
    )

    db.add(course)
    db.commit()
    db.refresh(course)

    return course


def get_courses_by_user(
    db: Session,
    user_id: int
):
    return (
        db.query(Course)
        .filter(Course.user_id == user_id)
        .all()
    )


def get_course_by_id(
    db: Session,
    course_id: int,
    user_id: int
):
    return (
        db.query(Course)
        .filter(
            Course.id == course_id,
            Course.user_id == user_id
        )
        .first()
    )


def delete_course(
    db: Session,
    course_id: int,
    user_id: int
):
    course = get_course_by_id(
        db,
        course_id,
        user_id
    )

    if course:
        db.delete(course)
        db.commit()
        return True

    return False