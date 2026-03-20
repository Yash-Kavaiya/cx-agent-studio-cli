"""Agents commands."""
from __future__ import annotations
import json
import click
from rich.console import Console

console = Console()


@click.group(name="agents")
def agents_group():
    """Manage agents within an app."""
    pass


@agents_group.command("list")
@click.option("--app", "-a", default=None)
@click.pass_context
def list_cmd(ctx, app):
    result = ctx.obj["client"].list_agents(app_id=app)
    console.print_json(json.dumps(result))


@agents_group.command("get")
@click.argument("agent_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def get_cmd(ctx, agent_id, app):
    result = ctx.obj["client"].get_agent(agent_id, app_id=app)
    console.print_json(json.dumps(result))


@agents_group.command("create")
@click.option("--body", required=True)
@click.option("--app", "-a", default=None)
@click.pass_context
def create_cmd(ctx, body, app):
    result = ctx.obj["client"].create_agent(json.loads(body), app_id=app)
    console.print_json(json.dumps(result))


@agents_group.command("delete")
@click.argument("agent_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def delete_cmd(ctx, agent_id, app):
    result = ctx.obj["client"].delete_agent(agent_id, app_id=app)
    console.print_json(json.dumps(result))


@agents_group.command("patch")
@click.argument("agent_id")
@click.option("--body", required=True)
@click.option("--update-mask", default=None)
@click.option("--app", "-a", default=None)
@click.pass_context
def patch_cmd(ctx, agent_id, body, update_mask, app):
    result = ctx.obj["client"].patch_agent(agent_id, json.loads(body), update_mask=update_mask)
    console.print_json(json.dumps(result))
