from server.database import Database


def test_create_user(database: Database):
    database.create_user(
        "alice",
        "password_hash",
    )

    user = database.get_user("alice")

    assert user is not None
    assert user["username"] == "alice"


def test_username_exists(database: Database):
    database.create_user(
        "alice",
        "password_hash",
    )

    assert database.username_exists("alice")
    assert not database.username_exists("bob")


def test_search_users(database: Database):
    database.create_user("alice", "hash")
    database.create_user("alex", "hash")
    database.create_user("bob", "hash")

    users = database.search_users("al")

    assert len(users) == 2
    assert "alice" in users
    assert "alex" in users