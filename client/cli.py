import typer

from client.connection import ClientConnection
from client.auth import signup, login

from client.auth import (
    signup,
    login as login_user,
    search_users,
)
from client.session import save_session
from common.protocol import PacketType

from client.auth import online_users

from client.session import (
    save_session,
    load_session,
    clear_session,
    current_user,
    is_logged_in,
)

from client.shell import start_shell


VERSION = "1.0.0"

app = typer.Typer(
    help="SHANTER - Terminal-based real-time chat application",
    no_args_is_help=True,
)

group_app = typer.Typer(
    help="Manage group chats",
    no_args_is_help=True,
)

app.add_typer(group_app, name="group")


def get_connection():
    """
    Creates a connection to the SHANTER server.
    Returns a ClientConnection object or None if connection fails.
    """
    connection = ClientConnection()

    if not connection.connect():
        return None

    return connection


# ==========================================================
# Main Commands
# ==========================================================

@app.command()
def register():
    """Register a new account."""

    connection = get_connection()

    if connection is None:
        return

    username = typer.prompt("Username")

    password = typer.prompt(
        "Password",
        hide_input=True,
    )

    response = signup(
        connection.socket,
        connection.response_manager,
        username,
        password,
    )

    payload = response.get("payload", {})

    typer.secho(
        payload.get("message", ""),
        fg=(
            typer.colors.GREEN
            if response.get("type") == PacketType.SUCCESS
            else typer.colors.RED
        ),
    )

    connection.close()

@app.command()
def login():
    """Login to your account."""

    connection = get_connection()

    if connection is None:
        return

    username = typer.prompt("Username")

    password = typer.prompt(
        "Password",
        hide_input=True,
    )

    response = login_user(
        connection.socket,
        connection.response_manager,
        username,
        password,
    )

    payload = response.get("payload", {})

    if response.get("type") == PacketType.SUCCESS:
        save_session(username)

    typer.secho(
        payload.get("message", ""),
        fg=(
            typer.colors.GREEN
            if response.get("type") == PacketType.SUCCESS
            else typer.colors.RED
        ),
    )

    connection.close()

@app.command()
def logout():
    """Logout from your account."""

    if not is_logged_in():
        typer.secho(
            "You are not logged in.",
            fg=typer.colors.RED,
        )
        return

    connection = get_connection()

    if connection is None:
        return

    from common.protocol import PacketType
    from common.utils import send_packet

    packet = {
        "type": PacketType.LOGOUT,
        "payload": {},
    }

    send_packet(connection.socket, packet)

    response = connection.response_manager.wait()

    payload = response.get("payload", {})

    clear_session()

    typer.secho(
        payload.get("message", "Logged out."),
        fg=typer.colors.GREEN,
    )

    connection.close()


@app.command()
def whoami():
    """Show the currently logged-in user."""

    if not is_logged_in():
        typer.secho(
            "You are not logged in.",
            fg=typer.colors.RED,
        )
        return

    typer.secho(
        f"Logged in as: {current_user()}",
        fg=typer.colors.GREEN,
    )


@app.command()
def online():
    """Show online users."""

    if not is_logged_in():
        typer.secho(
            "Please login first.",
            fg=typer.colors.RED,
        )
        return

    connection = get_connection()

    if connection is None:
        return

    response = online_users(
        connection.socket,
        connection.response_manager,
    )

    payload = response.get("payload", {})

    users = payload.get("users", [])

    if users:
        typer.secho(
            "\nOnline Users:",
            fg=typer.colors.GREEN,
        )

        for user in users:
            typer.echo(f"• {user}")
    else:
        typer.secho(
            "No users are online.",
            fg=typer.colors.YELLOW,
        )

    connection.close()


@app.command()
def search(username: str):
    """Search for a user."""

    if not is_logged_in():
        typer.secho(
            "Please login first.",
            fg=typer.colors.RED,
        )
        return

    connection = get_connection()

    if connection is None:
        return

    response = search_users(
        connection.socket,
        connection.response_manager,
        username,
    )

    payload = response.get("payload", {})

    typer.secho(
        payload.get("message", ""),
        fg=(
            typer.colors.GREEN
            if response.get("type") == PacketType.SUCCESS
            else typer.colors.RED
        ),
    )

    users = payload.get("users", [])

    if users:
        typer.echo()

        for user in users:
            typer.echo(f"• {user}")

    connection.close()


@app.command()
def chat(username: str):
    """Start a private chat."""
    typer.echo(f"Starting chat with '{username}'")


@app.command()
def send(filepath: str, username: str):
    """Send a file to a user."""
    typer.echo(f"Sending '{filepath}' to '{username}'")


@app.command()
def version():
    """Show SHANTER version."""
    typer.echo(f"SHANTER v{VERSION}")


@app.command()
def shell():
    """Start the interactive SHANTER shell."""

    start_shell()


# ==========================================================
# Group Commands
# ==========================================================

@group_app.command("create")
def create_group(
    name: str,
    description: str = typer.Option(
        "",
        "--description",
        "-d",
        help="Optional group description.",
    ),
):
    """Create a new group."""
    typer.echo(f"Creating group '{name}'")

    if description:
        typer.echo(f"Description: {description}")


@group_app.command("join")
def join_group(name: str):
    """Join a group."""
    typer.echo(f"Joining group '{name}'")


@group_app.command("leave")
def leave_group(name: str):
    """Leave a group."""
    typer.echo(f"Leaving group '{name}'")


@group_app.command("list")
def list_groups():
    """List all groups."""
    typer.echo("Listing groups")


@group_app.command("delete")
def delete_group(name: str):
    """Delete a group (owner only)."""
    typer.echo(f"Deleting group '{name}'")


@group_app.command("chat")
def group_chat(name: str):
    """Open a group chat."""
    typer.echo(f"Opening group chat '{name}'")


# ==========================================================
# Entry Point
# ==========================================================

def main():
    app()


if __name__ == "__main__":
    main()