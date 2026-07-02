import base64
from pathlib import Path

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

            if packet_type == PacketType.FILE:
                sender = payload.get("from", "Unknown")
                filename = payload.get("filename")
                data = payload.get("data")

                download_dir = Path.home() / "Downloads" / "Shanter"
                download_dir.mkdir(
                    parents=True,
                    exist_ok=True,
                )

                filepath = download_dir / filename

                counter = 1

                while filepath.exists():
                    filepath = (
                        download_dir
                        / f"{Path(filename).stem} ({counter}){Path(filename).suffix}"
                    )
                    counter += 1

                with open(filepath, "wb") as f:
                    f.write(base64.b64decode(data))

                print("\n" + "=" * 40)
                print("📁 File received")
                print(f"From : {sender}")
                print(f"File : {filename}")
                print(f"Saved: {filepath}")
                print("=" * 40)

            elif packet_type == PacketType.MESSAGE:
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