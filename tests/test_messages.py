from common.protocol import PacketType


def test_send_message_success(message_handler):
    response = message_handler.handle_message(
        sender="alice",
        recipient="bob",
        message="Hello",
    )

    assert response["type"] == PacketType.SUCCESS


def test_send_message_unknown_user(message_handler):
    response = message_handler.handle_message(
        sender="alice",
        recipient="unknown",
        message="Hello",
    )

    assert response["type"] == PacketType.ERROR


def test_send_message_offline(message_handler, session_manager):
    session_manager.remove_session("bob")

    response = message_handler.handle_message(
        sender="alice",
        recipient="bob",
        message="Hello",
    )

    assert response["type"] == PacketType.ERROR


def test_empty_message(message_handler):
    response = message_handler.handle_message(
        sender="alice",
        recipient="bob",
        message="",
    )

    assert response["type"] == PacketType.ERROR


def test_empty_recipient(message_handler):
    response = message_handler.handle_message(
        sender="alice",
        recipient="",
        message="Hello",
    )

    assert response["type"] == PacketType.ERROR


def test_send_file_success(message_handler):
    response = message_handler.handle_file(
        sender="alice",
        recipient="bob",
        filename="hello.txt",
        data="SGVsbG8=",
    )

    assert response["type"] == PacketType.SUCCESS