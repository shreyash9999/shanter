import os
import threading

from client.auth import online_users
from client.chat import chat
from client.connection import ClientConnection
from client.listener import start_listener
from client.session import current_user, is_logged_in


def print_help():
    print(
        """
Available commands

online                Show online users
chat <username>       Start private chat
group                 Group commands
send                  Send a file
clear                 Clear terminal
help                  Show this help
exit                  Exit SHANTER
"""
    )


def start_shell():
    if not is_logged_in():
        print("Please login first.")
        return

    connection = ClientConnection()

    if not connection.connect():
        return

    listener_thread = threading.Thread(
        target=start_listener,
        args=(connection.socket, connection.response_manager),
        daemon=True,
    )

    listener_thread.start()

    print("=" * 45)
    print("Welcome to SHANTER")
    print(f"Logged in as: {current_user()}")
    print("=" * 45)

    print_help()

    while True:
        command = input("\nshanter> ").strip()

        if command == "":
            continue

        elif command == "help":
            print_help()

        elif command == "clear":
            os.system("cls" if os.name == "nt" else "clear")

        elif command == "online":
            response = online_users(
                connection.socket,
                connection.response_manager,
            )

            payload = response.get("payload", {})
            users = payload.get("users", [])

            if users:
                print("\nOnline Users\n")

                for user in users:
                    print(f"• {user}")

            else:
                print("No users online.")

        elif command.startswith("chat"):
            parts = command.split(maxsplit=1)

            if len(parts) != 2:
                print("Usage: chat <username>")
                continue

            recipient = parts[1]

            print("=" * 40)
            print(f"Chat with {recipient}")
            print("Type 'back' to leave the chat.")
            print("=" * 40)

            chat(
                connection.socket,
                connection.response_manager,
                recipient,
            )

        elif command == "group":
            print("Group commands coming soon.")

        elif command == "send":
            print("File transfer coming soon.")

        elif command == "exit":
            break

        else:
            print("Unknown command. Type 'help'.")

    connection.close()


if __name__ == "__main__":
    start_shell()