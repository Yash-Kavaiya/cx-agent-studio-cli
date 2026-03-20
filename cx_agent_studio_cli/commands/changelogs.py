"""Changelogs commands."""
from __future__ import annotations
import json
import click
from rich.console import Console

console = Console()


@click.group(name="changelogs")
def changelogs_group():
    """View app changelogs."""
    pass


@changelogs_group.command("list")
@click.option("--app", "-a", default=None)
@click.pass_context
def list_cmd(ctx, app):
    console.print_json(json.dumps(ctx.obj["client"].list_changelogs(app_id=app)))


@changelogs_group.command("get")
@click.argument("changelog_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def get_cmd(ctx, changelog_id, app):
    console.print_json(json.dumps(ctx.obj["client"].get_changelog(changelog_id, app_id=app)))
