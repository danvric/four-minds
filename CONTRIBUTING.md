# Contributing

Thank you for considering a contribution to Four Minds. The project prioritizes traceable research, careful reasoning, and maintainable software over persona theatrics.

## Before opening an issue

- Search existing issues and discussions for duplicates.
- For research changes, identify the person or character, the claim being made, and the supporting source.
- Do not submit private, leaked, hacked, or otherwise improperly obtained material.

## Development setup

```bash
python -m venv .venv
python -m pip install -e ".[dev]"
ruff check .
pytest
```

## Research contribution requirements

Every substantive profile change should:

1. Link to a traceable source in the relevant `sources.md` file.
2. Identify the source type and publication or recording date where available.
3. Separate direct evidence from interpretation.
4. Include counterevidence when it materially changes the interpretation.
5. Avoid presenting a generated inference as a quotation or documented fact.
6. Respect copyright, privacy, and applicable terms of access.

Use the evidence labels defined in [docs/RESEARCH_PROTOCOL.md](docs/RESEARCH_PROTOCOL.md).

## Code contribution requirements

- Keep the runtime dependency-light unless a dependency clearly improves reliability.
- Add or update tests for behavior changes.
- Never commit API keys, personal data, private conversation logs, or `.env` files.
- Keep public interfaces documented and errors actionable.
- Run `ruff check .` and `pytest` before submitting.

## Pull requests

Use a focused title and explain the motivation, implementation, tests, and any trade-offs. Research and code changes should preferably be submitted separately.
