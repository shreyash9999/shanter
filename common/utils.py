import json
import struct
from socket import socket

from common.constants import ENCODING


def packet_to_bytes(packet: dict) -> bytes:
    return json.dumps(packet).encode(ENCODING)


def bytes_to_packet(data: bytes) -> dict:
    return json.loads(data.decode(ENCODING))


def send_packet(sock: socket, packet: dict) -> bool:
    try:
        payload = packet_to_bytes(packet)

        header = struct.pack("!I", len(payload))

        sock.sendall(header + payload)

        return True

    except (BrokenPipeError, ConnectionResetError, OSError):
        return False


def receive_packet(sock: socket) -> dict | None:
    header = recv_exact(sock, 4)

    if header is None:
        return None

    packet_length = struct.unpack("!I", header)[0]

    payload = recv_exact(sock, packet_length)

    if payload is None:
        return None

    return bytes_to_packet(payload)


def recv_exact(sock: socket, size: int) -> bytes | None:
    data = b""

    while len(data) < size:
        chunk = sock.recv(size - len(data))

        if not chunk:
            return None

        data += chunk

    return data