from common.protocol import PacketType
from common.utils import send_packet


def signup(client_socket, response_manager):
    print("\n=== Sign Up ===")

    username = input("Username: ").strip()
    password = input("Password: ").strip()

    packet = {
        "type": PacketType.SIGNUP,
        "payload": {
            "username": username,
            "password": password,
        },
    }

    send_packet(client_socket, packet)

    response = response_manager.wait()

    print(f"\n{response['payload']['message']}\n")


def login(client_socket, response_manager):
    print("\n=== Login ===")

    username = input("Username: ").strip()
    password = input("Password: ").strip()

    packet = {
        "type": PacketType.LOGIN,
        "payload": {
            "username": username,
            "password": password,
        },
    }

    send_packet(client_socket, packet)

    response = response_manager.wait()

    print(f"\n{response['payload']['message']}\n")

    if response.get("type") == PacketType.SUCCESS:
        response["payload"]["username"] = username

    return response


def search_users(client_socket, response_manager, query=None):
    print("\n=== Search Users ===")

    if query is None:
        query = input("Search: ").strip()

    packet = {
        "type": PacketType.SEARCH_USER,
        "payload": {
            "query": query,
        },
    }

    send_packet(client_socket, packet)

    response = response_manager.wait()

    payload = response.get("payload", {})

    print(f"\n{payload.get('message', '')}")

    users = payload.get("users", [])

    if users:
        print("\nUsers:")
        for user in users:
            print(f"- {user}")
    else:
        print("No users found.")

    print()

    send_packet(client_socket, packet)

    response = response_manager.wait()

    payload = response.get("payload", {})

    print(f"\n{payload.get('message', '')}")

    users = payload.get("users", [])

    if users:
        print("\nUsers:")
        for user in users:
            print(f"- {user}")
    else:
        print("No users found.")

    print()