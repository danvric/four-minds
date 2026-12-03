"""Minimal client for OpenAI-compatible chat-completions endpoints."""

from __future__ import annotations

import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from four_minds.config import Settings


class ModelAPIError(RuntimeError):
    """Raised when the model endpoint cannot return a usable completion."""


class ChatCompletionsClient:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def complete(self, system_prompt: str, user_prompt: str) -> str:
        url = f"{self.settings.base_url}/chat/completions"
        payload = {
            "model": self.settings.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.4,
        }
        request = Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.settings.api_key}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            method="POST",
        )
        try:
            with urlopen(request, timeout=self.settings.timeout) as response:
                body = response.read().decode("utf-8")
        except HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")[:1500]
            raise ModelAPIError(f"Model API returned HTTP {exc.code}: {detail}") from exc
        except URLError as exc:
            raise ModelAPIError(f"Could not reach model API: {exc.reason}") from exc
        except TimeoutError as exc:
            raise ModelAPIError("The model API request timed out.") from exc

        try:
            data = json.loads(body)
            content = data["choices"][0]["message"]["content"]
        except (json.JSONDecodeError, KeyError, IndexError, TypeError) as exc:
            message = "The API response did not match the chat-completions format."
            raise ModelAPIError(message) from exc
        if not isinstance(content, str) or not content.strip():
            raise ModelAPIError("The model API returned an empty or unsupported message content.")
        return content.strip()
