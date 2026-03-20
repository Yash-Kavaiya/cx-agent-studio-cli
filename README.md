# CX Agent Studio CLI (`cxas`)

A comprehensive command-line interface for the **Google Cloud CX Agent Studio** (Gemini Enterprise for Customer Experience) API. Covers all **18 resource types** and **78+ REST API endpoints** from the `v1beta` API surface.

```
   ______  __    ___                    __     _____ __            ___
  / ____/ / /   /   |  ____ ____  ____/ /_   / ___// /___  ______/ (_)___
 / /     / /   / /| | / __ `/ _ \/ __ / __/  \__ \/ __/ / / / __  / / __ \
/ /___  / /   / ___ |/ /_/ /  __/ / / / /_  ___/ / /_/ /_/ / /_/ / / /_/ /
\____/ /_/   /_/  |_|\__, /\___/_/ /_/\__/ /____/\__/\__,_/\__,_/_/\____/
                     /____/                                     CLI v0.1.0
```

## Features

- **Complete API Coverage**: All 78+ endpoints across 18 resource types
- **Interactive Chat**: Built-in REPL for conversing with your agent
- **Rich Output**: Colorized tables, panels, and tree views via Rich
- **JSON Input/Output**: Accept JSON from files (`@file.json`) or inline strings
- **Environment Variables**: Configure project/location/app via env vars
- **Google ADC Auth**: Uses Application Default Credentials seamlessly

## Installation

```bash
# From source
git clone https://github.com/Yash-Kavaiya/cx-agent-studio-cli.git
cd cx-agent-studio-cli
pip install -e .

# Or install directly
pip install .
```

### Prerequisites

- Python 3.9+
- Google Cloud credentials configured:
  ```bash
  gcloud auth application-default login
  ```
- The CES API enabled on your project:
  ```bash
  gcloud services enable ces.googleapis.com
  ```

## Quick Start

```bash
# Set your defaults
export CXAS_PROJECT=my-gcp-project
export CXAS_LOCATION=us
export CXAS_APP=my-app-id

# List apps
cxas apps list

# List agents in an app
cxas agents list

# Start interactive chat
cxas sessions chat

# See current config
cxas info

# See all API endpoints
cxas api-reference
```

## Configuration

| Environment Variable | Flag | Default | Description |
|---|---|---|---|
| `CXAS_PROJECT` | `--project / -p` | ADC project | Google Cloud project ID |
| `CXAS_LOCATION` | `--location / -l` | `us` | Google Cloud region |
| `CXAS_APP` | `--app / -a` | — | Default agent application ID |
| `GOOGLE_APPLICATION_CREDENTIALS` | — | — | Service account key path |

Flags override environment variables which override defaults.

## Command Reference

### Apps (`cxas apps`)

Manage agent applications — the top-level container for agents.

```bash
cxas apps list                                      # List all apps
cxas apps get <APP_ID>                              # Get app details
cxas apps create --display-name "My App"            # Create an app
cxas apps delete <APP_ID> --force                   # Delete an app
cxas apps update <APP_ID> --body @update.json       # Update an app
cxas apps export <APP_ID> -o backup.json            # Export app to file
cxas apps import --body @backup.json                # Import app from file
cxas apps execute-tool --tool <TOOL> --input-json '{"key":"val"}'
cxas apps retrieve-tool-schema --body '{"tool":"..."}'
cxas apps run-evaluation --body @eval-config.json
cxas apps import-evaluations --body @evals.json
cxas apps test-persona-voice --body '{"voice":"..."}'
```

### Agents (`cxas agents`)

Manage root agents and sub-agents.

```bash
cxas agents list                                    # List agents
cxas agents get <AGENT_ID>                          # Get agent details
cxas agents create --display-name "order_tracker" \
    --description "Tracks order status" \
    --instructions "You are an order tracking agent..."
cxas agents update <AGENT_ID> --body @agent.json
cxas agents delete <AGENT_ID> --force
```

### Tools (`cxas tools`)

Manage tools (Python code, OpenAPI, data store, MCP, etc.).

```bash
cxas tools list
cxas tools get <TOOL_ID>
cxas tools create --display-name "get_order" --body @tool-def.json
cxas tools update <TOOL_ID> --body @tool-update.json
cxas tools delete <TOOL_ID> --force
```

### Toolsets (`cxas toolsets`)

Manage dynamically managed tool groups.

```bash
cxas toolsets list
cxas toolsets get <TOOLSET_ID>
cxas toolsets create --display-name "crm_tools" --body @toolset.json
cxas toolsets update <TOOLSET_ID> --body @update.json
cxas toolsets delete <TOOLSET_ID> --force
cxas toolsets retrieve-tools <TOOLSET_ID>           # List tools in toolset
```

### Deployments (`cxas deployments`)

Manage deployment environments.

```bash
cxas deployments list
cxas deployments get <DEPLOYMENT_ID>
cxas deployments create --display-name "production" --body @deploy.json
cxas deployments update <DEPLOYMENT_ID> --body @update.json
cxas deployments delete <DEPLOYMENT_ID> --force
```

### Sessions (`cxas sessions`)

Runtime interactions with agents.

```bash
# Single turn
cxas sessions run --text "Track order #12345"

# With specific session ID
cxas sessions run --session-id my-session --text "Hello"

# Interactive chat REPL
cxas sessions chat
cxas sessions chat --session-id resume-session

# Generate a chat widget token
cxas sessions generate-chat-token --session-id <SESSION_ID>
```

### Conversations (`cxas conversations`)

View and manage conversation history.

```bash
cxas conversations list
cxas conversations get <CONVERSATION_ID>
cxas conversations delete <CONVERSATION_ID> --force
cxas conversations batch-delete --names "name1,name2" --force
cxas conversations generate-evaluation <CONVERSATION_ID>
```

### Versions (`cxas versions`)

App version snapshots.

```bash
cxas versions list
cxas versions get <VERSION_ID>
cxas versions create --display-name "v1.0-stable"
cxas versions restore <VERSION_ID> --force
cxas versions delete <VERSION_ID> --force
```

### Examples (`cxas examples`)

Few-shot examples for agent routing.

```bash
cxas examples list
cxas examples get <EXAMPLE_ID>
cxas examples create --display-name "order_tracking_example" --body @example.json
cxas examples update <EXAMPLE_ID> --body @update.json
cxas examples delete <EXAMPLE_ID> --force
```

### Guardrails (`cxas guardrails`)

Safety and compliance rules.

```bash
cxas guardrails list
cxas guardrails get <GUARDRAIL_ID>
cxas guardrails create --display-name "pii_filter" --body @guardrail.json
cxas guardrails update <GUARDRAIL_ID> --body @update.json
cxas guardrails delete <GUARDRAIL_ID> --force
```

### Changelogs (`cxas changelogs`)

View change history.

```bash
cxas changelogs list
cxas changelogs get <CHANGELOG_ID>
```

### Evaluations (`cxas evaluations`)

Manage evaluations and results.

```bash
cxas evaluations list
cxas evaluations get <EVAL_ID>
cxas evaluations create --display-name "regression_test" --body @eval.json
cxas evaluations update <EVAL_ID> --body @update.json
cxas evaluations delete <EVAL_ID> --force

# Results sub-commands
cxas evaluations results list <EVAL_ID>
cxas evaluations results get <EVAL_ID> <RESULT_ID>
cxas evaluations results delete <EVAL_ID> <RESULT_ID> --force
```

### Evaluation Datasets (`cxas eval-datasets`)

```bash
cxas eval-datasets list
cxas eval-datasets get <DATASET_ID>
cxas eval-datasets create --display-name "golden_set" --body @dataset.json
cxas eval-datasets update <DATASET_ID> --body @update.json
cxas eval-datasets delete <DATASET_ID> --force
```

### Evaluation Runs (`cxas eval-runs`)

```bash
cxas eval-runs list
cxas eval-runs get <RUN_ID>
cxas eval-runs delete <RUN_ID> --force
```

### Scheduled Evaluation Runs (`cxas scheduled-evals`)

```bash
cxas scheduled-evals list
cxas scheduled-evals get <RUN_ID>
cxas scheduled-evals create --display-name "nightly_eval" --body @schedule.json
cxas scheduled-evals update <RUN_ID> --body @update.json
cxas scheduled-evals delete <RUN_ID> --force
```

### Operations (`cxas operations`)

Manage long-running operations.

```bash
cxas operations list
cxas operations get <OPERATION_ID>
cxas operations cancel <OPERATION_ID>
cxas operations delete <OPERATION_ID> --force
cxas operations wait <OPERATION_ID> --timeout 600   # Poll until done
```

### Locations (`cxas locations`)

```bash
cxas locations list
cxas locations get
```

## JSON Input

All `--body` flags accept either inline JSON or file references:

```bash
# Inline JSON
cxas agents create --display-name "test" --body '{"description":"test agent"}'

# From file
cxas agents create --display-name "test" --body @agent-definition.json
```

## API Endpoint Coverage

| Resource | Endpoints | CLI Group |
|---|---|---|
| Locations | 2 | `cxas locations` |
| Apps | 12 | `cxas apps` |
| Agents | 5 | `cxas agents` |
| Tools | 5 | `cxas tools` |
| Toolsets | 6 | `cxas toolsets` |
| Deployments | 5 | `cxas deployments` |
| Sessions | 2 | `cxas sessions` |
| Conversations | 5 | `cxas conversations` |
| Versions | 5 | `cxas versions` |
| Examples | 5 | `cxas examples` |
| Guardrails | 5 | `cxas guardrails` |
| Changelogs | 2 | `cxas changelogs` |
| Evaluations | 5 | `cxas evaluations` |
| Evaluation Results | 3 | `cxas evaluations results` |
| Evaluation Datasets | 5 | `cxas eval-datasets` |
| Evaluation Runs | 3 | `cxas eval-runs` |
| Scheduled Eval Runs | 5 | `cxas scheduled-evals` |
| Operations | 4 | `cxas operations` |
| **Total** | **78+** | **17 command groups** |

## Architecture

```
cx-agent-studio-cli/
├── pyproject.toml                      # Package configuration
├── README.md                           # This file
└── cx_agent_studio_cli/
    ├── __init__.py                     # Package version
    ├── main.py                         # CLI entry point (click groups)
    ├── client.py                       # CES REST API client (78+ methods)
    ├── utils/
    │   ├── __init__.py
    │   └── output.py                   # Rich formatting utilities
    └── commands/
        ├── __init__.py
        ├── apps.py                     # Apps (12 endpoints)
        ├── agents.py                   # Agents (5 endpoints)
        ├── tools.py                    # Tools (5 endpoints)
        ├── toolsets.py                 # Toolsets (6 endpoints)
        ├── deployments.py              # Deployments (5 endpoints)
        ├── sessions.py                 # Sessions + interactive chat
        ├── conversations.py            # Conversations (5 endpoints)
        ├── versions.py                 # App versions (5 endpoints)
        ├── examples.py                 # Few-shot examples (5 endpoints)
        ├── guardrails.py               # Guardrails (5 endpoints)
        ├── changelogs.py               # Changelogs (2 endpoints)
        ├── evaluations.py              # Evaluations + results (8 endpoints)
        ├── eval_datasets.py            # Evaluation datasets (5 endpoints)
        ├── eval_runs.py                # Evaluation runs (3 endpoints)
        ├── scheduled_evals.py          # Scheduled eval runs (5 endpoints)
        ├── operations.py               # Long-running operations (4+1 endpoints)
        └── locations.py                # Locations (2 endpoints)
```

## API Reference

This CLI targets the **CES v1beta REST API**:
- Service: `https://ces.googleapis.com/v1beta`
- Discovery: `https://ces.googleapis.com/$discovery/rest?version=v1beta`
- Docs: [CX Agent Studio API Reference](https://docs.cloud.google.com/customer-engagement-ai/conversational-agents/ps/reference/rest/v1beta-overview)
- Package: `google.cloud.ces.v1beta`

## Contributing

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run lints
ruff check cx_agent_studio_cli/

# Run type checks
mypy cx_agent_studio_cli/
```

## License

Apache 2.0

## Author

**Yash Kavaiya** — [Easy AI Labs](https://github.com/Yash-Kavaiya)
