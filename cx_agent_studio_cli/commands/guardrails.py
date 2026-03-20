"""Guardrails commands."""
from __future__ import annotations
import json
import click
from rich.console import Console

console = Console()


@click.group(name="guardrails")
def guardrails_group():
    """Manage app guardrails."""
    pass


@guardrails_group.command("list")
@click.option("--app", "-a", default=None)
@click.pass_context
def list_cmd(ctx, app):
    console.print_json(json.dumps(ctx.obj["client"].list_guardrails(app_id=app)))


@guardrails_group.command("get")
@click.argument("guardrail_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def get_cmd(ctx, guardrail_id, app):
    console.print_json(json.dumps(ctx.obj["client"].get_guardrail(guardrail_id, app_id=app)))


@guardrails_group.command("create")
@click.option("--body", required=True)
@click.option("--app", "-a", default=None)
@click.pass_context
def create_cmd(ctx, body, app):
    console.print_json(json.dumps(ctx.obj["client"].create_guardrail(json.loads(body), app_id=app)))


@guardrails_group.command("delete")
@click.argument("guardrail_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def delete_cmd(ctx, guardrail_id, app):
    console.print_json(json.dumps(ctx.obj["client"].delete_guardrail(guardrail_id, app_id=app)))


@guardrails_group.command("patch")
@click.argument("guardrail_id")
@click.option("--body", required=True)
@click.option("--update-mask", default=None)
@click.pass_context
def patch_cmd(ctx, guardrail_id, body, update_mask):
    console.print_json(json.dumps(ctx.obj["client"].patch_guardrail(guardrail_id, json.loads(body), update_mask=update_mask)))
