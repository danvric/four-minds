# Four Minds

> A research-grounded, multi-perspective AI advisory Skill and optional Python runtime.

**Status:** Experimental. Persona profiles are research models, not impersonations or claims about private thoughts.

## Four perspectives

- **Elon Musk** — first-principles analysis, engineering constraints, and scaling systems.
- **Steve Jobs** — product judgment, focus, simplicity, and end-to-end experience.
- **Donald Trump** — negotiation, leverage, framing, and competitive positioning.
- **Fang Yuan** — a fictional-character profile grounded in the Chinese canon of *Reverend Insanity* (蛊真人).

## Skill and runtime

- \`skills/four-minds/\` is the portable Agent Skill. Its \`SKILL.md\` is the entry point; references are loaded as needed.
- \`src/four_minds/\` is an optional Python runtime for individual analysis and first-pass roundtables.
- \`tools/fang_yuan_corpus.py\` is a local-only EPUB indexer for chapter-grounded research.

## Fang Yuan: canon source and privacy

The canon source is a user-supplied Chinese EPUB snapshot containing 2,340 chapter documents across six volumes; its final included chapter is marked unfinished. Volume I (EPUB sequence 0001–0199) has been read sequentially. The first sixteen chapter documents of Volume II (0200–0215) have also been reviewed; the remaining Volume II range is 0216–0405. In total, 215 of the 2,340 chapter documents (9.19%) have received sequential semantic review. The full snapshot has not been semantically reviewed.

The public repository stores metadata, chapter references, and original analytical summaries only. **Do not commit the EPUB, extracted chapter files, full-text indexes, or the generated SQLite database.** The local corpus tool stores full chapter text in \`data/private/fang-yuan.sqlite3\`, which is ignored by Git.

Build and search the local index:

\`\`\`bash
python tools/fang_yuan_corpus.py audit path/to/reverend-insanity.epub
python tools/fang_yuan_corpus.py build path/to/reverend-insanity.epub
python tools/fang_yuan_corpus.py search "春秋蝉 重生"
python tools/fang_yuan_corpus.py chapter 973
\`\`\`

Search terms separated by spaces are combined with AND. Matches are literal substrings; inspect the full surrounding chapter before drawing conclusions.

See:
- \`sources/fang-yuan-sources.md\`
- \`research/fang-yuan/EPUB_AUDIT.md\`
- \`research/fang-yuan/VOLUME_I_COVERAGE.md\`
- \`research/fang-yuan/VOLUME_I_RESEARCH_REPORT.md\`
- \`research/fang-yuan/VOLUME_I_DECISION_CASES.md\`
- \`research/fang-yuan/DECISION_CASE_CATALOG.md\`
- \`research/fang-yuan/LOCAL_CORPUS_WORKFLOW.md\`

## Research methodology

Four Minds uses a staged, evidence-first workflow adapted from [Nuwa Skill](https://github.com/alchaincyf/nuwa-skill): prior snapshots, source tracks, decision cases, counterevidence, held-out evaluation, and compact runtime profiles. The adaptation preserves Four Minds' no-impersonation rule and adds a sequential canon-review process for Fang Yuan. See [docs/NUWA_ADAPTATION.md](docs/NUWA_ADAPTATION.md) and [docs/RESEARCH_PROTOCOL.md](docs/RESEARCH_PROTOCOL.md).

Reusable research templates are in `templates/`. Research notes are separate from runtime persona files to avoid repeatedly loading large source sets.

## Evidence discipline

Every substantial claim should be traceable to a source and labeled as observed canon, interpretation, contested, or unknown. Distinguish the character's actions from narration, dialogue, and other characters' interpretations. Include counterexamples and narrative constraints. Fictional strategies are not automatically transferable to real life.

Do not copy substantial copyrighted passages into this repository. Keep the original EPUB and full-text local corpus private.

## Development

Python 3.10+.

\`\`\`bash
python -m pip install -e ".[dev]"
pytest
ruff check .
\`\`\`

## Current scope

- [x] Portable Skill and optional Python runtime.
- [x] Individual analysis and first-pass roundtable.
- [x] Local EPUB audit and private chapter search workflow.
- [x] Sequential first-volume review of EPUB chapters 0001–0199, with coverage ledger, case catalogue, counterexamples, and provisional research report.
- [x] Nine preliminary cross-volume decision-case summaries.
- [x] Nuwa-inspired research workflow adapted for Four Minds.
- [x] Volume II hypothesis baseline and sequential coverage ledger.
- [ ] Sequential semantic review of EPUB chapters 0216–2340.
- [ ] Source-audited research profiles for Musk, Jobs, and Trump.
- [ ] Evidence-linked retrieval and multi-round cross-examination.
- [ ] User-controlled long-term memory and web interface.

Four Minds is an independent research and software project. It is not affiliated with or endorsed by the people, estates, companies, or rights holders referenced. Outputs may be inaccurate and are not professional legal, medical, financial, or investment advice.
