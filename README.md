# Four Minds

> A research-grounded, multi-perspective AI advisory Skill and optional Python runtime.

**Status:** Experimental. Persona profiles are research models, not impersonations or claims about private thoughts.

## Four perspectives

- **Elon Musk** — first-principles analysis, engineering constraints, and scaling systems.
- **Steve Jobs** — product judgment, focus, simplicity, and end-to-end experience.
- **Donald Trump** — negotiation, leverage, framing, and competitive positioning.
- **Fang Yuan** — a fictional-character profile grounded in the Chinese canon of *Reverend Insanity* (蛊真人).

## Skill and runtime

- `skills/four-minds/` is the portable Agent Skill. Its `SKILL.md` is the entry point; references are loaded as needed.
- `src/four_minds/` is an optional Python runtime for individual analysis and first-pass roundtables.
- `tools/fang_yuan_corpus.py` is a local-only EPUB indexer for chapter-grounded research.

## Fang Yuan: canon source and privacy

The Fang Yuan research model is frozen as **v1.0.0**. Its core basis is the first four volumes, covering 1,021 story chapters and the user's chosen focus on the Immortal Zombie arc and earlier material. The profile is a fictional-character analytical lens, not an impersonation or claim to reproduce a real mind.

Two user-supplied snapshots were cross-checked:
- FANG-CANON-001: Chinese EPUB.
- FANG-CANON-002: Chinese TXT.

The fifth volume was subsequently reviewed in sequence through chapter 656. This material is documented as post-freeze supplementary self-evaluation only; it was not used to rewrite v1.0.0 and is not an independent blind test. Chapters 657–951 of Volume V (excluding two no-update placeholders) and Volume VI chapters 1–368 are reserved for later holdout tests.

The full six-volume structure contains 2,334 story-bearing chapter sections and seven title-only no-update placeholders. The TXT omits the no-update placeholders at Volume IV chapter 211 and Volume V chapters 211, 411, 511, 611, 677, and 811. The EPUB's final XHTML file contains both Volume VI chapters 367 and 368, so XHTML-file count is not the same as chapter count. The source alignment and volume mapping are documented in `research/fang-yuan/SOURCE_ALIGNMENT.md` and `research/fang-yuan/TXT_AUDIT.md`. The two files have not been exhaustively compared word-for-word.

The public repository stores metadata, chapter references, and original analytical summaries only. **Do not commit the EPUB, TXT, extracted chapter files, full-text indexes, or the generated SQLite database.** The local corpus tool stores full chapter text in `data/private/fang-yuan.sqlite3`, which is ignored by Git.

Build and search the local index:

```bash
python tools/fang_yuan_corpus.py audit path/to/reverend-insanity.epub
python tools/fang_yuan_corpus.py build path/to/reverend-insanity.epub
python tools/fang_yuan_corpus.py search "春秋蝉 重生"
python tools/fang_yuan_corpus.py chapter 973
```

Search terms separated by spaces are combined with AND. Matches are literal substrings; inspect the full surrounding chapter before drawing conclusions.

See:
- `sources/fang-yuan-sources.md`
- `research/fang-yuan/EPUB_AUDIT.md`
- `research/fang-yuan/TXT_AUDIT.md`
- `research/fang-yuan/SOURCE_ALIGNMENT.md`
- `research/fang-yuan/PROFILE_V1_FREEZE.md`
- `research/fang-yuan/VOLUME_I_COVERAGE.md`
- `research/fang-yuan/VOLUME_I_RESEARCH_REPORT.md`
- `research/fang-yuan/VOLUME_I_DECISION_CASES.md`
- `research/fang-yuan/VOLUME_II_COVERAGE.md`
- `research/fang-yuan/VOLUME_II_RESEARCH_REPORT.md`
- `research/fang-yuan/VOLUME_II_DECISION_CASES.md`
- `research/fang-yuan/VOLUME_III_COVERAGE.md`
- `research/fang-yuan/VOLUME_III_RESEARCH_REPORT.md`
- `research/fang-yuan/VOLUME_III_DECISION_CASES.md`
- `research/fang-yuan/VOLUME_III_HOLDOUT_PLAN.md`
- `research/fang-yuan/VOLUME_III_HOLDOUT_LOG.md`
- `research/fang-yuan/VOLUME_IV_COVERAGE.md`
- `research/fang-yuan/VOLUME_IV_RESEARCH_REPORT.md`
- `research/fang-yuan/VOLUME_IV_DECISION_CASES.md`
- `research/fang-yuan/VOLUME_IV_HOLDOUT_PLAN.md`
- `research/fang-yuan/VOLUME_IV_HOLDOUT_LOG.md`
- `research/fang-yuan/VOLUME_V_COVERAGE.md`
- `research/fang-yuan/VOLUME_V_HOLDOUT_PLAN.md`
- `research/fang-yuan/VOLUME_V_HOLDOUT_LOG.md`
- `research/fang-yuan/LOCAL_CORPUS_WORKFLOW.md`

## Research methodology

Four Minds uses a staged, evidence-first workflow adapted from [Nuwa Skill](https://github.com/alchaincyf/nuwa-skill): prior snapshots, source tracks, decision cases, counterevidence, held-out evaluation, and compact runtime profiles. The adaptation preserves Four Minds' no-impersonation rule and adds a sequential canon-review process for Fang Yuan. See [docs/NUWA_ADAPTATION.md](docs/NUWA_ADAPTATION.md) and [docs/RESEARCH_PROTOCOL.md](docs/RESEARCH_PROTOCOL.md).

Reusable research templates are in `templates/`. Research notes are separate from runtime persona files to avoid repeatedly loading large source sets.

## Evidence discipline

Every substantial claim should be traceable to a source and labeled as observed canon, interpretation, contested, or unknown. Distinguish the character's actions from narration, dialogue, and other characters' interpretations. Include counterexamples and narrative constraints. Fictional strategies are not automatically transferable to real life.

Do not copy substantial copyrighted passages into this repository. Keep the original EPUB and full-text local corpus private.

## Development

Python 3.10+.

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## Current scope

- [x] Portable Skill and optional Python runtime.
- [x] Individual analysis and first-pass roundtable.
- [x] Local EPUB audit and private chapter search workflow.
- [x] Sequential first-volume review of EPUB chapters 0001–0199, with coverage ledger, case catalogue, counterexamples, and provisional research report.
- [x] Nine preliminary cross-volume decision-case summaries.
- [x] Nuwa-inspired research workflow adapted for Four Minds.
- [x] Volume II (EPUB 0200–0405) sequential review, coverage ledger, research report, and decision-case catalogue.
- [x] Volume III (TXT 0406–0649) sequential review and pre-registered self-evaluation of held-out chapters 0446–0649.
- [ ] Independent evaluation by a reviewer who did not participate in the profile synthesis (including Fang Yuan v1.0.0).
- [x] Volume IV (TXT volume-local chapters 1–372) sequential review and pre-registered self-evaluation of held-out chapters 21–372.
- [x] Fang Yuan Profile v1.0.0 frozen on the basis of Volumes I–IV.
- [x] Volume V chapters 1–656 reviewed sequentially as post-freeze supplementary self-evaluation; not treated as an independent blind test.
- [ ] Blind holdout evaluation using Volume V chapters 657–951 and Volume VI chapters 1–368.
- [ ] Source-audited research profiles for Musk, Jobs, and Trump.
- [ ] Evidence-linked retrieval and multi-round cross-examination.
- [ ] User-controlled long-term memory and web interface.

Four Minds is an independent research and software project. It is not affiliated with or endorsed by the people, estates, companies, or rights holders referenced. Outputs may be inaccurate and are not professional legal, medical, financial, or investment advice.
