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