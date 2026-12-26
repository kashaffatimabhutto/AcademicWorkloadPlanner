from sqlalchemy.orm import Session

from repositories.course_repository import (
    create_course,
    get_courses_by_user,
    delete_course
)


def add_course(
    db: Session,
    user_id: int,
    name: str,
    code: str
):
    if not name.strip():
        return None, "Course name is required."

    if not code.strip():
        return None, "Course code is required."

    course = create_course(
        db,
        user_id,
        name.strip(),
        code.strip()
    )

    return course, "Course added successfully."


def list_user_courses(
    db: Session,
    user_id: int
):
    return get_courses_by_user(
        db,
        user_id
    )


def remove_course(
    db: Session,
    user_id: int,
    course_id: int
):
    deleted = delete_course(
        db,
        course_id,
        user_id
    )

    if deleted:
        return True, "Course deleted successfully."

    return False, "Course not found."