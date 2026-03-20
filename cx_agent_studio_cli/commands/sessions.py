"""Sessions commands."""
from __future__ import annotations
import json
import click
from rich.console import Console

console = Console()


@click.group(name="sessions")
def sessions_group():
    """Manage app sessions."""
    pass


@sessions_group.command("run")
@click.argument("session_id")
@click.option("--body", required=True, help="JSON body with query/config.")
@click.option("--app", "-a", default=None)
@click.pass_context
def run_cmd(ctx, session_id, body, app):
    """Run a session (send a message)."""
    result = ctx.obj["client"].run_session(session_id, json.loads(body), app_id=app)
    console.print_json(json.dumps(result))


@sessions_group.command("generate-token")
@click.argument("session_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def generate_token_cmd(ctx, session_id, app):
    """Generate a chat token for a session."""
    result = ctx.obj["client"].generate_chat_token(session_id, app_id=app)
    console.print_json(json.dumps(result))
