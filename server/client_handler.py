from common.utils import receive_packet, send_packet
from common.protocol import PacketType



def handle_client(client_socket, client_address):
    print(f"[CONNECTED] {client_address}")

    try:
        while True:
            
            packet = receive_packet(client_socket)

            if packet is None:
                print(f"[DISCONNECTED] {client_address}")
                break
            print(f"[{client_address}] {packet}")

            response = {
                "type": PacketType.SUCCESS.value,
                "payload": {
                    "message": "Packet received"
                }
            }

            send_packet(client_socket, response)

    except Exception as error:
        print(f"[ERROR] {client_address}: {error}")

    finally:
        client_socket.close()
        print(f"[CLOSED] {client_address}")