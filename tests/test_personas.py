# isort: skip_file
from pathlib import Path

from four_minds.personas import PERSONAS, load_persona_profile


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_all_persona_profiles_exist_and_are_provisional() -> None:
    assert set(PERSONAS) == {"musk", "jobs", "trump", "fang-yuan"}
    for slug in PERSONAS:
        profile = load_persona_profile(slug)
        if slug == "fang-yuan":
            assert "初步原著核验" in profile
            assert "研究状态" in profile
        else:
            assert "Provisional" in profile
            assert "Research status" in profile


def test_skill_and_runtime_persona_copies_are_synchronized() -> None:
    for persona in PERSONAS.values():
        skill_copy = (
            PROJECT_ROOT
            / "skills"
            / "four-minds"
            / "references"
            / "personas"
            / persona.filename
        )
        assert skill_copy.read_text(encoding="utf-8") == load_persona_profile(persona.slug)


def test_unknown_persona_has_actionable_error() -> None:
    try:
        load_persona_profile("unknown")
    except ValueError as exc:
        assert "musk" in str(exc)
    else:
        raise AssertionError("Expected ValueError for unsupported persona")
