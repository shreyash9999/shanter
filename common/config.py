import os

SERVER_HOST = os.getenv(
    "SHANTER_SERVER_HOST",
    "ec2-32-196-240-250.compute-1.amazonaws.com",
)

SERVER_PORT = int(
    os.getenv(
        "SHANTER_SERVER_PORT",
        "8000",
    )
)