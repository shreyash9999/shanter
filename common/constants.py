import os

SERVER_HOST = os.getenv(
    "SHANTER_BIND_HOST",
    "0.0.0.0",
)

SERVER_PORT = int(
    os.getenv(
        "SHANTER_SERVER_PORT",
        "8000",
    )
)

BUFFER_SIZE = 1024

ENCODING = "utf-8"