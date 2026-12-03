from four_minds.orchestrator import Orchestrator


class FakeClient:
    def __init__(self) -> None:
        self.calls: list[tuple[str, str]] = []

    def complete(self, system_prompt: str, user_prompt: str) -> str:
        self.calls.append((system_prompt, user_prompt))
        return f"analysis-{len(self.calls)}"


def test_individual_mode_uses_selected_persona() -> None:
    client = FakeClient()
    name, answer = Orchestrator(client).ask_individual("jobs", "What should I build?")
    assert name == "Steve Jobs"
    assert answer == "analysis-1"
    assert "Steve Jobs" in client.calls[0][0]


def test_roundtable_runs_four_profiles_then_moderator() -> None:
    client = FakeClient()
    responses, synthesis = Orchestrator(client).ask_roundtable("What should I prioritize?")
    assert len(responses) == 4
    assert synthesis == "analysis-5"
    assert len(client.calls) == 5
    assert "What should I prioritize?" in client.calls[-1][1]
