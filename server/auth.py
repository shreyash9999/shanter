import bcrypt

from common.protocol import success_packet, error_packet


class AuthHandler:
    def __init__(self, database):
        self.database = database

    def handle_signup(self, username: str, password: str):
        username = username.strip()

        if not username:
            return error_packet("Username cannot be empty")

        if not password:
            return error_packet("Password cannot be empty")

        if self.database.username_exists(username):
            return error_packet("Username already exists")

        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        self.database.create_user(
            username=username,
            password_hash=password_hash,
        )

        return success_packet("Account created successfully")
    

    def handle_login(self, username: str, password: str):
        username = username.strip()

        if not username:
            return error_packet("Username cannot be empty")

        if not password:
            return error_packet("Password cannot be empty")

        user = self.database.get_user(username)

        if user is None:
            return error_packet("Invalid username or password")

        stored_hash = user["password_hash"]

        if not bcrypt.checkpw(
            password.encode("utf-8"),
            stored_hash.encode("utf-8"),
        ):
            return error_packet("Invalid username or password")

        return success_packet(
            "Login successful",
            username=username,
        )
    

    def handle_search_users(self, query: str):
        query = query.strip()

        if not query:
            return error_packet("Search query cannot be empty")

        users = self.database.search_users(query)

        return success_packet(
            "Users found",
            users=users,
        )
    

    def handle_logout(self):
        return success_packet("Logged out successfully")