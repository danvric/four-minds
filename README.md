# Four Minds

> A research-grounded, multi-perspective AI advisory system built around four distinct reasoning profiles.

[![CI](https://github.com/danvric/four-minds/actions/workflows/ci.yml/badge.svg)](https://github.com/danvric/four-minds/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Status: early scaffold / experimental.** The repository contains a portable Agent Skill, research templates, and a small CLI runtime. The four persona profiles are initial research hypotheses, not completed or validated reconstructions.

## What it is

Four Minds explores how an AI system can analyze a question through four separately documented reasoning profiles:

- **Elon Musk** — a research profile focused on first-principles analysis, engineering constraints, and scaling systems.
- **Steve Jobs** — a research profile focused on product judgment, focus, simplicity, and end-to-end experience.
- **Donald Trump** — a research profile focused on negotiation, leverage, framing, and competitive positioning.
- **Fang Yuan** — a fictional-character profile based on the canon of *Reverend Insanity* (蛊真人), focused on instrumental reasoning, patience, adaptation, and survival under constraints.

These profiles are analytical models, not claims to reproduce private thoughts or to speak for the people represented. The system must distinguish documented evidence, interpretation, and speculation.

## Is it a Skill or an application?

**Both, with a clear separation of responsibilities.**

1. `skills/four-minds/` is the portable [Agent Skills](https://agentskills.io/specification) package. Its `SKILL.md` is the entry point; persona research files are loaded as references when needed.
2. `src/four_minds/` is an optional Python runtime that makes the same profiles usable through an OpenAI-compatible chat-completions API.
3. The runtime can later grow into a web app, persistent memory, source retrieval, and structured multi-agent debate without changing the portable Skill's core knowledge format.

## Current capabilities

- Individual analysis with one selected persona.
- Roundtable analysis: four independent responses followed by a moderator synthesis.
- Provider configuration through environment variables.
- No database, telemetry, conversation logging, or persistent memory in this initial version.

The first roundtable implementation is intentionally sequential and simple. It does **not** yet implement multi-round cross-examination.

## Quick start

### Requirements

- Python 3.10 or newer.
- An API key for an OpenAI-compatible chat-completions endpoint.
- Network access to that endpoint.

### Install

```bash
git clone https://github.com/danvric/four-minds.git
cd four-minds
python -m venv .venv
```

Activate the virtual environment:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
source .venv/bin/activate
```

Install the project:

```bash
python -m pip install -e ".[dev]"
```

### Configure

Copy `.env.example` to `.env` and set your provider details. The application reads these variables:

| Variable | Required | Default | Description |
|---|---:|---|---|
| `FOUR_MINDS_API_KEY` | Yes | — | Secret API key. Keep it out of Git. |
| `FOUR_MINDS_BASE_URL` | No | `https://api.openai.com/v1` | API base URL. |
| `FOUR_MINDS_MODEL` | No | `gpt-4.1-mini` | Model identifier available from your provider. |
| `FOUR_MINDS_TIMEOUT` | No | `60` | Request timeout in seconds. |

The API client uses the OpenAI-compatible `POST /chat/completions` format. A provider may require a different base URL or model name.

The initial runner does not store prompts or responses. Your prompts are still sent to the model provider you configure; review that provider's data policy before sending sensitive information.

### Ask one persona

```bash
four-minds ask --mode individual --persona musk --question "How should I evaluate a technical startup idea?"
```

Supported persona IDs: `musk`, `jobs`, `trump`, `fang-yuan`.

### Start a roundtable

```bash
four-minds ask --mode roundtable --question "Should a university student prioritize research, product-building, or internships?"
```

The roundtable asks each profile to reason independently, then asks a moderator to synthesize agreements, disagreements, assumptions, and risks. It does not claim that any real person would literally give the generated answer.

## Use the portable Skill

The portable Skill lives at:

```text
skills/four-minds/SKILL.md
```

Copy the entire `skills/four-minds/` directory into a Skill directory recognized by the target AI agent. The Skill format is open and portable, but exact installation paths and automatic discovery depend on the host agent. See the [Agent Skills specification](https://agentskills.io/specification).

## Research quality and limitations

The repository deliberately starts with **provisional profiles**. Before treating a profile as useful, contributors should:

1. Collect primary or otherwise traceable sources.
2. Record source metadata and exact claims in `sources/`.
3. Separate observed behavior from interpretation and speculation.
4. Include counterexamples and failed decisions.
5. Evaluate the profile against historical cases and unseen questions.

Fang Yuan is fictional. His profile must be grounded in the novel's canon and must not be presented as evidence about real-world human psychology. Copyrighted source text should not be copied wholesale into this repository; store bibliographic metadata, short necessary quotations where lawful, and original analysis instead.

## Development

```bash
ruff check .
pytest
```

See [CONTRIBUTING.md](CONTRIBUTING.md), [docs/RESEARCH_PROTOCOL.md](docs/RESEARCH_PROTOCOL.md), and [docs/EVALUATION.md](docs/EVALUATION.md).

## Roadmap

- [x] Establish repository structure and Skill entry point.
- [x] Build a provider-agnostic CLI scaffold.
- [x] Add individual and first-pass roundtable modes.
- [ ] Research and source-audit all four profiles.
- [ ] Add evidence-linked retrieval and claim-level provenance.
- [ ] Add multi-round cross-examination with disagreement tracking.
- [ ] Add user-controlled long-term memory.
- [ ] Add a web interface and exportable decision records.

## Disclaimer

Four Minds is an independent research and software project. It is not affiliated with, endorsed by, or authorized by the people, estates, companies, or rights holders referenced in the project. Outputs are AI-generated analyses and may be inaccurate. They are not professional legal, medical, financial, or investment advice.
