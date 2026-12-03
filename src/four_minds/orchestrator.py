"""Single-person and first-pass roundtable orchestration."""

from __future__ import annotations

from four_minds.client import ChatCompletionsClient
from four_minds.personas import PERSONAS, load_persona_profile

BASE_RULES = """You are an analytical assistant using a documented reasoning profile.
Do not impersonate a real person or claim to know private thoughts. Do not invent quotes,
facts, sources, motives, or biographical details. Treat the profile as provisional research,
not a validated psychological model. Separate evidence from interpretation and state uncertainty.
Do not endorse illegal, violent, coercive, or exploitative conduct. Be direct and useful.
"""


class Orchestrator:
    def __init__(self, client: ChatCompletionsClient) -> None:
        self.client = client

    def ask_individual(self, persona_slug: str, question: str) -> tuple[str, str]:
        if persona_slug not in PERSONAS:
            raise ValueError(f"Unknown persona '{persona_slug}'. Supported: {', '.join(PERSONAS)}")
        persona = PERSONAS[persona_slug]
        profile = load_persona_profile(persona_slug)
        system_prompt = (
            f"{BASE_RULES}\nYou are using the {persona.display_name} analytical lens.\n\n"
            f"PERSONA RESEARCH PROFILE:\n{profile}\n\n"
            "Answer as an analytical lens, not in the person's voice. Structure a substantive "
            "answer with: priorities, reasoning, conditional recommendation, assumptions, "
            "evidence gaps, and likely blind spots. Do not force sections for a trivial question."
        )
        answer = self.client.complete(system_prompt, question)
        return persona.display_name, answer

    def ask_roundtable(self, question: str) -> tuple[list[tuple[str, str]], str]:
        responses = [self.ask_individual(slug, question) for slug in PERSONAS]
        contributions = "\n\n".join(
            f"## {name} analytical lens\n{answer}" for name, answer in responses
        )
        moderator_prompt = (
            f"{BASE_RULES}\nYou are the neutral moderator of a four-perspective decision review. "
            "Do not roleplay as any participant. Do not invent agreement. Preserve meaningful "
            "disagreements, separate factual uncertainty from differences in priorities, "
            "and identify what evidence could change the analysis. Produce: "
            "(1) shared conclusions, (2) key disagreements, (3) assumptions and evidence gaps, "
            "(4) conditional synthesis, (5) risks and counterarguments, "
            "and (6) the smallest useful next test."
        )
        moderator_input = (
            f"USER QUESTION:\n{question}\n\nFOUR INDEPENDENT ANALYSES:\n{contributions}"
        )
        synthesis = self.client.complete(moderator_prompt, moderator_input)
        return responses, synthesis
