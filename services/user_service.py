from sqlalchemy.orm import Session

from repositories.user_repository import (
    get_user_by_username,
    create_user
)

from services.auth_service import (
    hash_password,
    verify_password
)


def register_user(db: Session, username: str, password: str):
    existing_user = get_user_by_username(db, username)

    if existing_user:
        return None, "Username already exists."

    if not username or not password:
        return None, "Username and password are required."

    if len(password) < 6:
        return None, "Password must be at least 6 characters."

    password_hash = hash_password(password)

    user = create_user(
        db,
        username,
        password_hash
    )

    return user, "Registration successful."


def login_user(db: Session, username: str, password: str):
    user = get_user_by_username(db, username)

    if not user:
        return None, "Invalid username or password."

    if not verify_password(password, user.password_hash):
        return None, "Invalid username or password."

    return user, "Login successful."