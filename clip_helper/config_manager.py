"""Config manager: load defaults from known defaults and YAML file.

The manager provides helper accessors and a generic dotted-key `get()`.
"""

from __future__ import annotations

import copy
from pathlib import Path
from typing import Any, Dict, Optional

import yaml

DEFAULTS: Dict[str, Any] = {
    "llm_server": {
        "host": "localhost",
        "port": 8080,
        "api_key": "instruct_api_key",
        "model_name": "unsloth/gemma-3-4b-it-GGUF:Q4_K_XL",
    },
    "input": {
        "video_dir": r"x",
    },
    "output": {
        "sample_image_dir": r"y",
        "video_dir": r"z",
    },
}


def _deep_update(original: Dict[str, Any], updates: Dict[str, Any]) -> Dict[str, Any]:
    """Recursively update a mapping with another mapping and return it.

    Values in `updates` override those in `original`.
    """
    for key, val in updates.items():
        if isinstance(val, dict) and isinstance(original.get(key), dict):
            original[key] = _deep_update(original.get(key, {}), val)
        else:
            original[key] = val
    return original


class ConfigManager:
    """Config manager class.

    Parameters
    - file_path: path to a YAML config that overrides defaults.
    """

    def __init__(self, file_path):
        self.file_path: Path = Path(file_path)
        self.settings: Dict[str, Any] = {}
        self._load_default_settings()
        self._load_from_file(self.file_path)

    def _load_default_settings(self) -> None:
        """Load built-in defaults (from DEFAULTS)."""
        self.settings = copy.deepcopy(DEFAULTS)

    def _load_from_file(self, path: Path) -> None:
        """Load YAML config from `path` and merge into settings."""
        with path.open("r", encoding="utf-8") as fh:
            data = yaml.safe_load(fh) or {}
        if not isinstance(data, dict):
            return
        _deep_update(self.settings, data)

    # Generic accessor
    def get(self, key: str) -> Any:
        """Get a value by dotted key, e.g. 'llm_server.host'.

        Raises KeyError if the key is not present (fail-fast semantics).
        """
        parts = key.split(".") if key else []
        cur: Any = self.settings
        for part in parts:
            if isinstance(cur, dict) and part in cur:
                cur = cur[part]
            else:
                raise KeyError(f"Config key '{key}' not found")
        return cur

    # LLM helpers
    def get_llm_host(self) -> str:
        return self.get("llm_server.host")

    def get_llm_port(self) -> int:
        return self.get("llm_server.port")

    def get_llm_api_key(self) -> str:
        return self.get("llm_server.api_key")

    def get_llm_model_name(self) -> str:
        return self.get("llm_server.model_name")

    # Input / output helpers
    def get_input_video_dir(self) -> str:
        return self.get("input.video_dir")

    def get_output_sample_image_dir(self) -> str:
        return self.get("output.sample_image_dir")

    def get_output_video_dir(self) -> str:
        return self.get("output.video_dir")
