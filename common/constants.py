import os


SERVER_HOST = os.getenv(
    "SHANTER_SERVER_HOST",
    "127.0.0.1",
)

SERVER_PORT = int(
    os.getenv(
        "SHANTER_SERVER_PORT",
        "8000",
    )
)

BUFFER_SIZE = 1024

ENCODING = "utf-8"