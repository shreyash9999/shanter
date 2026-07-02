import base64
from pathlib import Path

from common.protocol import PacketType
from common.utils import send_packet


MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


def send_file(
    client_socket,
    response_manager,
    recipient: str,
    filepath: str,
):
    path = Path(filepath)

    if not path.exists():
        print("File does not exist.")
        return

    if not path.is_file():
        print("Not a valid file.")
        return

    if path.stat().st_size > MAX_FILE_SIZE:
        print("File exceeds the 10 MB limit.")
        return

    with open(path, "rb") as f:
        encoded_data = base64.b64encode(
            f.read()
        ).decode("utf-8")

    packet = {
        "type": PacketType.FILE,
        "payload": {
            "to": recipient,
            "filename": path.name,
            "data": encoded_data,
        },
    }

    if not send_packet(
        client_socket,
        packet,
    ):
        print("Connection lost.")
        return

    response = response_manager.wait()

    print(response["payload"]["message"])