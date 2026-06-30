import socket

from common.constants import (
    SERVER_HOST,
    SERVER_PORT,
)

from common.utils import send_packet, receive_packet
from common.protocol import PacketType


def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((SERVER_HOST, SERVER_PORT))
        print(f"Connected to {SERVER_HOST}:{SERVER_PORT}")

        while True:
            message = input("> ")

            if message.lower() == "exit":
                break

            packet = {
                "type": PacketType.MESSAGE.value,
                "payload": {
                    "message": message
                }
            }

            send_packet(client_socket, packet)

            response = receive_packet(client_socket)

            print(response)

    except Exception as error:
        print(f"Error: {error}")

    finally:
        client_socket.close()
        print("Disconnected")


if __name__ == "__main__":
    start_client()