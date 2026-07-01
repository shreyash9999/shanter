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


def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    state = ClientState()
    response_manager = ResponseManager()

    try:
        client_socket.connect((SERVER_HOST, SERVER_PORT))
        print(f"Connected to {SERVER_HOST}:{SERVER_PORT}")

        listener_thread = threading.Thread(
            target=start_listener,
            args=(client_socket, response_manager),
            daemon=True,
        )
        listener_thread.start()

        while True:

            if not state.logged_in:

                print("\n==============================")
                print("        SHANTER")
                print("==============================")
                print("1. Sign Up")
                print("2. Login")
                print("3. Exit")

                choice = input("\nChoice: ").strip()

                if choice == "1":
                    signup(client_socket, response_manager)

                elif choice == "2":
                    response = login(client_socket, response_manager)

                    if response.get("type") == PacketType.SUCCESS:
                        state.logged_in = True
                        state.username = response["payload"]["username"]

                elif choice == "3":
                    break

                else:
                    print("\nInvalid choice.\n")

            else:

                print("\n==============================")
                print(f"Logged in as: {state.username}")
                print("==============================")
                print("1. Search Users")
                print("2. Chat")
                print("3. Logout")

                choice = input("\nChoice: ").strip()

                if choice == "1":
                    search_users(client_socket, response_manager)

                elif choice == "2":
                    chat(client_socket, response_manager)

                elif choice == "3":
                    packet = {
                        "type": PacketType.LOGOUT,
                        "payload": {},
                    }

                    send_packet(client_socket, packet)

                    response = response_manager.wait()

                    print(f"\n{response['payload']['message']}\n")

                    state.logged_in = False
                    state.username = None

                else:
                    print("\nInvalid choice.\n")

    finally:
        client_socket.close()


if __name__ == "__main__":
    start_client()