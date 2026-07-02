import socket
import threading

from common.constants import SERVER_HOST, SERVER_PORT
from common.logger import get_logger

from server.auth import AuthHandler
from server.client_handler import handle_client
from server.database import Database
from server.group_handler import GroupHandler
from server.message_handler import MessageHandler
from server.session_manager import SessionManager


logger = get_logger(__name__)


def start_server():
    database = Database()
    database.initialize()

    session_manager = SessionManager()

    auth_handler = AuthHandler(database)

    message_handler = MessageHandler(
        database=database,
        session_manager=session_manager,
    )

    group_handler = GroupHandler(
        database=database,
        session_manager=session_manager,
    )

    logger.info("Database initialized")

    server_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM,
    )

    server_socket.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1,
    )

    server_socket.bind(
        (
            SERVER_HOST,
            SERVER_PORT,
        )
    )

    server_socket.listen()

    logger.info(
        f"Server listening on {SERVER_HOST}:{SERVER_PORT}"
    )

    while True:
        client_socket, client_address = server_socket.accept()

        logger.info(
            f"New connection from {client_address}"
        )

        client_thread = threading.Thread(
            target=handle_client,
            args=(
                client_socket,
                client_address,
                auth_handler,
                message_handler,
                group_handler,
                session_manager,
            ),
            daemon=True,
        )

        client_thread.start()


if __name__ == "__main__":
    start_server()