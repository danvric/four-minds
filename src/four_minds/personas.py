"""Persona metadata and reference-file loading."""

from __future__ import annotations

from dataclasses import dataclass
from importlib.resources import files


@dataclass(frozen=True)
class Persona:
    slug: str
    display_name: str
    filename: str


PERSONAS: dict[str, Persona] = {
    "musk": Persona("musk", "Elon Musk", "elon-musk.md"),
    "jobs": Persona("jobs", "Steve Jobs", "steve-jobs.md"),
    "trump": Persona("trump", "Donald Trump", "donald-trump.md"),
    "fang-yuan": Persona("fang-yuan", "Fang Yuan", "fang-yuan.md"),
}


def load_persona_profile(slug: str) -> str:
    persona = PERSONAS.get(slug)
    if persona is None:
        supported = ", ".join(PERSONAS)
        raise ValueError(f"Unknown persona '{slug}'. Supported personas: {supported}.")
    profile_path = files("four_minds").joinpath("persona_data", persona.filename)
    try:
        return profile_path.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise FileNotFoundError(
            f"Packaged persona profile not found: {persona.filename}"
        ) from exc
