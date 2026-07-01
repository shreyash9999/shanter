from socket import socket


class SessionManager:
    def __init__(self):
        # username -> client socket
        self._sessions: dict[str, socket] = {}

    def add_session(self, username: str, client_socket: socket) -> None:
        """
        Store the socket for a logged-in user.
        """
        self._sessions[username] = client_socket

    def remove_session(self, username: str) -> None:
        """
        Remove a user from active sessions.
        """
        self._sessions.pop(username, None)

    def get_socket(self, username: str) -> socket | None:
        """
        Return the socket for a user, or None if offline.
        """
        return self._sessions.get(username)

    def is_online(self, username: str) -> bool:
        """
        Check whether a user is currently online.
        """
        return username in self._sessions

    def get_username(self, client_socket: socket) -> str | None:
        """
        Find the username associated with a socket.
        Returns None if not found.
        """
        for username, sock in self._sessions.items():
            if sock == client_socket:
                return username
        return None

    def get_online_users(self) -> list[str]:
        """
        Return a list of all online usernames.
        """
        return list(self._sessions.keys())