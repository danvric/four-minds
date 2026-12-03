"""Environment-based configuration for Four Minds."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


def _load_dotenv(path: Path) -> None:
    """Load a small .env subset without overriding existing environment variables."""
    if not path.is_file():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip("\"'")
        if key and key not in os.environ:
            os.environ[key] = value


@dataclass(frozen=True)
class Settings:
    api_key: str
    base_url: str = "https://api.openai.com/v1"
    model: str = "gpt-4.1-mini"
    timeout: int = 60

    @classmethod
    def from_env(cls, project_root: Path | None = None) -> "Settings":
        root = project_root or Path.cwd()
        _load_dotenv(root / ".env")
        api_key = os.getenv("FOUR_MINDS_API_KEY", "").strip()
        if not api_key:
            raise ValueError(
                "Missing FOUR_MINDS_API_KEY. Copy .env.example to .env and add your API key, "
                "or set the environment variable directly."
            )
        base_url = os.getenv("FOUR_MINDS_BASE_URL", cls.base_url).strip().rstrip("/")
        model = os.getenv("FOUR_MINDS_MODEL", cls.model).strip()
        timeout_raw = os.getenv("FOUR_MINDS_TIMEOUT", str(cls.timeout)).strip()
        try:
            timeout = int(timeout_raw)
        except ValueError as exc:
            raise ValueError("FOUR_MINDS_TIMEOUT must be a positive integer.") from exc
        if timeout <= 0:
            raise ValueError("FOUR_MINDS_TIMEOUT must be a positive integer.")
        if not base_url or not model:
            raise ValueError("FOUR_MINDS_BASE_URL and FOUR_MINDS_MODEL cannot be empty.")
        return cls(api_key=api_key, base_url=base_url, model=model, timeout=timeout)
