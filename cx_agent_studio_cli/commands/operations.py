"""Operations commands."""
from __future__ import annotations
import json
import click
from rich.console import Console

console = Console()


@click.group(name="operations")
def operations_group():
    """Manage long-running operations."""
    pass


@operations_group.command("list")
@click.pass_context
def list_cmd(ctx):
    console.print_json(json.dumps(ctx.obj["client"].list_operations()))


@operations_group.command("get")
@click.argument("operation_id")
@click.pass_context
def get_cmd(ctx, operation_id):
    console.print_json(json.dumps(ctx.obj["client"].get_operation(operation_id)))


@operations_group.command("cancel")
@click.argument("operation_id")
@click.pass_context
def cancel_cmd(ctx, operation_id):
    console.print_json(json.dumps(ctx.obj["client"].cancel_operation(operation_id)))


@operations_group.command("delete")
@click.argument("operation_id")
@click.pass_context
def delete_cmd(ctx, operation_id):
    console.print_json(json.dumps(ctx.obj["client"].delete_operation(operation_id)))
