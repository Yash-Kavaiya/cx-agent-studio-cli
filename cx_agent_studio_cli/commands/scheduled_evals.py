"""Scheduled Evaluation Runs commands."""
from __future__ import annotations
import json
import click
from rich.console import Console

console = Console()


@click.group(name="scheduled-evals")
def scheduled_evals_group():
    """Manage scheduled evaluation runs."""
    pass


@scheduled_evals_group.command("list")
@click.option("--app", "-a", default=None)
@click.pass_context
def list_cmd(ctx, app):
    console.print_json(json.dumps(ctx.obj["client"].list_scheduled_eval_runs(app_id=app)))


@scheduled_evals_group.command("get")
@click.argument("run_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def get_cmd(ctx, run_id, app):
    console.print_json(json.dumps(ctx.obj["client"].get_scheduled_eval_run(run_id, app_id=app)))


@scheduled_evals_group.command("create")
@click.option("--body", required=True)
@click.option("--app", "-a", default=None)
@click.pass_context
def create_cmd(ctx, body, app):
    console.print_json(json.dumps(ctx.obj["client"].create_scheduled_eval_run(json.loads(body), app_id=app)))


@scheduled_evals_group.command("delete")
@click.argument("run_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def delete_cmd(ctx, run_id, app):
    console.print_json(json.dumps(ctx.obj["client"].delete_scheduled_eval_run(run_id, app_id=app)))


@scheduled_evals_group.command("patch")
@click.argument("run_id")
@click.option("--body", required=True)
@click.option("--update-mask", default=None)
@click.pass_context
def patch_cmd(ctx, run_id, body, update_mask):
    console.print_json(json.dumps(ctx.obj["client"].patch_scheduled_eval_run(run_id, json.loads(body), update_mask=update_mask)))
