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

The initial canon review uses a user-supplied Chinese EPUB snapshot containing 2,340 chapter documents across six volumes. Its final included chapter is marked unfinished. This is a snapshot through chapter 2340, not a completed ending or an exhaustive chapter annotation.

The public repository stores metadata, chapter references, and original analytical summaries only. **Do not commit the EPUB, extracted chapter files, full-text indexes, or the generated SQLite database.** The local corpus tool stores full chapter text in `data/private/fang-yuan.sqlite3`, which is ignored by Git.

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
- `research/fang-yuan/DECISION_CASE_CATALOG.md`
- `research/fang-yuan/LOCAL_CORPUS_WORKFLOW.md`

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
- [x] Nine selected Fang Yuan decision-case summaries.
- [ ] Exhaustive chapter-level annotation and independent evaluation.
- [ ] Source-audited research profiles for Musk, Jobs, and Trump.
- [ ] Evidence-linked retrieval and multi-round cross-examination.
- [ ] User-controlled long-term memory and web interface.

Four Minds is an independent research and software project. It is not affiliated with or endorsed by the people, estates, companies, or rights holders referenced. Outputs may be inaccurate and are not professional legal, medical, financial, or investment advice.
