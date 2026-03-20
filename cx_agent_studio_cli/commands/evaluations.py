"""Evaluations commands."""
from __future__ import annotations
import json
import click
from rich.console import Console

console = Console()


@click.group(name="evaluations")
def evaluations_group():
    """Manage app evaluations."""
    pass


@evaluations_group.command("list")
@click.option("--app", "-a", default=None)
@click.pass_context
def list_cmd(ctx, app):
    console.print_json(json.dumps(ctx.obj["client"].list_evaluations(app_id=app)))


@evaluations_group.command("get")
@click.argument("eval_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def get_cmd(ctx, eval_id, app):
    console.print_json(json.dumps(ctx.obj["client"].get_evaluation(eval_id, app_id=app)))


@evaluations_group.command("create")
@click.option("--body", required=True)
@click.option("--app", "-a", default=None)
@click.pass_context
def create_cmd(ctx, body, app):
    console.print_json(json.dumps(ctx.obj["client"].create_evaluation(json.loads(body), app_id=app)))


@evaluations_group.command("delete")
@click.argument("eval_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def delete_cmd(ctx, eval_id, app):
    console.print_json(json.dumps(ctx.obj["client"].delete_evaluation(eval_id, app_id=app)))


@evaluations_group.command("patch")
@click.argument("eval_id")
@click.option("--body", required=True)
@click.option("--update-mask", default=None)
@click.pass_context
def patch_cmd(ctx, eval_id, body, update_mask):
    console.print_json(json.dumps(ctx.obj["client"].patch_evaluation(eval_id, json.loads(body), update_mask=update_mask)))
