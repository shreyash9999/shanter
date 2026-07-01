import typer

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


# ==========================================================
# Main Commands
# ==========================================================

@app.command()
def register():
    """Register a new account."""
    typer.secho(
        "Register is not implemented yet.",
        fg=typer.colors.YELLOW,
    )


@app.command()
def login():
    """Login to your account."""
    typer.secho(
        "Login is not implemented yet.",
        fg=typer.colors.YELLOW,
    )


@app.command()
def logout():
    """Logout from your account."""
    typer.secho(
        "Logout is not implemented yet.",
        fg=typer.colors.YELLOW,
    )


@app.command()
def whoami():
    """Show the currently logged-in user."""
    typer.secho(
        "Whoami is not implemented yet.",
        fg=typer.colors.YELLOW,
    )


@app.command()
def online():
    """Show online users."""
    typer.secho(
        "Online is not implemented yet.",
        fg=typer.colors.YELLOW,
    )


@app.command()
def search(username: str):
    """Search for a user."""
    typer.echo(f"Searching for '{username}'")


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