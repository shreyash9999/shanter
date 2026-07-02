from common.logger import get_logger
from common.protocol import PacketType, success_packet
from common.utils import receive_packet, send_packet


logger = get_logger(__name__)


def handle_client(
    client_socket,
    client_address,
    auth_handler,
    message_handler,
    group_handler,
    session_manager,
):
    logger.info(f"CONNECTED {client_address}")

    current_user = None

    try:
        while True:
            packet = receive_packet(client_socket)

            if packet is None:
                logger.info(f"DISCONNECTED {client_address}")
                break

            packet_type = packet.get("type")
            payload = packet.get("payload", {})

            username = payload.get("username", "")
            password = payload.get("password", "")

            if packet_type == PacketType.SIGNUP:
                response = auth_handler.handle_signup(
                    username=username,
                    password=password,
                )

            elif packet_type == PacketType.LOGIN:
                response = auth_handler.handle_login(
                    username=username,
                    password=password,
                )

                if response["type"] == PacketType.SUCCESS:
                    current_user = username

                    session_manager.add_session(
                        username,
                        client_socket,
                    )

                    logger.info(f"LOGIN {username}")

            elif packet_type == PacketType.SEARCH_USER:
                query = payload.get("query", "")

                response = auth_handler.handle_search_users(query)

            elif packet_type == PacketType.ONLINE:
                response = message_handler.handle_online_users()

            elif packet_type == PacketType.GROUP_CREATE:
                name = payload.get("name", "")

                response = group_handler.create_group(
                    name=name,
                    owner=current_user,
                )

            elif packet_type == PacketType.GROUP_LIST:
                response = group_handler.list_groups()

            elif packet_type == PacketType.GROUP_JOIN:
                name = payload.get("name", "")

                response = group_handler.join_group(
                    name=name,
                    username=current_user,
                )

            elif packet_type == PacketType.GROUP_LEAVE:
                name = payload.get("name", "")

                response = group_handler.leave_group(
                    name=name,
                    username=current_user,
                )

            elif packet_type == PacketType.GROUP_DELETE:
                name = payload.get("name", "")

                response = group_handler.delete_group(name)

            elif packet_type == PacketType.GROUP_MESSAGE:
                group_name = payload.get("group", "")
                message = payload.get("message", "")

                response = group_handler.send_group_message(
                    group_name=group_name,
                    sender=current_user,
                    message=message,
                )

            elif packet_type == PacketType.MESSAGE:
                recipient = payload.get("to", "")
                message = payload.get("message", "")

                response = message_handler.handle_message(
                    sender=current_user,
                    recipient=recipient,
                    message=message,
                )

            elif packet_type == PacketType.FILE:
                recipient = payload.get("to", "")
                filename = payload.get("filename", "")
                data = payload.get("data", "")

                response = message_handler.handle_file(
                    sender=current_user,
                    recipient=recipient,
                    filename=filename,
                    data=data,
                )

            elif packet_type == PacketType.LOGOUT:
                if current_user is not None:
                    session_manager.remove_session(current_user)
                    logger.info(f"LOGOUT {current_user}")
                    current_user = None

                response = auth_handler.handle_logout()

            else:
                logger.warning(
                    f"Unknown packet from {client_address}: {packet}"
                )

                response = success_packet(
                    "Packet received"
                )

            send_packet(
                client_socket,
                response,
            )

    except Exception:
        logger.exception(
            f"Error while handling client {client_address}"
        )

    finally:
        if current_user is not None:
            session_manager.remove_session(
                current_user,
            )

            logger.info(
                f"LOGOUT {current_user}"
            )

        client_socket.close()

        logger.info(
            f"CLOSED {client_address}"
        )