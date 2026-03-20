"""Config loader for .cxas.yaml profiles."""
from __future__ import annotations
import os
from pathlib import Path
from typing import Any, Dict, Optional

try:
    import yaml
except ImportError:
    yaml = None


def load_config(profile: Optional[str] = None) -> Dict[str, Any]:
    """Load config from .cxas.yaml in cwd or home dir. Returns empty dict if not found."""
    if yaml is None:
        return {}

    search_paths = [
        Path.cwd() / ".cxas.yaml",
        Path.home() / ".cxas.yaml",
    ]

    for path in search_paths:
        if path.exists():
            try:
                with open(path) as f:
                    data = yaml.safe_load(f) or {}
                if profile and "profiles" in data:
                    return data.get("profiles", {}).get(profile, {})
                return {k: v for k, v in data.items() if k != "profiles"}
            except Exception:
                pass

    return {}
