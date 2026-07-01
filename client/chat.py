from common.protocol import PacketType
from common.utils import send_packet


def chat(client_socket, response_manager, recipient=None):
    print("\n=== Chat ===")

    if recipient is None:
        recipient = input("Recipient: ").strip()

    while True:
        message = input("You> ").strip()

        if message.lower() in {"exit", "quit", "back"}:
            print("Leaving chat...\n")
            break

        if not message:
            continue

        packet = {
            "type": PacketType.MESSAGE,
            "payload": {
                "to": recipient,
                "message": message,
            },
        }

        send_packet(client_socket, packet)

        response = response_manager.wait()

        print(response["payload"]["message"])