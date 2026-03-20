"""Tools commands."""
from __future__ import annotations
import json
import click
from rich.console import Console

console = Console()


@click.group(name="tools")
def tools_group():
    """Manage tools within an app."""
    pass


@tools_group.command("list")
@click.option("--app", "-a", default=None)
@click.pass_context
def list_cmd(ctx, app):
    console.print_json(json.dumps(ctx.obj["client"].list_tools(app_id=app)))


@tools_group.command("get")
@click.argument("tool_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def get_cmd(ctx, tool_id, app):
    console.print_json(json.dumps(ctx.obj["client"].get_tool(tool_id, app_id=app)))


@tools_group.command("create")
@click.option("--body", required=True)
@click.option("--app", "-a", default=None)
@click.pass_context
def create_cmd(ctx, body, app):
    console.print_json(json.dumps(ctx.obj["client"].create_tool(json.loads(body), app_id=app)))


@tools_group.command("delete")
@click.argument("tool_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def delete_cmd(ctx, tool_id, app):
    console.print_json(json.dumps(ctx.obj["client"].delete_tool(tool_id, app_id=app)))


@tools_group.command("patch")
@click.argument("tool_id")
@click.option("--body", required=True)
@click.option("--update-mask", default=None)
@click.pass_context
def patch_cmd(ctx, tool_id, body, update_mask):
    console.print_json(json.dumps(ctx.obj["client"].patch_tool(tool_id, json.loads(body), update_mask=update_mask)))
