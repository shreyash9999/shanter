from common.protocol import PacketType


def test_create_group(group_handler, database):
    response = group_handler.create_group(
        "developers",
        "alice",
    )

    assert response["type"] == PacketType.SUCCESS
    assert database.group_exists("developers")


def test_duplicate_group(group_handler):
    group_handler.create_group(
        "developers",
        "alice",
    )

    response = group_handler.create_group(
        "developers",
        "alice",
    )

    assert response["type"] == PacketType.ERROR


def test_join_group(group_handler):
    group_handler.create_group(
        "developers",
        "alice",
    )

    response = group_handler.join_group(
        "developers",
        "bob",
    )

    assert response["type"] == PacketType.SUCCESS


def test_duplicate_join(group_handler):
    group_handler.create_group(
        "developers",
        "alice",
    )

    group_handler.join_group(
        "developers",
        "bob",
    )

    response = group_handler.join_group(
        "developers",
        "bob",
    )

    assert response["type"] == PacketType.ERROR


def test_leave_group(group_handler):
    group_handler.create_group(
        "developers",
        "alice",
    )

    group_handler.join_group(
        "developers",
        "bob",
    )

    response = group_handler.leave_group(
        "developers",
        "bob",
    )

    assert response["type"] == PacketType.SUCCESS


def test_delete_group(group_handler, database):
    group_handler.create_group(
        "developers",
        "alice",
    )

    response = group_handler.delete_group(
        "developers",
    )

    assert response["type"] == PacketType.SUCCESS
    assert database.group_exists("developers") is None


def test_list_groups(group_handler):
    group_handler.create_group(
        "developers",
        "alice",
    )

    group_handler.create_group(
        "backend",
        "alice",
    )

    response = group_handler.list_groups()

    groups = response["payload"]["groups"]

    assert "developers" in groups
    assert "backend" in groups