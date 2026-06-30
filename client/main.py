import socket

from client.auth import signup, login, search_users
from common.constants import SERVER_HOST, SERVER_PORT


def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    logged_in = False

    try:
        client_socket.connect((SERVER_HOST, SERVER_PORT))
        print(f"Connected to {SERVER_HOST}:{SERVER_PORT}")

        while True:

            if not logged_in:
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
                    response = login(client_socket)

                    if response and response.get("type") == "SUCCESS":
                        logged_in = True

                elif choice == "3":
                    break

                else:
                    print("\nInvalid choice.\n")

            else:
                print("\n" + "=" * 30)
                print("      SHANTER HOME")
                print("=" * 30)
                print("1. Search Users")
                print("2. Logout")

                choice = input("\nChoice: ").strip()

                if choice == "1":
                    search_users(client_socket)

                elif choice == "2":
                    logged_in = False
                    print("\nLogged out.\n")

                else:
                    print("\nInvalid choice.\n")

    except Exception as error:
        print(f"Error: {error}")

    finally:
        client_socket.close()
        print("Disconnected")


if __name__ == "__main__":
    start_client()