import socket
import threading

from server.database import Database

from server.auth import AuthHandler

from common.constants import SERVER_HOST, SERVER_PORT
from server.client_handler import handle_client


def start_server():
    database = Database()
    database.initialize()

    auth_handler = AuthHandler(database)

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
            args=(client_socket, client_address, auth_handler),
            daemon=True,
        )

        client_thread.start()


if __name__ == "__main__":
    start_server()
