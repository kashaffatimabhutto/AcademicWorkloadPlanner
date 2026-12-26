from services.auth_service import (
    hash_password,
    verify_password,
    create_access_token,
    verify_access_token
)


def test_password_hashing():

    password = "test123"

    hashed_password = hash_password(password)

    assert hashed_password != password

    assert verify_password(
        password,
        hashed_password
    )


def test_wrong_password():

    password = "test123"

    hashed_password = hash_password(password)

    assert not verify_password(
        "wrong123",
        hashed_password
    )


def test_jwt_token():

    user_id = 1

    token = create_access_token(user_id)

    decoded_user_id = verify_access_token(token)

    assert decoded_user_id == user_id


def test_invalid_jwt_token():

    invalid_token = "invalid.jwt.token"

    result = verify_access_token(
        invalid_token
    )

    assert result is None