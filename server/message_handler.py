from common.protocol import PacketType, success_packet, error_packet
from common.utils import send_packet


class MessageHandler:
    def __init__(self, database, session_manager):
        self.database = database
        self.session_manager = session_manager

    def handle_online_users(self):
        users = self.session_manager.get_online_users()

        return success_packet(
            "Online users retrieved.",
            users=users,
        )

    def handle_message(
        self,
        sender: str,
        recipient: str,
        message: str,
    ):
        recipient = recipient.strip()
        message = message.strip()

        if not recipient:
            return error_packet("Recipient cannot be empty")

        if not message:
            return error_packet("Message cannot be empty")

        if not self.database.username_exists(recipient):
            return error_packet("User does not exist")

        recipient_socket = self.session_manager.get_socket(recipient)

        if recipient_socket is None:
            return error_packet("User is offline")

        packet = {
            "type": PacketType.MESSAGE,
            "payload": {
                "from": sender,
                "message": message,
            },
        }

        if not send_packet(
            recipient_socket,
            packet,
        ):
            self.session_manager.remove_session(recipient)

            return error_packet(
                "User disconnected."
            )

        return success_packet("Message sent.")

    def handle_file(
        self,
        sender: str,
        recipient: str,
        filename: str,
        data: str,
    ):
        recipient = recipient.strip()

        if not recipient:
            return error_packet("Recipient cannot be empty")

        if not self.database.username_exists(recipient):
            return error_packet("User does not exist")

        recipient_socket = self.session_manager.get_socket(recipient)

        if recipient_socket is None:
            return error_packet("User is offline")

        packet = {
            "type": PacketType.FILE,
            "payload": {
                "from": sender,
                "filename": filename,
                "data": data,
            },
        }

        if not send_packet(
            recipient_socket,
            packet,
        ):
            self.session_manager.remove_session(recipient)

            return error_packet(
                "User disconnected."
            )

        return success_packet(
            "File sent successfully."
        )