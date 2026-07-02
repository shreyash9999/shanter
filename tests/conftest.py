import sqlite3
import tempfile
from pathlib import Path

import pytest

from server.auth import AuthHandler
from server.database import Database
from server.group_handler import GroupHandler
from server.message_handler import MessageHandler
from server.session_manager import SessionManager


class FakeSocket:
    def sendall(self, data):
        pass


@pytest.fixture
def database():
    temp_dir = tempfile.TemporaryDirectory()

    db_path = Path(temp_dir.name) / "test.db"

    database = Database()

    database.connection.close()

    database.connection = sqlite3.connect(
        db_path,
        check_same_thread=False,
    )

    database.connection.row_factory = sqlite3.Row
    database.cursor = database.connection.cursor()

    database.initialize()

    yield database

    database.close()
    temp_dir.cleanup()


@pytest.fixture
def auth_handler(database):
    return AuthHandler(database)


@pytest.fixture
def session_manager():
    return SessionManager()


@pytest.fixture
def group_handler(database, session_manager):
    database.create_user("alice", "hash")
    database.create_user("bob", "hash")

    return GroupHandler(
        database=database,
        session_manager=session_manager,
    )


@pytest.fixture
def message_handler(database, session_manager):
    database.create_user("alice", "hash")
    database.create_user("bob", "hash")

    session_manager.add_session(
        "bob",
        FakeSocket(),
    )

    return MessageHandler(
        database=database,
        session_manager=session_manager,
    )