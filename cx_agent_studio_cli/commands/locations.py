"""Locations commands."""
from __future__ import annotations
import json
import click
from rich.console import Console

console = Console()


@click.group(name="locations")
def locations_group():
    """View available locations."""
    pass


@locations_group.command("list")
@click.pass_context
def list_cmd(ctx):
    console.print_json(json.dumps(ctx.obj["client"].list_locations()))


@locations_group.command("get")
@click.pass_context
def get_cmd(ctx):
    console.print_json(json.dumps(ctx.obj["client"].get_location()))
