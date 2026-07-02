from common.protocol import PacketType
from common.utils import send_packet


def create_group(client_socket, response_manager, name):
    packet = {
        "type": PacketType.GROUP_CREATE,
        "payload": {
            "name": name,
        },
    }

    send_packet(client_socket, packet)

    return response_manager.wait()


def join_group(client_socket, response_manager, name):
    packet = {
        "type": PacketType.GROUP_JOIN,
        "payload": {
            "name": name,
        },
    }

    send_packet(client_socket, packet)

    return response_manager.wait()


def leave_group(client_socket, response_manager, name):
    packet = {
        "type": PacketType.GROUP_LEAVE,
        "payload": {
            "name": name,
        },
    }

    send_packet(client_socket, packet)

    return response_manager.wait()


def delete_group(client_socket, response_manager, name):
    packet = {
        "type": PacketType.GROUP_DELETE,
        "payload": {
            "name": name,
        },
    }

    send_packet(client_socket, packet)

    return response_manager.wait()


def list_groups(client_socket, response_manager):
    packet = {
        "type": PacketType.GROUP_LIST,
        "payload": {},
    }

    send_packet(client_socket, packet)

    return response_manager.wait()