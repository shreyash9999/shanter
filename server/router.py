from common.protocol import PacketType


class PacketRouter:
    def __init__(
        self,
        auth_handler,
        message_handler,
        group_handler,
        session_manager,
    ):
        self.auth_handler = auth_handler
        self.message_handler = message_handler
        self.group_handler = group_handler
        self.session_manager = session_manager

    def dispatch(
        self,
        packet_type,
        payload,
        current_user,
        client_socket,
    ):
        username = payload.get("username", "")
        password = payload.get("password", "")

        if packet_type == PacketType.SIGNUP:
            return (
                self.auth_handler.handle_signup(
                    username,
                    password,
                ),
                current_user,
            )

        if packet_type == PacketType.LOGIN:
            response = self.auth_handler.handle_login(
                username,
                password,
            )

            if response["type"] == PacketType.SUCCESS:
                current_user = username
                self.session_manager.add_session(
                    username,
                    client_socket,
                )

            return response, current_user

        if packet_type == PacketType.SEARCH_USER:
            return (
                self.auth_handler.handle_search_users(
                    payload.get("query", ""),
                ),
                current_user,
            )

        if packet_type == PacketType.ONLINE:
            return (
                self.message_handler.handle_online_users(),
                current_user,
            )

        if packet_type == PacketType.MESSAGE:
            return (
                self.message_handler.handle_message(
                    sender=current_user,
                    recipient=payload.get("to", ""),
                    message=payload.get("message", ""),
                ),
                current_user,
            )

        if packet_type == PacketType.FILE:
            return (
                self.message_handler.handle_file(
                    sender=current_user,
                    recipient=payload.get("to", ""),
                    filename=payload.get("filename", ""),
                    data=payload.get("data", ""),
                ),
                current_user,
            )

        if packet_type == PacketType.GROUP_CREATE:
            return (
                self.group_handler.create_group(
                    payload.get("name", ""),
                    current_user,
                ),
                current_user,
            )

        if packet_type == PacketType.GROUP_JOIN:
            return (
                self.group_handler.join_group(
                    payload.get("name", ""),
                    current_user,
                ),
                current_user,
            )

        if packet_type == PacketType.GROUP_LEAVE:
            return (
                self.group_handler.leave_group(
                    payload.get("name", ""),
                    current_user,
                ),
                current_user,
            )

        if packet_type == PacketType.GROUP_DELETE:
            return (
                self.group_handler.delete_group(
                    payload.get("name", ""),
                ),
                current_user,
            )

        if packet_type == PacketType.GROUP_LIST:
            return (
                self.group_handler.list_groups(),
                current_user,
            )

        if packet_type == PacketType.GROUP_MESSAGE:
            return (
                self.group_handler.send_group_message(
                    payload.get("group", ""),
                    current_user,
                    payload.get("message", ""),
                ),
                current_user,
            )

        if packet_type == PacketType.LOGOUT:
            if current_user is not None:
                self.session_manager.remove_session(
                    current_user,
                )
                current_user = None

            return (
                self.auth_handler.handle_logout(),
                current_user,
            )

        return None, current_user