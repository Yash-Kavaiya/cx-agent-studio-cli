"""Config commands."""
from __future__ import annotations
import os
from pathlib import Path
import click
from rich.console import Console
from rich.table import Table

console = Console()

DEFAULT_CONFIG = """\
# CX Agent Studio CLI Configuration
# project: my-gcp-project
# location: us
# app: my-app-id

# profiles:
#   prod:
#     project: prod-project
#     location: us
#     app: prod-app-id
#   staging:
#     project: staging-project
#     location: us
#     app: staging-app-id
"""


@click.group(name="config")
def config_group():
    """Manage CLI configuration."""
    pass


@config_group.command("init")
@click.option("--force", is_flag=True, help="Overwrite existing config.")
def init_cmd(force):
    """Create a .cxas.yaml config file in the current directory."""
    config_path = Path.cwd() / ".cxas.yaml"
    if config_path.exists() and not force:
        console.print(f"[yellow]Config already exists:[/yellow] {config_path}\nUse --force to overwrite.")
        return
    config_path.write_text(DEFAULT_CONFIG)
    console.print(f"[green]Created config:[/green] {config_path}")


@config_group.command("show")
@click.pass_context
def show_cmd(ctx):
    """Show the resolved configuration."""
    client = ctx.obj["client"]
    table = Table(title="Resolved Configuration", show_header=False)
    table.add_column("Key", style="cyan")
    table.add_column("Value", style="green")
    table.add_row("project", client.project or "[red]not set[/red]")
    table.add_row("location", client.location or "us")
    table.add_row("app", client.app or "[dim]not set[/dim]")
    table.add_row("GOOGLE_APPLICATION_CREDENTIALS", os.environ.get("GOOGLE_APPLICATION_CREDENTIALS", "[dim]not set[/dim]"))
    console.print(table)
