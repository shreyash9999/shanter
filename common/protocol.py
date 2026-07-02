class PacketType:
    SIGNUP = "SIGNUP"
    LOGIN = "LOGIN"
    LOGOUT = "LOGOUT"

    SEARCH_USER = "SEARCH_USER"
    ONLINE = "ONLINE"

    GROUP_CREATE = "GROUP_CREATE"
    GROUP_JOIN = "GROUP_JOIN"
    GROUP_LEAVE = "GROUP_LEAVE"
    GROUP_LIST = "GROUP_LIST"
    GROUP_DELETE = "GROUP_DELETE"

    GROUP_MESSAGE = "GROUP_MESSAGE"

    MESSAGE = "MESSAGE"
    FILE = "FILE"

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