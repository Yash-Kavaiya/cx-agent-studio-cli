"""Evaluation Runs commands."""
from __future__ import annotations
import json
import click
from rich.console import Console

console = Console()


@click.group(name="eval-runs")
def eval_runs_group():
    """View and manage evaluation runs."""
    pass


@eval_runs_group.command("list")
@click.option("--app", "-a", default=None)
@click.pass_context
def list_cmd(ctx, app):
    console.print_json(json.dumps(ctx.obj["client"].list_evaluation_runs(app_id=app)))


@eval_runs_group.command("get")
@click.argument("run_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def get_cmd(ctx, run_id, app):
    console.print_json(json.dumps(ctx.obj["client"].get_evaluation_run(run_id, app_id=app)))


@eval_runs_group.command("delete")
@click.argument("run_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def delete_cmd(ctx, run_id, app):
    console.print_json(json.dumps(ctx.obj["client"].delete_evaluation_run(run_id, app_id=app)))
