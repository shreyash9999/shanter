

class PacketType:
    SIGNUP = "SIGNUP"
    LOGIN = "LOGIN"
    LOGOUT = "LOGOUT"

    SEARCH_USER = "SEARCH_USER"

    MESSAGE = "MESSAGE"

    SUCCESS = "SUCCESS"
    ERROR = "ERROR"

    DISCONNECT = "DISCONNECT"


def success_packet(message: str, **payload):
    return {
        "type": PacketType.SUCCESS,
        "payload": {
            "message": message,
            **payload,
        },
    }


def error_packet(message: str, **payload):
    return {
        "type": PacketType.ERROR,
        "payload": {
            "message": message,
            **payload,
        },
    }