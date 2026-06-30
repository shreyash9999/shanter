from common.protocol import PacketType
from common.utils import send_packet, receive_packet


def signup(client_socket):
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

    response = receive_packet(client_socket)

    print(f"\n{response['payload']['message']}\n")



def login(client_socket):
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

    response = receive_packet(client_socket)

    print(f"\n{response['payload']['message']}\n")

    return response


def search_users(client_socket):
    print("\n=== Search Users ===")

    query = input("Search: ").strip()

    packet = {
        "type": PacketType.SEARCH_USER,
        "payload": {
            "query": query,
        },
    }

    send_packet(client_socket, packet)

    response = receive_packet(client_socket)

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