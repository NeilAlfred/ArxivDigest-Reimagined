"""Apply optional local instructions without changing the public profile."""

import json
from pathlib import Path


def apply_profile(config: dict, path: Path) -> None:
    """Override the prompt and append custom fields without changing existing ones."""
    profile = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(profile.get("prompt"), str) or not profile["prompt"].strip():
        raise ValueError("A non-empty research prompt is required")
    fields_map = profile.get("fields", {})
    if not isinstance(fields_map, dict) or not all(
        name and isinstance(desc, str) and desc.strip() for name, desc in fields_map.items()
    ):
        raise ValueError("Expected a mapping of field names to descriptions")
    config["user_prompt"] = profile["prompt"]
    stage = config.setdefault("stage3", {})
    fields = stage.get("custom_fields") or []
    names = {f["name"] for f in fields}
    stage["custom_fields"] = fields + [
        {"name": name, "description": desc}
        for name, desc in fields_map.items()
        if name not in names
    ]
