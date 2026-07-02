from common.utils import (
    packet_to_bytes,
    bytes_to_packet,
)


def test_packet_conversion():
    packet = {
        "type": "TEST",
        "payload": {
            "message": "hello",
        },
    }

    encoded = packet_to_bytes(packet)
    decoded = bytes_to_packet(encoded)

    assert decoded == packet