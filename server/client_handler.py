from common.constants import BUFFER_SIZE, ENCODING


def handle_client(client_socket, client_address):
    print(f"[CONNECTED] {client_address}")

    try:
        while True:
            data = client_socket.recv(BUFFER_SIZE)

            if not data:
                print(f"[DISCONNECTED] {client_address}")
                break

            message = data.decode(ENCODING)

            print(f"[{client_address}] {message}")

            client_socket.send("Message received".encode(ENCODING))

    except Exception as error:
        print(f"[ERROR] {client_address}: {error}")

    finally:
        client_socket.close()
