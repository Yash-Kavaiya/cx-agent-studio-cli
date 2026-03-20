"""
CX Agent Studio CLI — Main Entry Point

Full CLI for the Gemini Enterprise for Customer Experience API (CES v1beta).
Covers all 18 resource types and 78+ API endpoints.

Usage:
    cxas [OPTIONS] COMMAND [ARGS]...

Environment Variables:
    CXAS_PROJECT   — Google Cloud project ID
    CXAS_LOCATION  — Region (default: us)
    CXAS_APP       — Default app ID
    GOOGLE_APPLICATION_CREDENTIALS — Service account key path
"""

from __future__ import annotations

import click

from cx_agent_studio_cli import __version__
from cx_agent_studio_cli.client import CESClient
from cx_agent_studio_cli.commands.agents import agents_group

# Import all command groups
from cx_agent_studio_cli.commands.apps import apps_group
from cx_agent_studio_cli.commands.changelogs import changelogs_group
from cx_agent_studio_cli.commands.config import config_group
from cx_agent_studio_cli.commands.conversations import conversations_group
from cx_agent_studio_cli.commands.deployments import deployments_group
from cx_agent_studio_cli.commands.eval_datasets import eval_datasets_group
from cx_agent_studio_cli.commands.eval_runs import eval_runs_group
from cx_agent_studio_cli.commands.evaluations import evaluations_group
from cx_agent_studio_cli.commands.examples import examples_group
from cx_agent_studio_cli.commands.guardrails import guardrails_group
from cx_agent_studio_cli.commands.locations import locations_group
from cx_agent_studio_cli.commands.operations import operations_group
from cx_agent_studio_cli.commands.scheduled_evals import scheduled_evals_group
from cx_agent_studio_cli.commands.sessions import sessions_group
from cx_agent_studio_cli.commands.tools import tools_group
from cx_agent_studio_cli.commands.toolsets import toolsets_group
from cx_agent_studio_cli.commands.versions import versions_group
from cx_agent_studio_cli.utils.config import load_config

BANNER = r"""
   ______  __    ___                    __     _____ __            ___
  / ____/ / /   /   |  ____ ____  ____/ /_   / ___// /___  ______/ (_)___
 / /     / /   / /| | / __ `/ _ \/ __ / __/  \__ \/ __/ / / / __  / / __ \
/ /___  / /   / ___ |/ /_/ /  __/ / / / /_  ___/ / /_/ /_/ / /_/ / / /_/ /
\____/ /_/   /_/  |_|\__, /\___/_/ /_/\__/ /____/\__/\__,_/\__,_/_/\____/
                     /____/                                CLI v{version}
"""


@click.group()
@click.option(
    "--project", "-p",
    envvar="CXAS_PROJECT",
    help="Google Cloud project ID. [env: CXAS_PROJECT]",
)
@click.option(
    "--location", "-l",
    envvar="CXAS_LOCATION",
    default="us",
    show_default=True,
    help="Google Cloud region. [env: CXAS_LOCATION]",
)
@click.option(
    "--app", "-a",
    envvar="CXAS_APP",
    default=None,
    help="Default agent application ID. [env: CXAS_APP]",
)
@click.option("--verbose", "-v", is_flag=True, help="Enable verbose output.")
@click.option(
    "--profile",
    envvar="CXAS_PROFILE",
    default=None,
    help="Config profile name from .cxas.yaml. [env: CXAS_PROFILE]",
)
@click.version_option(version=__version__, prog_name="cxas")
@click.pass_context
def cli(ctx, project, location, app, verbose, profile):
    """CX Agent Studio CLI — Manage Google Cloud CX Agent Studio resources.

    Full CLI for the Gemini Enterprise for Customer Experience API.
    Covers apps, agents, tools, toolsets, deployments, sessions, evaluations,
    guardrails, examples, versions, conversations, changelogs, and operations.

    \b
    Quick Start:
      export CXAS_PROJECT=my-project
      export CXAS_LOCATION=us
      export CXAS_APP=my-app-id
      cxas apps list
      cxas agents list
      cxas sessions chat

    \b
    Configuration:
      cxas config init          # Create .cxas.yaml
      cxas config show          # Show resolved config
      cxas --profile prod apps list  # Use named profile

    \b
    Authentication:
      Uses Google Application Default Credentials.
      Run: gcloud auth application-default login
    """
    ctx.ensure_object(dict)
    ctx.obj["verbose"] = verbose

    # Load config file settings (lowest priority)
    file_config = load_config(profile=profile)

    # Resolve with priority: CLI flags > env vars > config file > defaults
    resolved_project = project or file_config.get("project")
    resolved_location = location if location != "us" else (file_config.get("location") or "us")
    resolved_app = app or file_config.get("app")

    ctx.obj["client"] = CESClient(
        project=resolved_project,
        location=resolved_location,
        app=resolved_app,
    )


@cli.command("info")
@click.pass_context
def info_cmd(ctx):
    """Show current configuration and connection info."""
    from rich.console import Console
    from rich.table import Table

    console = Console()
    console.print(BANNER.format(version=__version__))

    client = ctx.obj["client"]
    table = Table(title="Current Configuration", show_header=False)
    table.add_column("Key", style="cyan")
    table.add_column("Value", style="green")

    table.add_row("Project", client.project or "[red]not set[/red]")
    table.add_row("Location", client.location)
    table.add_row("App", client.app or "[dim]not set[/dim]")
    table.add_row("API Base", "https://ces.googleapis.com/v1beta")
    table.add_row("Auth", "Application Default Credentials")

    console.print(table)


@cli.command("api-reference")
def api_reference():
    """Show all available API resources and endpoints."""
    from rich.console import Console
    from rich.table import Table

    console = Console()
    console.print("\n[bold]CX Agent Studio API — v1beta Endpoints[/bold]\n")

    resources = [
        ("locations", "get, list", "projects.locations"),
        (
            "apps",
            "create, delete, get, list, patch, export, import, executeTool, "
            "retrieveToolSchema, runEvaluation, importEvaluations, testPersonaVoice",
            "projects.locations.apps",
        ),
        ("agents", "create, delete, get, list, patch", "projects.locations.apps.agents"),
        ("tools", "create, delete, get, list, patch", "projects.locations.apps.tools"),
        ("toolsets", "create, delete, get, list, patch, retrieveTools", "projects.locations.apps.toolsets"),
        ("deployments", "create, delete, get, list, patch", "projects.locations.apps.deployments"),
        ("sessions", "runSession, generateChatToken", "projects.locations.apps.sessions"),
        (
            "conversations",
            "get, list, delete, batchDelete, generateEvaluation",
            "projects.locations.apps.conversations",
        ),
        ("versions", "create, delete, get, list, restore", "projects.locations.apps.versions"),
        ("examples", "create, delete, get, list, patch", "projects.locations.apps.examples"),
        ("guardrails", "create, delete, get, list, patch", "projects.locations.apps.guardrails"),
        ("changelogs", "get, list", "projects.locations.apps.changelogs"),
        ("evaluations", "create, delete, get, list, patch", "projects.locations.apps.evaluations"),
        ("evaluation results", "get, list, delete", "projects.locations.apps.evaluations.results"),
        ("eval-datasets", "create, delete, get, list, patch", "projects.locations.apps.evaluationDatasets"),
        ("eval-runs", "get, list, delete", "projects.locations.apps.evaluationRuns"),
        ("scheduled-evals", "create, delete, get, list, patch", "projects.locations.apps.scheduledEvaluationRuns"),
        ("operations", "get, list, cancel, delete", "projects.locations.operations"),
    ]

    table = Table(show_lines=True)
    table.add_column("CLI Group", style="cyan bold", width=22)
    table.add_column("Methods", style="green", width=55)
    table.add_column("REST Resource", style="dim", width=50)

    for name, methods, resource in resources:
        table.add_row(name, methods, resource)

    console.print(table)
    console.print("\n[dim]Total: 18 resource types, 78+ endpoints[/dim]\n")


# ── Register all command groups ─────────────────────────────────────────

cli.add_command(apps_group)
cli.add_command(agents_group)
cli.add_command(tools_group)
cli.add_command(toolsets_group)
cli.add_command(deployments_group)
cli.add_command(conversations_group)
cli.add_command(versions_group)
cli.add_command(sessions_group)
cli.add_command(examples_group)
cli.add_command(guardrails_group)
cli.add_command(changelogs_group)
cli.add_command(evaluations_group)
cli.add_command(eval_datasets_group)
cli.add_command(eval_runs_group)
cli.add_command(scheduled_evals_group)
cli.add_command(operations_group)
cli.add_command(locations_group)
cli.add_command(config_group)


if __name__ == "__main__":
    cli()
