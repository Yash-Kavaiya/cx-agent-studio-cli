"""Toolsets commands."""
from __future__ import annotations
import json
import click
from rich.console import Console

console = Console()


@click.group(name="toolsets")
def toolsets_group():
    """Manage toolsets within an app."""
    pass


@toolsets_group.command("list")
@click.option("--app", "-a", default=None)
@click.pass_context
def list_cmd(ctx, app):
    console.print_json(json.dumps(ctx.obj["client"].list_toolsets(app_id=app)))


@toolsets_group.command("get")
@click.argument("toolset_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def get_cmd(ctx, toolset_id, app):
    console.print_json(json.dumps(ctx.obj["client"].get_toolset(toolset_id, app_id=app)))


@toolsets_group.command("create")
@click.option("--body", required=True)
@click.option("--app", "-a", default=None)
@click.pass_context
def create_cmd(ctx, body, app):
    console.print_json(json.dumps(ctx.obj["client"].create_toolset(json.loads(body), app_id=app)))


@toolsets_group.command("delete")
@click.argument("toolset_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def delete_cmd(ctx, toolset_id, app):
    console.print_json(json.dumps(ctx.obj["client"].delete_toolset(toolset_id, app_id=app)))


@toolsets_group.command("patch")
@click.argument("toolset_id")
@click.option("--body", required=True)
@click.option("--update-mask", default=None)
@click.pass_context
def patch_cmd(ctx, toolset_id, body, update_mask):
    console.print_json(json.dumps(ctx.obj["client"].patch_toolset(toolset_id, json.loads(body), update_mask=update_mask)))


@toolsets_group.command("retrieve-tools")
@click.argument("toolset_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def retrieve_tools_cmd(ctx, toolset_id, app):
    console.print_json(json.dumps(ctx.obj["client"].retrieve_toolset_tools(toolset_id, app_id=app)))
