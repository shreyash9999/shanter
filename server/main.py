import socket
import threading

from common.constants import SERVER_HOST, SERVER_PORT

from server.auth import AuthHandler
from server.client_handler import handle_client
from server.database import Database
from server.message_handler import MessageHandler
from server.session_manager import SessionManager
from server.group_handler import GroupHandler


def start_server():
    # Shared services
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

    print("Database initialized")

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server_socket.bind((SERVER_HOST, SERVER_PORT))
    server_socket.listen()

    print(f"Server listening on {SERVER_HOST}:{SERVER_PORT}")

    while True:
        client_socket, client_address = server_socket.accept()

        print(f"New connection from {client_address}")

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