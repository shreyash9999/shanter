import sqlite3

from server.models import (
    DATABASE_NAME,
    CREATE_USERS_TABLE,
)


class Database:
    def __init__(self):
        self.connection = sqlite3.connect(DATABASE_NAME, check_same_thread=False)
        self.connection.row_factory = sqlite3.Row
        self.cursor = self.connection.cursor()

    def initialize(self):
        self.cursor.execute(CREATE_USERS_TABLE)
        self.connection.commit()

    def execute(self, query, parameters=()):
        self.cursor.execute(query, parameters)
        self.connection.commit()

    def fetch_one(self, query, parameters=()):
        self.cursor.execute(query, parameters)
        return self.cursor.fetchone()

    def fetch_all(self, query, parameters=()):
        self.cursor.execute(query, parameters)
        return self.cursor.fetchall()

    def close(self):
        self.connection.close()

    def create_user(self, username: str, password_hash: str):
        self.cursor.execute(
            """
            INSERT INTO users (username, password_hash)
            VALUES (?, ?)
            """,
            (username, password_hash),
        )
        self.connection.commit()


    def get_user(self, username: str):
        self.cursor.execute(
            """
            SELECT *
            FROM users
            WHERE username = ?
            """,
            (username,),
        )
        return self.cursor.fetchone()


    def username_exists(self, username: str) -> bool:
        return self.get_user(username) is not None
    

    def search_users(self, query: str):
        self.cursor.execute(
            """
            SELECT username
            FROM users
            WHERE username LIKE ?
            ORDER BY username
            """,
            (f"%{query}%",),
        )

        rows = self.cursor.fetchall()
        return [row["username"] for row in rows]