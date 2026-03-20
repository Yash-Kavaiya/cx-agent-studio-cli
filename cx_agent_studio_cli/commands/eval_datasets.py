"""Evaluation Datasets commands."""
from __future__ import annotations
import json
import click
from rich.console import Console

console = Console()


@click.group(name="eval-datasets")
def eval_datasets_group():
    """Manage evaluation datasets."""
    pass


@eval_datasets_group.command("list")
@click.option("--app", "-a", default=None)
@click.pass_context
def list_cmd(ctx, app):
    console.print_json(json.dumps(ctx.obj["client"].list_evaluation_datasets(app_id=app)))


@eval_datasets_group.command("get")
@click.argument("dataset_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def get_cmd(ctx, dataset_id, app):
    console.print_json(json.dumps(ctx.obj["client"].get_evaluation_dataset(dataset_id, app_id=app)))


@eval_datasets_group.command("create")
@click.option("--body", required=True)
@click.option("--app", "-a", default=None)
@click.pass_context
def create_cmd(ctx, body, app):
    console.print_json(json.dumps(ctx.obj["client"].create_evaluation_dataset(json.loads(body), app_id=app)))


@eval_datasets_group.command("delete")
@click.argument("dataset_id")
@click.option("--app", "-a", default=None)
@click.pass_context
def delete_cmd(ctx, dataset_id, app):
    console.print_json(json.dumps(ctx.obj["client"].delete_evaluation_dataset(dataset_id, app_id=app)))


@eval_datasets_group.command("patch")
@click.argument("dataset_id")
@click.option("--body", required=True)
@click.option("--update-mask", default=None)
@click.pass_context
def patch_cmd(ctx, dataset_id, body, update_mask):
    console.print_json(json.dumps(ctx.obj["client"].patch_evaluation_dataset(dataset_id, json.loads(body), update_mask=update_mask)))
