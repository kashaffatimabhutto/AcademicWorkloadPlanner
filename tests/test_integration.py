from services.auth_service import (
    hash_password,
    verify_password,
    create_access_token,
    verify_access_token
)


def test_register_login_and_jwt_flow():

    username = "integration_user"
    password = "test123"

    # Register: password should be hashed
    password_hash = hash_password(password)

    assert password_hash != password

    # Login: correct password should work
    assert verify_password(
        password,
        password_hash
    )

    # JWT token should be created
    user_id = 100

    token = create_access_token(user_id)

    assert token is not None

    # Protected workflow: token should identify the user
    authenticated_user_id = verify_access_token(token)

    assert authenticated_user_id == user_id


def test_invalid_login_password():

    password = "test123"

    password_hash = hash_password(password)

    # Wrong password must be rejected
    assert not verify_password(
        "wrongpassword",
        password_hash
    )


def test_invalid_token_protection():

    invalid_token = "fake.invalid.token"

    authenticated_user_id = verify_access_token(
        invalid_token
    )

    assert authenticated_user_id is None