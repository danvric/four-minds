# Architecture

## Design principle

Keep three concerns separate: **portable instructions**, **research knowledge**, and **runtime orchestration**. This prevents a model provider or application framework from becoming the owner of the project's intellectual content.

## Layers

```text
User
  |
  v
Interface (CLI now; web UI later)
  |
  v
Orchestrator
  |---------------------|---------------------|
  v                     v                     v
Persona profiles     Moderator           User context
  |                     |                     |
  v                     v                     v
Research references + evidence register + evaluation cases
  |
  v
OpenAI-compatible model endpoint (replaceable)
```

## Portable Skill

`skills/four-minds/SKILL.md` is the Skill entry point. It defines activation conditions, evidence rules, persona routing, output format, and safety boundaries. The `references/` directory contains the persona profiles and research protocol. A compatible agent can use these files without running the Python CLI.

## Runtime

`src/four_minds/` provides a small command-line adapter:

- `config.py`: environment-based settings.
- `client.py`: minimal OpenAI-compatible chat-completions client using the Python standard library.
- `personas.py`: loads the packaged persona reference files.

The persona markdown is mirrored in `skills/four-minds/references/personas/` so the
portable Skill is self-contained. Keep both copies synchronized; a test checks this.
- `orchestrator.py`: single-person and first-pass roundtable execution.
- `cli.py`: command-line interface.

## Roundtable lifecycle (v0.1)

1. The user submits one question.
2. Each persona receives the same question independently.
3. Each response is returned to the moderator.
4. The moderator identifies agreements, disagreements, assumptions, risks, and a conditional synthesis.

This is not yet a full debate: agents do not critique one another or revise their positions in v0.1. A later version may add bounded cross-examination and a second response round.

## Model-provider boundary

The runtime targets the common `POST /chat/completions` request and response shape. It does not guarantee compatibility with every provider. Provider-specific authentication, tool calling, multimodal inputs, and structured outputs are out of scope for v0.1.

## Memory and privacy

There is no persistent user memory or conversation history in v0.1. Future memory must be explicit, inspectable, editable, and user-controlled. Do not silently turn user conversations into training data or persona evidence.
