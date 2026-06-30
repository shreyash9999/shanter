from enum import Enum


class PacketType(Enum):
    SIGNUP = "SIGNUP"
    LOGIN = "LOGIN"

    SEARCH = "SEARCH"

    MESSAGE = "MESSAGE"

    SUCCESS = "SUCCESS"
    ERROR = "ERROR"

    DISCONNECT = "DISCONNECT"
