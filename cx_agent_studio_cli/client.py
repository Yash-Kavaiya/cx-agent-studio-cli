"""
Core API Client for CX Agent Studio (Gemini Enterprise for Customer Experience).

Handles authentication, request building, and response parsing for the
CES REST API v1beta at https://ces.googleapis.com/v1beta/
"""

from __future__ import annotations

import json
import os
import sys
from typing import Any, Dict, List, Optional

import google.auth
import google.auth.transport.requests
import requests
from rich.console import Console

console = Console(stderr=True)

BASE_URL = "https://ces.googleapis.com/v1beta"
SCOPES = ["https://www.googleapis.com/auth/cloud-platform"]


class CESClient:
    """HTTP client for the CES (Customer Engagement Suite) REST API."""

    def __init__(
        self,
        project: Optional[str] = None,
        location: Optional[str] = None,
        app: Optional[str] = None,
    ):
        self.project = project or os.environ.get("CXAS_PROJECT") or os.environ.get("GCLOUD_PROJECT")
        self.location = location or os.environ.get("CXAS_LOCATION", "us")
        self.app = app or os.environ.get("CXAS_APP")
        self._credentials = None
        self._session = requests.Session()

    # ── Authentication ──────────────────────────────────────────────────

    def _get_credentials(self):
        """Get Google Cloud credentials using Application Default Credentials."""
        if self._credentials is None:
            try:
                self._credentials, default_project = google.auth.default(scopes=SCOPES)
                if not self.project and default_project:
                    self.project = default_project
            except google.auth.exceptions.DefaultCredentialsError:
                console.print(
                    "[red]Error:[/red] No Google Cloud credentials found.\n"
                    "Run: [bold]gcloud auth application-default login[/bold]"
                )
                sys.exit(1)
        # Refresh if expired
        if not self._credentials.valid:
            self._credentials.refresh(google.auth.transport.requests.Request())
        return self._credentials

    def _auth_headers(self) -> Dict[str, str]:
        creds = self._get_credentials()
        return {
            "Authorization": f"Bearer {creds.token}",
            "Content-Type": "application/json",
            "User-Agent": "cx-agent-studio-cli/0.1.0",
        }

    # ── Path Helpers ────────────────────────────────────────────────────

    def _location_path(self) -> str:
        return f"projects/{self.project}/locations/{self.location}"

    def _app_path(self, app_id: Optional[str] = None) -> str:
        aid = app_id or self.app
        if not aid:
            console.print("[red]Error:[/red] --app or CXAS_APP is required.")
            sys.exit(1)
        return f"{self._location_path()}/apps/{aid}"

    # ── HTTP Methods ────────────────────────────────────────────────────

    def _request(
        self,
        method: str,
        path: str,
        params: Optional[Dict] = None,
        body: Optional[Dict] = None,
    ) -> Dict[str, Any]:
        url = f"{BASE_URL}/{path}"
        headers = self._auth_headers()

        resp = self._session.request(
            method=method,
            url=url,
            headers=headers,
            params=params,
            json=body,
        )

        if resp.status_code == 204:
            return {}

        try:
            data = resp.json()
        except json.JSONDecodeError:
            data = {"raw": resp.text}

        if not resp.ok:
            error_msg = data.get("error", {}).get("message", resp.text)
            code = data.get("error", {}).get("code", resp.status_code)
            console.print(f"[red]API Error {code}:[/red] {error_msg}")
            sys.exit(1)

        return data

    def get(self, path: str, params: Optional[Dict] = None) -> Dict:
        return self._request("GET", path, params=params)

    def post(self, path: str, body: Optional[Dict] = None, params: Optional[Dict] = None) -> Dict:
        return self._request("POST", path, params=params, body=body)

    def patch(self, path: str, body: Dict, update_mask: Optional[str] = None) -> Dict:
        params = {"updateMask": update_mask} if update_mask else None
        return self._request("PATCH", path, params=params, body=body)

    def delete(self, path: str, params: Optional[Dict] = None) -> Dict:
        return self._request("DELETE", path, params=params)

    # ── High-Level Resource Methods ─────────────────────────────────────

    # == Locations ==
    def get_location(self) -> Dict:
        return self.get(self._location_path())

    def list_locations(self) -> Dict:
        return self.get(f"projects/{self.project}/locations")

    # == Apps ==
    def create_app(self, body: Dict) -> Dict:
        return self.post(f"{self._location_path()}/apps", body=body)

    def delete_app(self, app_id: str) -> Dict:
        return self.delete(f"{self._location_path()}/apps/{app_id}")

    def get_app(self, app_id: Optional[str] = None) -> Dict:
        return self.get(self._app_path(app_id))

    def list_apps(self, page_size: int = 50, page_token: str = "") -> Dict:
        params = {"pageSize": page_size}
        if page_token:
            params["pageToken"] = page_token
        return self.get(f"{self._location_path()}/apps", params=params)

    def patch_app(self, body: Dict, update_mask: Optional[str] = None) -> Dict:
        return self.patch(body["name"], body=body, update_mask=update_mask)

    def export_app(self, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}:exportApp")

    def import_app(self, body: Dict) -> Dict:
        return self.post(f"{self._location_path()}/apps:importApp", body=body)

    def execute_tool(self, body: Dict, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}:executeTool", body=body)

    def retrieve_tool_schema(self, body: Dict, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}:retrieveToolSchema", body=body)

    def run_evaluation(self, body: Dict, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}:runEvaluation", body=body)

    def import_evaluations(self, body: Dict, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}:importEvaluations", body=body)

    def test_persona_voice(self, body: Dict, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}:testPersonaVoice", body=body)

    # == Agents ==
    def create_agent(self, body: Dict, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}/agents", body=body)

    def delete_agent(self, agent_id: str, app_id: Optional[str] = None) -> Dict:
        return self.delete(f"{self._app_path(app_id)}/agents/{agent_id}")

    def get_agent(self, agent_id: str, app_id: Optional[str] = None) -> Dict:
        return self.get(f"{self._app_path(app_id)}/agents/{agent_id}")

    def list_agents(self, app_id: Optional[str] = None, page_size: int = 50) -> Dict:
        return self.get(f"{self._app_path(app_id)}/agents", params={"pageSize": page_size})

    def patch_agent(self, agent_id: str, body: Dict, update_mask: Optional[str] = None) -> Dict:
        path = f"{self._app_path()}/agents/{agent_id}"
        body["name"] = path
        return self.patch(path, body=body, update_mask=update_mask)

    # == Tools ==
    def create_tool(self, body: Dict, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}/tools", body=body)

    def delete_tool(self, tool_id: str, app_id: Optional[str] = None) -> Dict:
        return self.delete(f"{self._app_path(app_id)}/tools/{tool_id}")

    def get_tool(self, tool_id: str, app_id: Optional[str] = None) -> Dict:
        return self.get(f"{self._app_path(app_id)}/tools/{tool_id}")

    def list_tools(self, app_id: Optional[str] = None, page_size: int = 50) -> Dict:
        return self.get(f"{self._app_path(app_id)}/tools", params={"pageSize": page_size})

    def patch_tool(self, tool_id: str, body: Dict, update_mask: Optional[str] = None) -> Dict:
        path = f"{self._app_path()}/tools/{tool_id}"
        body["name"] = path
        return self.patch(path, body=body, update_mask=update_mask)

    # == Toolsets ==
    def create_toolset(self, body: Dict, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}/toolsets", body=body)

    def delete_toolset(self, toolset_id: str, app_id: Optional[str] = None) -> Dict:
        return self.delete(f"{self._app_path(app_id)}/toolsets/{toolset_id}")

    def get_toolset(self, toolset_id: str, app_id: Optional[str] = None) -> Dict:
        return self.get(f"{self._app_path(app_id)}/toolsets/{toolset_id}")

    def list_toolsets(self, app_id: Optional[str] = None, page_size: int = 50) -> Dict:
        return self.get(f"{self._app_path(app_id)}/toolsets", params={"pageSize": page_size})

    def patch_toolset(self, toolset_id: str, body: Dict, update_mask: Optional[str] = None) -> Dict:
        path = f"{self._app_path()}/toolsets/{toolset_id}"
        body["name"] = path
        return self.patch(path, body=body, update_mask=update_mask)

    def retrieve_toolset_tools(self, toolset_id: str, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}/toolsets/{toolset_id}:retrieveTools")

    # == Deployments ==
    def create_deployment(self, body: Dict, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}/deployments", body=body)

    def delete_deployment(self, deployment_id: str, app_id: Optional[str] = None) -> Dict:
        return self.delete(f"{self._app_path(app_id)}/deployments/{deployment_id}")

    def get_deployment(self, deployment_id: str, app_id: Optional[str] = None) -> Dict:
        return self.get(f"{self._app_path(app_id)}/deployments/{deployment_id}")

    def list_deployments(self, app_id: Optional[str] = None, page_size: int = 50) -> Dict:
        return self.get(f"{self._app_path(app_id)}/deployments", params={"pageSize": page_size})

    def patch_deployment(self, deployment_id: str, body: Dict, update_mask: Optional[str] = None) -> Dict:
        path = f"{self._app_path()}/deployments/{deployment_id}"
        body["name"] = path
        return self.patch(path, body=body, update_mask=update_mask)

    # == Conversations ==
    def get_conversation(self, conv_id: str, app_id: Optional[str] = None) -> Dict:
        return self.get(f"{self._app_path(app_id)}/conversations/{conv_id}")

    def list_conversations(self, app_id: Optional[str] = None, page_size: int = 50) -> Dict:
        return self.get(f"{self._app_path(app_id)}/conversations", params={"pageSize": page_size})

    def delete_conversation(self, conv_id: str, app_id: Optional[str] = None) -> Dict:
        return self.delete(f"{self._app_path(app_id)}/conversations/{conv_id}")

    def batch_delete_conversations(self, names: List[str], app_id: Optional[str] = None) -> Dict:
        return self.post(
            f"{self._app_path(app_id)}/conversations:batchDelete",
            body={"names": names},
        )

    def generate_evaluation_from_conversation(
        self, conv_id: str, app_id: Optional[str] = None
    ) -> Dict:
        return self.post(
            f"{self._app_path(app_id)}/conversations/{conv_id}:generateEvaluation"
        )

    # == Versions ==
    def create_version(self, body: Dict, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}/versions", body=body)

    def delete_version(self, version_id: str, app_id: Optional[str] = None) -> Dict:
        return self.delete(f"{self._app_path(app_id)}/versions/{version_id}")

    def get_version(self, version_id: str, app_id: Optional[str] = None) -> Dict:
        return self.get(f"{self._app_path(app_id)}/versions/{version_id}")

    def list_versions(self, app_id: Optional[str] = None, page_size: int = 50) -> Dict:
        return self.get(f"{self._app_path(app_id)}/versions", params={"pageSize": page_size})

    def restore_version(self, version_id: str, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}/versions/{version_id}:restore")

    # == Examples ==
    def create_example(self, body: Dict, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}/examples", body=body)

    def delete_example(self, example_id: str, app_id: Optional[str] = None) -> Dict:
        return self.delete(f"{self._app_path(app_id)}/examples/{example_id}")

    def get_example(self, example_id: str, app_id: Optional[str] = None) -> Dict:
        return self.get(f"{self._app_path(app_id)}/examples/{example_id}")

    def list_examples(self, app_id: Optional[str] = None, page_size: int = 50) -> Dict:
        return self.get(f"{self._app_path(app_id)}/examples", params={"pageSize": page_size})

    def patch_example(self, example_id: str, body: Dict, update_mask: Optional[str] = None) -> Dict:
        path = f"{self._app_path()}/examples/{example_id}"
        body["name"] = path
        return self.patch(path, body=body, update_mask=update_mask)

    # == Guardrails ==
    def create_guardrail(self, body: Dict, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}/guardrails", body=body)

    def delete_guardrail(self, guardrail_id: str, app_id: Optional[str] = None) -> Dict:
        return self.delete(f"{self._app_path(app_id)}/guardrails/{guardrail_id}")

    def get_guardrail(self, guardrail_id: str, app_id: Optional[str] = None) -> Dict:
        return self.get(f"{self._app_path(app_id)}/guardrails/{guardrail_id}")

    def list_guardrails(self, app_id: Optional[str] = None, page_size: int = 50) -> Dict:
        return self.get(f"{self._app_path(app_id)}/guardrails", params={"pageSize": page_size})

    def patch_guardrail(self, guardrail_id: str, body: Dict, update_mask: Optional[str] = None) -> Dict:
        path = f"{self._app_path()}/guardrails/{guardrail_id}"
        body["name"] = path
        return self.patch(path, body=body, update_mask=update_mask)

    # == Changelogs ==
    def get_changelog(self, changelog_id: str, app_id: Optional[str] = None) -> Dict:
        return self.get(f"{self._app_path(app_id)}/changelogs/{changelog_id}")

    def list_changelogs(self, app_id: Optional[str] = None, page_size: int = 50) -> Dict:
        return self.get(f"{self._app_path(app_id)}/changelogs", params={"pageSize": page_size})

    # == Sessions ==
    def run_session(self, session_id: str, body: Dict, app_id: Optional[str] = None) -> Dict:
        session_path = f"{self._app_path(app_id)}/sessions/{session_id}"
        body.setdefault("config", {})["session"] = session_path
        return self.post(f"{session_path}:runSession", body=body)

    def generate_chat_token(self, session_id: str, app_id: Optional[str] = None) -> Dict:
        return self.post(
            f"{self._app_path(app_id)}/sessions/{session_id}:generateChatToken"
        )

    # == Evaluations ==
    def create_evaluation(self, body: Dict, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}/evaluations", body=body)

    def delete_evaluation(self, eval_id: str, app_id: Optional[str] = None) -> Dict:
        return self.delete(f"{self._app_path(app_id)}/evaluations/{eval_id}")

    def get_evaluation(self, eval_id: str, app_id: Optional[str] = None) -> Dict:
        return self.get(f"{self._app_path(app_id)}/evaluations/{eval_id}")

    def list_evaluations(self, app_id: Optional[str] = None, page_size: int = 50) -> Dict:
        return self.get(f"{self._app_path(app_id)}/evaluations", params={"pageSize": page_size})

    def patch_evaluation(self, eval_id: str, body: Dict, update_mask: Optional[str] = None) -> Dict:
        path = f"{self._app_path()}/evaluations/{eval_id}"
        body["name"] = path
        return self.patch(path, body=body, update_mask=update_mask)

    # == Evaluation Results ==
    def get_evaluation_result(self, eval_id: str, result_id: str, app_id: Optional[str] = None) -> Dict:
        return self.get(f"{self._app_path(app_id)}/evaluations/{eval_id}/results/{result_id}")

    def list_evaluation_results(self, eval_id: str, app_id: Optional[str] = None, page_size: int = 50) -> Dict:
        return self.get(
            f"{self._app_path(app_id)}/evaluations/{eval_id}/results",
            params={"pageSize": page_size},
        )

    def delete_evaluation_result(self, eval_id: str, result_id: str, app_id: Optional[str] = None) -> Dict:
        return self.delete(f"{self._app_path(app_id)}/evaluations/{eval_id}/results/{result_id}")

    # == Evaluation Datasets ==
    def create_evaluation_dataset(self, body: Dict, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}/evaluationDatasets", body=body)

    def delete_evaluation_dataset(self, dataset_id: str, app_id: Optional[str] = None) -> Dict:
        return self.delete(f"{self._app_path(app_id)}/evaluationDatasets/{dataset_id}")

    def get_evaluation_dataset(self, dataset_id: str, app_id: Optional[str] = None) -> Dict:
        return self.get(f"{self._app_path(app_id)}/evaluationDatasets/{dataset_id}")

    def list_evaluation_datasets(self, app_id: Optional[str] = None, page_size: int = 50) -> Dict:
        return self.get(f"{self._app_path(app_id)}/evaluationDatasets", params={"pageSize": page_size})

    def patch_evaluation_dataset(self, dataset_id: str, body: Dict, update_mask: Optional[str] = None) -> Dict:
        path = f"{self._app_path()}/evaluationDatasets/{dataset_id}"
        body["name"] = path
        return self.patch(path, body=body, update_mask=update_mask)

    # == Evaluation Runs ==
    def get_evaluation_run(self, run_id: str, app_id: Optional[str] = None) -> Dict:
        return self.get(f"{self._app_path(app_id)}/evaluationRuns/{run_id}")

    def list_evaluation_runs(self, app_id: Optional[str] = None, page_size: int = 50) -> Dict:
        return self.get(f"{self._app_path(app_id)}/evaluationRuns", params={"pageSize": page_size})

    def delete_evaluation_run(self, run_id: str, app_id: Optional[str] = None) -> Dict:
        return self.delete(f"{self._app_path(app_id)}/evaluationRuns/{run_id}")

    # == Scheduled Evaluation Runs ==
    def create_scheduled_eval_run(self, body: Dict, app_id: Optional[str] = None) -> Dict:
        return self.post(f"{self._app_path(app_id)}/scheduledEvaluationRuns", body=body)

    def delete_scheduled_eval_run(self, run_id: str, app_id: Optional[str] = None) -> Dict:
        return self.delete(f"{self._app_path(app_id)}/scheduledEvaluationRuns/{run_id}")

    def get_scheduled_eval_run(self, run_id: str, app_id: Optional[str] = None) -> Dict:
        return self.get(f"{self._app_path(app_id)}/scheduledEvaluationRuns/{run_id}")

    def list_scheduled_eval_runs(self, app_id: Optional[str] = None, page_size: int = 50) -> Dict:
        return self.get(f"{self._app_path(app_id)}/scheduledEvaluationRuns", params={"pageSize": page_size})

    def patch_scheduled_eval_run(self, run_id: str, body: Dict, update_mask: Optional[str] = None) -> Dict:
        path = f"{self._app_path()}/scheduledEvaluationRuns/{run_id}"
        body["name"] = path
        return self.patch(path, body=body, update_mask=update_mask)

    # == Operations ==
    def get_operation(self, operation_id: str) -> Dict:
        return self.get(f"{self._location_path()}/operations/{operation_id}")

    def list_operations(self, page_size: int = 50) -> Dict:
        return self.get(f"{self._location_path()}/operations", params={"pageSize": page_size})

    def cancel_operation(self, operation_id: str) -> Dict:
        return self.post(f"{self._location_path()}/operations/{operation_id}:cancel")

    def delete_operation(self, operation_id: str) -> Dict:
        return self.delete(f"{self._location_path()}/operations/{operation_id}")
