from common.protocol import PacketType, success_packet
from common.utils import receive_packet, send_packet


def handle_client(client_socket, client_address, auth_handler):
    print(f"[CONNECTED] {client_address}")

    try:
        while True:
            packet = receive_packet(client_socket)

            if packet is None:
                print(f"[DISCONNECTED] {client_address}")
                break

            packet_type = packet.get("type")
            payload = packet.get("payload", {})

            username = payload.get("username", "")
            password = payload.get("password", "")

            if packet_type == PacketType.SIGNUP:
                response = auth_handler.handle_signup(
                    username=username,
                    password=password,
                )

            elif packet_type == PacketType.LOGIN:
                response = auth_handler.handle_login(
                    username=username,
                    password=password,
                )

            elif packet_type == PacketType.SEARCH_USER:
                query = payload.get("query", "")
                response = auth_handler.handle_search_users(query)

            else:
                print(f"[{client_address}] {packet}")
                response = success_packet("Packet received")

            send_packet(client_socket, response)

    except Exception as error:
        print(f"[ERROR] {client_address}: {error}")

    finally:
        client_socket.close()
        print(f"[CLOSED] {client_address}")