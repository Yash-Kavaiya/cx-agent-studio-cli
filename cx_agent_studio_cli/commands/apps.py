"""Apps commands."""
from __future__ import annotations
import json
import click
from rich.console import Console

console = Console()


@click.group(name="apps")
def apps_group():
    """Manage CX Agent Studio apps."""
    pass


@apps_group.command("list")
@click.pass_context
def list_cmd(ctx):
    """List all apps."""
    result = ctx.obj["client"].list_apps()
    console.print_json(json.dumps(result))


@apps_group.command("get")
@click.argument("app_id")
@click.pass_context
def get_cmd(ctx, app_id):
    """Get a specific app."""
    result = ctx.obj["client"].get_app(app_id)
    console.print_json(json.dumps(result))


@apps_group.command("create")
@click.option("--body", required=True, help="JSON body for the app.")
@click.pass_context
def create_cmd(ctx, body):
    """Create a new app."""
    result = ctx.obj["client"].create_app(json.loads(body))
    console.print_json(json.dumps(result))


@apps_group.command("delete")
@click.argument("app_id")
@click.pass_context
def delete_cmd(ctx, app_id):
    """Delete an app."""
    result = ctx.obj["client"].delete_app(app_id)
    console.print_json(json.dumps(result))


@apps_group.command("patch")
@click.argument("app_id")
@click.option("--body", required=True, help="JSON body with fields to update.")
@click.option("--update-mask", default=None)
@click.pass_context
def patch_cmd(ctx, app_id, body, update_mask):
    """Update an app."""
    data = json.loads(body)
    result = ctx.obj["client"].patch_app(data, update_mask=update_mask)
    console.print_json(json.dumps(result))


@apps_group.command("export")
@click.argument("app_id", required=False)
@click.pass_context
def export_cmd(ctx, app_id):
    """Export an app."""
    result = ctx.obj["client"].export_app(app_id)
    console.print_json(json.dumps(result))
