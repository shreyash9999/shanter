from common.protocol import PacketType
from common.utils import send_packet


def signup(client_socket, response_manager, username, password):
    packet = {
        "type": PacketType.SIGNUP,
        "payload": {
            "username": username,
            "password": password,
        },
    }

    send_packet(client_socket, packet)

    return response_manager.wait()


def login(client_socket, response_manager, username, password):
    packet = {
        "type": PacketType.LOGIN,
        "payload": {
            "username": username,
            "password": password,
        },
    }

    send_packet(client_socket, packet)

    return response_manager.wait()


def logout(client_socket, response_manager):
    packet = {
        "type": PacketType.LOGOUT,
        "payload": {},
    }

    send_packet(client_socket, packet)

    return response_manager.wait()


def search_users(client_socket, response_manager, query):
    packet = {
        "type": PacketType.SEARCH_USER,
        "payload": {
            "query": query,
        },
    }

    send_packet(client_socket, packet)

    return response_manager.wait()


def online_users(client_socket, response_manager):
    packet = {
        "type": PacketType.ONLINE,
        "payload": {},
    }

    send_packet(client_socket, packet)

    return response_manager.wait()

def online_users(client_socket, response_manager):
    print("CLIENT -> Sending ONLINE")

    packet = {
        "type": PacketType.ONLINE,
        "payload": {},
    }

    send_packet(client_socket, packet)

    print("CLIENT -> Waiting...")

    response = response_manager.wait()

    print("CLIENT <-", response)

    return response