from common.protocol import PacketType


def test_signup_success(auth_handler, database):
    response = auth_handler.handle_signup(
        "alice",
        "password123",
    )

    assert response["type"] == PacketType.SUCCESS
    assert database.username_exists("alice")


def test_duplicate_signup(auth_handler):
    auth_handler.handle_signup(
        "alice",
        "password123",
    )

    response = auth_handler.handle_signup(
        "alice",
        "anotherpassword",
    )

    assert response["type"] == PacketType.ERROR


def test_login_success(auth_handler):
    auth_handler.handle_signup(
        "alice",
        "password123",
    )

    response = auth_handler.handle_login(
        "alice",
        "password123",
    )

    assert response["type"] == PacketType.SUCCESS


def test_login_wrong_password(auth_handler):
    auth_handler.handle_signup(
        "alice",
        "password123",
    )

    response = auth_handler.handle_login(
        "alice",
        "wrongpassword",
    )

    assert response["type"] == PacketType.ERROR


def test_login_unknown_user(auth_handler):
    response = auth_handler.handle_login(
        "unknown",
        "password123",
    )

    assert response["type"] == PacketType.ERROR