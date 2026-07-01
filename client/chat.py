from common.protocol import PacketType
from common.utils import send_packet


def chat(client_socket, response_manager):
    print("\n=== Chat ===")

    recipient = input("Recipient: ").strip()
    message = input("Message: ").strip()

    packet = {
        "type": PacketType.MESSAGE,
        "payload": {
            "to": recipient,
            "message": message,
        },
    }

    send_packet(client_socket, packet)

    response = response_manager.wait()

    print(f"\n{response['payload']['message']}\n")