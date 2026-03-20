"""Conversations commands."""
from __future__ import annotations
import json
import click
from rich.console import Console

console = Console()


@click.group(name="conversations")
def conversations_group():
    """Manage app conversations."""
    pass


@conversations_group.command("list")
@click.option("--app", "-a", default=None)
@click.pass_context
def list_cmd(ctx, app):
    console.print_json(json.dumps(ctx.obj["client"].list_conversations(app_id=app)))


@conversations_group.command("get")
@click.argument("conv_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def get_cmd(ctx, conv_id, app):
    console.print_json(json.dumps(ctx.obj["client"].get_conversation(conv_id, app_id=app)))


@conversations_group.command("delete")
@click.argument("conv_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def delete_cmd(ctx, conv_id, app):
    console.print_json(json.dumps(ctx.obj["client"].delete_conversation(conv_id, app_id=app)))


@conversations_group.command("batch-delete")
@click.option("--names", required=True, help="Comma-separated conversation resource names.")
@click.option("--app", "-a", default=None)
@click.pass_context
def batch_delete_cmd(ctx, names, app):
    name_list = [n.strip() for n in names.split(",")]
    console.print_json(json.dumps(ctx.obj["client"].batch_delete_conversations(name_list, app_id=app)))
