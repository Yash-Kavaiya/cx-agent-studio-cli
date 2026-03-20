"""Versions commands."""
from __future__ import annotations
import json
import click
from rich.console import Console

console = Console()


@click.group(name="versions")
def versions_group():
    """Manage app versions."""
    pass


@versions_group.command("list")
@click.option("--app", "-a", default=None)
@click.pass_context
def list_cmd(ctx, app):
    console.print_json(json.dumps(ctx.obj["client"].list_versions(app_id=app)))


@versions_group.command("get")
@click.argument("version_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def get_cmd(ctx, version_id, app):
    console.print_json(json.dumps(ctx.obj["client"].get_version(version_id, app_id=app)))


@versions_group.command("create")
@click.option("--body", required=True)
@click.option("--app", "-a", default=None)
@click.pass_context
def create_cmd(ctx, body, app):
    console.print_json(json.dumps(ctx.obj["client"].create_version(json.loads(body), app_id=app)))


@versions_group.command("delete")
@click.argument("version_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def delete_cmd(ctx, version_id, app):
    console.print_json(json.dumps(ctx.obj["client"].delete_version(version_id, app_id=app)))


@versions_group.command("restore")
@click.argument("version_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def restore_cmd(ctx, version_id, app):
    console.print_json(json.dumps(ctx.obj["client"].restore_version(version_id, app_id=app)))
