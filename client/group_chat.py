from common.protocol import PacketType
from common.utils import send_packet


def group_chat(
    client_socket,
    response_manager,
    group_name,
):
    print("\n" + "=" * 40)
    print(f"Group: {group_name}")
    print("Type 'back' to leave.")
    print("=" * 40)

    while True:
        message = input("You> ").strip()

        if message.lower() in {"back", "exit", "quit"}:
            print("Leaving group chat...\n")
            break

        if not message:
            continue

        packet = {
            "type": PacketType.GROUP_MESSAGE,
            "payload": {
                "group": group_name,
                "message": message,
            },
        }

        send_packet(client_socket, packet)

        response = response_manager.wait()

        print(response["payload"]["message"])