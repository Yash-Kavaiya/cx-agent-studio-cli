# Contributing to CX Agent Studio CLI

Thank you for your interest in contributing! This guide will help you get started.

## Development Setup

```bash
# Clone the repository
git clone https://github.com/Yash-Kavaiya/cx-agent-studio-cli.git
cd cx-agent-studio-cli

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\activate   # Windows

# Install in dev mode
make dev
# or: pip install -e ".[dev]"
```

## Running Tests

```bash
# All tests
make test

# With coverage report
make test-cov

# Specific test file
pytest tests/test_client.py -v

# Specific test class
pytest tests/test_commands.py::TestAppsCommands -v
```

## Code Quality

```bash
# Lint
make lint

# Auto-format
make format

# Type check
make typecheck
```

## Project Structure

```
cx_agent_studio_cli/
├── main.py              # CLI entry point — registers all command groups
├── client.py            # CES REST API client — one method per endpoint
├── utils/
│   ├── output.py        # Rich formatting (tables, panels, JSON)
│   └── config.py        # .cxas.yaml file loading
└── commands/
    ├── apps.py          # Each file = one resource type's commands
    ├── agents.py
    ├── tools.py
    └── ...
```

## Adding a New Command

### 1. Add the API method to `client.py`

```python
# In CESClient class
def frobnicate_widget(self, widget_id: str, app_id: Optional[str] = None) -> Dict:
    return self.post(f"{self._app_path(app_id)}/widgets/{widget_id}:frobnicate")
```

### 2. Create the command in `commands/`

```python
# commands/widgets.py
import click
from cx_agent_studio_cli.utils.output import output_resource, success

@click.group("widgets")
def widgets_group():
    """Manage widgets."""
    pass

@widgets_group.command("frobnicate")
@click.argument("widget_id")
@click.pass_context
def frobnicate_widget(ctx, widget_id):
    """Frobnicate a widget."""
    client = ctx.obj["client"]
    data = client.frobnicate_widget(widget_id)
    success(f"Widget '{widget_id}' frobnicated.")
    output_resource(data, title="Frobnicated Widget")
```

### 3. Register in `main.py`

```python
from cx_agent_studio_cli.commands.widgets import widgets_group
# ...
cli.add_command(widgets_group)
```

### 4. Add tests

```python
# tests/test_commands.py
class TestWidgetsCommands:
    @patch("cx_agent_studio_cli.client.requests.Session.request")
    @patch("cx_agent_studio_cli.client.google.auth.default")
    def test_frobnicate(self, mock_auth, mock_request, runner, cli_env):
        mock_auth.return_value = (MagicMock(valid=True, token="t"), "p")
        mock_request.return_value = _mock_response({"status": "frobnicated"})
        result = runner.invoke(cli, ["widgets", "frobnicate", "w1"], env=cli_env)
        assert result.exit_code == 0
```

## Conventions

- **Client methods**: named `verb_resource` (e.g., `create_agent`, `list_tools`)
- **CLI commands**: named `verb` under the resource group (e.g., `cxas agents create`)
- **JSON input**: always support both inline JSON and `@file.json` via `load_json_arg()`
- **Destructive operations**: require `--force` flag or interactive confirmation
- **Output**: use `output_resource()` for single items, `output_list()` for collections

## API Documentation

The full v1beta API reference lives at:
- REST: https://docs.cloud.google.com/customer-engagement-ai/conversational-agents/ps/reference/rest/v1beta-overview
- RPC: https://docs.cloud.google.com/customer-engagement-ai/conversational-agents/ps/reference/rpc/google.cloud.ces.v1beta

## Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-thing`)
3. Write code + tests
4. Run `make lint test` and ensure everything passes
5. Open a PR against `main`

## License

By contributing, you agree that your contributions will be licensed under the Apache 2.0 License.
