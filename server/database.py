import sqlite3

from server.models import (
    DATABASE_NAME,
    CREATE_USERS_TABLE,
)
from server.models import (
    DATABASE_NAME,
    CREATE_USERS_TABLE,
    CREATE_GROUPS_TABLE,
    CREATE_GROUP_MEMBERS_TABLE,
)


class Database:
    def __init__(self):
        self.connection = sqlite3.connect(DATABASE_NAME, check_same_thread=False)
        self.connection.row_factory = sqlite3.Row
        self.cursor = self.connection.cursor()

    def initialize(self):
        self.cursor.execute(CREATE_USERS_TABLE)
        self.cursor.execute(CREATE_GROUPS_TABLE)
        self.cursor.execute(CREATE_GROUP_MEMBERS_TABLE)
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
    

    # -----------------------------
    # Groups
    # -----------------------------

    def create_group(self, name: str, owner: str):
        self.execute(
            """
            INSERT INTO groups (name, owner)
            VALUES (?, ?)
            """,
            (name, owner),
        )

        group = self.fetch_one(
            """
            SELECT id
            FROM groups
            WHERE name = ?
            """,
            (name,),
        )

        self.execute(
            """
            INSERT INTO group_members (group_id, username)
            VALUES (?, ?)
            """,
            (group["id"], owner),
        )


    def group_exists(self, name: str):
        return self.fetch_one(
            """
            SELECT *
            FROM groups
            WHERE name = ?
            """,
            (name,),
        )


    def list_groups(self):
        rows = self.fetch_all(
            """
            SELECT name
            FROM groups
            ORDER BY name
            """
        )

        return [row["name"] for row in rows]


    def join_group(self, name: str, username: str):
        group = self.group_exists(name)

        self.execute(
            """
            INSERT INTO group_members (group_id, username)
            VALUES (?, ?)
            """,
            (group["id"], username),
        )


    def leave_group(self, name: str, username: str):
        group = self.group_exists(name)

        self.execute(
            """
            DELETE FROM group_members
            WHERE group_id = ?
            AND username = ?
            """,
            (group["id"], username),
        )


    def delete_group(self, name: str):
        group = self.group_exists(name)

        self.execute(
            """
            DELETE FROM group_members
            WHERE group_id = ?
            """,
            (group["id"],),
        )

        self.execute(
            """
            DELETE FROM groups
            WHERE id = ?
            """,
            (group["id"],),
        )

    def is_group_member(self, name: str, username: str):
            group = self.group_exists(name)

            if group is None:
                return False

            row = self.fetch_one(
                """
                SELECT *
                FROM group_members
                WHERE group_id = ?
                AND username = ?
                """,
                (group["id"], username),
            )

            return row is not None


    def get_group(self, name: str):
        return self.group_exists(name)
                

    def get_group_members(self, name: str):
        group = self.group_exists(name)

        if group is None:
            return []

        rows = self.fetch_all(
            """
            SELECT username
            FROM group_members
            WHERE group_id = ?
            ORDER BY username
            """,
            (group["id"],),
        )

        return [row["username"] for row in rows]

        


