from common.version import VERSION

import os
import socket
import threading

from client.auth import signup, login, search_users
from client.chat import chat
from client.listener import start_listener
from client.response_manager import ResponseManager
from client.state import ClientState

from common.constants import SERVER_HOST, SERVER_PORT
from common.protocol import PacketType
from common.utils import send_packet


def print_help():
    print(
        """
Available commands:

register   Create a new account
login      Login to your account
search     Search users
chat       Send a message
logout     Logout
whoami     Show current user
help       Show this help
exit       Exit SHANTER
"""
    )


def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    state = ClientState()
    response_manager = ResponseManager()

    try:
        try:
            client_socket.connect((SERVER_HOST, SERVER_PORT))
        except ConnectionRefusedError:
            print("\n❌ Could not connect to the SHANTER server.")
            print(f"Expected server: {SERVER_HOST}:{SERVER_PORT}")
            print("Start the server first using:")
            print("python3 -m server.main\n")
            return

        print(f"Connected to {SERVER_HOST}:{SERVER_PORT}")

        listener_thread = threading.Thread(
            target=start_listener,
            args=(client_socket, response_manager),
            daemon=True,
        )
        listener_thread.start()

        print_help()

        while True:
            command = input("\nshanter> ").strip().lower()

            if command == "help":
                print_help()

            elif command == "register":
                signup(client_socket, response_manager)

            elif command == "login":
                if state.logged_in:
                    print("Already logged in.")
                    continue

                response = login(client_socket, response_manager)

                if response.get("type") == PacketType.SUCCESS:
                    state.logged_in = True
                    state.username = response["payload"]["username"]

            elif command.startswith("search"):
                if not state.logged_in:
                    print("Please login first.")
                    continue

                parts = command.split(maxsplit=1)

                if len(parts) == 2:
                    search_users(
                        client_socket,
                        response_manager,
                        parts[1],
                    )
                else:
                    search_users(
                        client_socket,
                        response_manager,
                    )
            elif command.startswith("chat"):
                if not state.logged_in:
                    print("Please login first.")
                    continue

                parts = command.split(maxsplit=1)

                if len(parts) == 2:
                    chat(
                        client_socket,
                        response_manager,
                        parts[1],
                    )
                else:
                    chat(
                        client_socket,
                        response_manager,
                    )

            elif command == "logout":
                if not state.logged_in:
                    print("You are not logged in.")
                    continue

                packet = {
                    "type": PacketType.LOGOUT,
                    "payload": {},
                }

                send_packet(client_socket, packet)

                response = response_manager.wait()

                print(response["payload"]["message"])

                state.logged_in = False
                state.username = None

            elif command == "whoami":
                if state.logged_in:
                    print(f"Logged in as: {state.username}")
                else:
                    print("Not logged in.")

            elif command == "exit":
                break

            elif command == "":
                continue

            elif command == "clear":
                os.system("cls" if os.name == "nt" else "clear")

            elif command == "version":
                print(f"SHANTER v{VERSION}")

            else:
                print("Unknown command. Type 'help'.")

    finally:
        client_socket.close()


if __name__ == "__main__":
    start_client()