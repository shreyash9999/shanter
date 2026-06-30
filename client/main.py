import socket

from common.constants import (
    SERVER_HOST,
    SERVER_PORT,
    BUFFER_SIZE,
    ENCODING,
)


def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((SERVER_HOST, SERVER_PORT))
        print(f"Connected to {SERVER_HOST}:{SERVER_PORT}")

        while True:
            message = input("> ")

            if message.lower() == "exit":
                break

            client_socket.send(message.encode(ENCODING))

            response = client_socket.recv(BUFFER_SIZE)

            print(response.decode(ENCODING))

    except Exception as error:
        print(f"Error: {error}")

    finally:
        client_socket.close()
        print("Disconnected")


if __name__ == "__main__":
    start_client()
