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

Research currently uses two user-supplied snapshots:
- FANG-CANON-001: Chinese EPUB; used for Volumes I–II (global sequence 0001–0405).
- FANG-CANON-002: Chinese TXT; used for Volumes III–IV (volume-local chapters 1–244 and 1–372).

The first four volumes have been reviewed sequentially: 1,021 volume-local chapter entries (199 + 206 + 244 + 372). An additional 210 chapters of Volume V have been reviewed, with chapters 1–20 as pilot and 21–210 as interim holdout work. Volume V is paused at the first missing chapter heading (211). The old EPUB audit and new TXT differ by one chapter in the Volume IV boundary; until the EPUB can be compared directly, volume-local numbering is authoritative for TXT-based work and global numbering after 0649 is provisional.

The TXT contains 2,334 detected chapter headings. Its fifth volume has six chapter numbers not detected by the structural audit (211, 411, 511, 611, 677, 811). Its Volume IV has 372 headings, while the earlier EPUB audit recorded 373 chapters for that volume; this one-chapter boundary discrepancy remains unresolved because the EPUB is not currently accessible. The TXT has not been proven complete or text-identical to the EPUB. See `research/fang-yuan/TXT_AUDIT.md`.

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
- [ ] Independent evaluation by a reviewer who did not participate in the profile synthesis.
- [x] Volume IV (TXT volume-local chapters 1–372) sequential review and pre-registered self-evaluation of held-out chapters 21–372.
- [ ] Volume V partial review: TXT chapters 1–210; paused at missing chapter 211. Six Volume V chapter headings remain unresolved.
- [ ] Complete Volume V sequential review after missing chapters are restored.
- [ ] Source-audited research profiles for Musk, Jobs, and Trump.
- [ ] Evidence-linked retrieval and multi-round cross-examination.
- [ ] User-controlled long-term memory and web interface.

Four Minds is an independent research and software project. It is not affiliated with or endorsed by the people, estates, companies, or rights holders referenced. Outputs may be inaccurate and are not professional legal, medical, financial, or investment advice.
