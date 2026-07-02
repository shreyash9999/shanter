import typer

from client.shell import start_shell
from client.connection import ClientConnection
from client.auth import signup
from common.protocol import PacketType
from common.version import VERSION

app = typer.Typer(
    help="SHANTER - Terminal-based real-time chat application",
    no_args_is_help=True,
)


def get_connection():
    connection = ClientConnection()

    if not connection.connect():
        return None

    return connection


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
def shell():
    """Start the interactive SHANTER shell."""

    start_shell()


@app.command()
def version():
    """Show version."""

    typer.echo(f"SHANTER v{VERSION}")


def main():
    app()


if __name__ == "__main__":
    main()