from common.protocol import success_packet, error_packet


class GroupHandler:
    def __init__(self, database):
        self.database = database

    def create_group(self, name, owner):
        name = name.strip()

        if not name:
            return error_packet("Group name cannot be empty.")

        if self.database.group_exists(name):
            return error_packet("Group already exists.")

        self.database.create_group(name, owner)

        return success_packet("Group created successfully.")

    def list_groups(self):
        groups = self.database.list_groups()

        return success_packet(
            "Groups retrieved.",
            groups=groups,
        )

    def join_group(self, name, username):
        if not self.database.group_exists(name):
            return error_packet("Group does not exist.")

        if self.database.is_group_member(name, username):
            return error_packet("You are already a member of this group.")

        self.database.join_group(name, username)

        return success_packet("Joined group successfully.")

    def leave_group(self, name, username):
        if not self.database.group_exists(name):
            return error_packet("Group does not exist.")

        if not self.database.is_group_member(name, username):
            return error_packet("You are not a member of this group.")

        self.database.leave_group(name, username)

        return success_packet("Left group successfully.")

    def delete_group(self, name):
        if not self.database.group_exists(name):
            return error_packet("Group does not exist.")

        self.database.delete_group(name)

        return success_packet("Group deleted successfully.")