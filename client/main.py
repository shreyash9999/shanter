import socket

from client.auth import signup, login

from common.constants import SERVER_HOST, SERVER_PORT
from client.auth import signup


def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((SERVER_HOST, SERVER_PORT))
        print(f"Connected to {SERVER_HOST}:{SERVER_PORT}")

        while True:
            print("\n" + "=" * 30)
            print("        SHANTER")
            print("=" * 30)
            print("1. Sign Up")
            print("2. Login")
            print("3. Exit")

            choice = input("\nChoice: ").strip()

            if choice == "1":
                signup(client_socket)

            elif choice == "2":
                login(client_socket)

            elif choice == "3":
                break

            else:
                print("\nInvalid choice.\n")

    except Exception as error:
        print(f"Error: {error}")

    finally:
        client_socket.close()
        print("Disconnected")


if __name__ == "__main__":
    start_client()