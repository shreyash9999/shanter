import socket
import threading

from client.auth import login
from client.listener import start_listener
from client.response_manager import ResponseManager

from common.constants import SERVER_HOST, SERVER_PORT
from common.protocol import PacketType


class ClientConnection:
    def __init__(self):
        self.socket = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM,
        )

        self.response_manager = ResponseManager()
        self.listener_thread = None

        self.username = None

    def connect(self):
        try:
            self.socket.connect(
                (
                    SERVER_HOST,
                    SERVER_PORT,
                )
            )

        except ConnectionRefusedError:
            print("\n❌ Could not connect to the SHANTER server.")
            print(f"Expected server: {SERVER_HOST}:{SERVER_PORT}")
            print("Start the server first using:")
            print("python3 -m server.main\n")
            return False

        self.listener_thread = threading.Thread(
            target=start_listener,
            args=(
                self.socket,
                self.response_manager,
            ),
            daemon=True,
        )

        self.listener_thread.start()

        return True

    def authenticate(
        self,
        username,
        password,
    ):
        response = login(
            self.socket,
            self.response_manager,
            username,
            password,
        )

        if response["type"] == PacketType.SUCCESS:
            self.username = username
            return True, response

        return False, response

    def close(self):
        self.socket.close()