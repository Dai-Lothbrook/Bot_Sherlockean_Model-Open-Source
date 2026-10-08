from __future__ import annotations
import os
from pathlib import Path

_ALLOWED_SECRET_NAMES = ("ASKNEWS_API_KEY", "TAVILY_API_KEY")

def load_project_env(path: str | Path = ".env") -> bool:
    """Load only Room 4B provider keys from a local .env without returning/logging values."""
    env_path = Path(path)
    if not env_path.exists():
        return False
    for line in env_path.read_text(encoding="utf-8").splitlines():
        raw = line.strip()
        if not raw or raw.startswith("#") or "=" not in raw:
            continue
        name, value = raw.split("=", 1)
        name = name.strip()
        if name not in _ALLOWED_SECRET_NAMES:
            continue
        value = value.strip().strip('"').strip("'")
        if value:
            os.environ.setdefault(name, value)
    return True
