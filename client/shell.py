import os

from client.auth import (
    login,
    logout,
    online_users,
)
from client.chat import chat
from client.connection import ClientConnection
from client.group import (
    create_group,
    join_group,
    leave_group,
    delete_group,
    list_groups,
)
from client.group_chat import group_chat
from client.file_transfer import send_file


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
    connection = ClientConnection()

    if not connection.connect():
        return

    username = input("Username: ").strip()
    password = input("Password: ")

    response = login(
        connection.socket,
        connection.response_manager,
        username,
        password,
    )

    if response["type"] != "SUCCESS":
        print(response["payload"]["message"])
        connection.close()
        return

    print("=" * 45)
    print("Welcome to SHANTER")
    print(f"Logged in as: {username}")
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

            users = response.get("payload", {}).get("users", [])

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

            chat(
                connection.socket,
                connection.response_manager,
                parts[1],
            )

        elif command.startswith("send"):

            #print(">>> SEND COMMAND DETECTED <<<")

            parts = command.split(maxsplit=2)

            if len(parts) != 3:
                print("Usage: send <filepath> <username>")
                continue

            filepath = parts[1]
            recipient = parts[2]

            send_file(
                connection.socket,
                connection.response_manager,
                recipient,
                filepath,
            )
        elif command.startswith("group"):
            parts = command.split()

            if len(parts) < 2:
                print(
                    """
                Group Commands

                group create <name>
                group join <name>
                group leave <name>
                group list
                group delete <name>
                group chat <name>
                """
                )
                continue

            action = parts[1]

            if action == "list":
                response = list_groups(
                    connection.socket,
                    connection.response_manager,
                )

                groups = response.get("payload", {}).get("groups", [])

                if groups:
                    print()

                    for group in groups:
                        print(f"• {group}")
                else:
                    print("No groups found.")

                continue

            if len(parts) != 3:
                print(f"Usage: group {action} <group_name>")
                continue

            group_name = parts[2]

            if action == "create":
                response = create_group(
                    connection.socket,
                    connection.response_manager,
                    group_name,
                )

            elif action == "join":
                response = join_group(
                    connection.socket,
                    connection.response_manager,
                    group_name,
                )

            elif action == "leave":
                response = leave_group(
                    connection.socket,
                    connection.response_manager,
                    group_name,
                )

            elif action == "delete":
                response = delete_group(
                    connection.socket,
                    connection.response_manager,
                    group_name,
                )

            elif action == "chat":
                group_chat(
                    connection.socket,
                    connection.response_manager,
                    group_name,
                )
                continue

            else:
                print("Unknown group command.")
                continue

            print(response["payload"]["message"])

        elif command == "exit":
            logout(
                connection.socket,
                connection.response_manager,
            )
            print("Logged out.")
            break

        else:
            print("Unknown command.")

    connection.close()


if __name__ == "__main__":
    start_shell()