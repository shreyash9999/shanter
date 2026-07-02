from common.protocol import PacketType
from common.utils import receive_packet


def start_listener(client_socket, response_manager):
    while True:
        try:
            packet = receive_packet(client_socket)

            if packet is None:
                break

            packet_type = packet.get("type")
            payload = packet.get("payload", {})

            if packet_type == PacketType.MESSAGE:
                sender = payload.get("from", "Unknown")
                message = payload.get("message", "")

                group = payload.get("group")

                print("\n" + "=" * 40)

                if group:
                    print(f"[{group}] {sender}")
                else:
                    print(sender)

                print(message)
                print("=" * 40)
            else:
                response_manager.put(packet)

        except (OSError, ConnectionResetError):
            break

        except Exception as e:
            print(f"\nListener error: {e}")
            break