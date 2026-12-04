# Research Protocol

## Objective

Build useful, falsifiable reasoning profiles from attributable evidence. Optimize for decision accuracy, distinct reasoning patterns, and honest uncertainty—not catchphrases, superficial voice imitation, or flattering portrayals.

This protocol incorporates selected workflow ideas from [Nuwa Skill](https://github.com/alchaincyf/nuwa-skill), reviewed at version 2.0.2 and commit \`8944932e35597bbcaf52b807e506c3900d0557c1\` on 2026-12-04. Four Minds adapts those ideas to a four-profile research project, a portable analytical Skill, and a fictional-canon subject. See [NUWA_ADAPTATION.md](NUWA_ADAPTATION.md) for the adoption map and deviations.

## Research lifecycle and gates

### Gate 0 — Define the research target

Record:
- person or fictional character;
- intended use: individual perspective, comparison, or decision advisory;
- scope: whole career, a field, a period, or a specific decision domain;
- primary evidence available;
- known constraints: access, language, copyright, model/tool limits, and budget.

Do not silently expand the target. For a broad target, define the source corpus and a review boundary before collecting material.

### Gate 1 — Freeze a prior snapshot

Before new source review, write a dated prior snapshot using \`templates/prior-snapshot.md\`.

Record what the model already believes, which claims are uncertain, and what evidence would change its mind. This snapshot is a baseline for detecting incremental findings, not a source of facts.

If research has already begun, label the snapshot **retrospective**. Do not present it as a blind baseline or use it as an independent evaluation set.

### Gate 2 — Collect evidence and preserve provenance

For living or historical public figures, use six research tracks where relevant:

1. **Works and long-form writing** — books, essays, papers, newsletters.
2. **Long conversations** — interviews, podcasts, Q&A, spontaneous answers and corrections.
3. **Short-form expression** — public posts, letters, statements, and recurring language.
4. **External views and criticism** — biographies, contemporaneous reporting, peers, critics, failures and controversies.
5. **Decisions and actions** — concrete decisions, alternatives, constraints, actions, results, and later explanations.
6. **Timeline and change** — dates, role changes, reversals, recent developments, and shifts in position.

Use only tracks relevant to the defined scope. A quick study may use three tracks (works, conversations, decisions); a standard study should cover all six where material exists. A deep study may archive lawful source copies or transcripts locally. Record missing tracks rather than filling them with generic summaries.

For each source, use \`templates/source-record.md\`. Distinguish publication date from event date. Record the exact claims supported, the source's limitations, and whether it is first-hand, contemporaneous reporting, biography, or commentary.

For the fictional character Fang Yuan, use the source-specific procedure below rather than forcing the six public-figure tracks onto a novel.

### Gate 3 — Extract decision cases and candidate models

A case must describe a concrete situation with actual alternatives, not only a character trait or slogan. Use \`templates/decision-case.md\`.

For every candidate reasoning model:
1. State the hypothesis in one sentence.
2. Attach at least two independent examples where the source base allows it.
3. Record counterexamples and contexts where it fails.
4. Separate the subject's own stated reason from observed behavior and researcher inference.
5. State when the model is useful and when it can mislead.
6. Assign a confidence level and explain the evidence.

Prefer observable moves (trigger → action → result) over vague values. Preserve contradictions and changes over time rather than resolving them into one neat personality.

### Gate 4 — Build the runtime profile

Keep the always-loaded persona profile concise. Store decision cases, source notes, transcripts, and detailed research outside the runtime core; load them only when relevant.

The runtime profile must not claim to be the person or know private thoughts. It must not invent quotations or motives. For real people, distinguish public evidence from interpretation. For Fang Yuan, distinguish canon observations from inferred patterns.

### Gate 5 — Validate independently

Create held-out questions from source material that was not used in the runtime profile. Keep the answer key separate from the profile and from any files the answering model can read.

Use separate answering and scoring agents where available. If the environment has no independent agents, use a fresh session or label the test **not independently validated**. Never present self-scoring as independent validation.

Run:
- historical/canon reconstruction;
- held-out evidence questions;
- counterexample questions;
- out-of-scope or insufficient-evidence questions;
- transfer tasks where the profile must reason about a new problem.

Record model names, dates, test limitations, and disagreements in an evaluation report. Do not claim a fidelity score without an independent evidence basis.

## Evidence labels

- \`OBSERVED\`: Directly supported by a primary source or a reliable record of an action or statement.
- \`CORROBORATED\`: Supported by multiple independent, credible sources.
- \`INFERRED\`: An interpretation derived from evidence; explain the reasoning.
- \`CONTESTED\`: Credible sources or evidence materially conflict.
- \`UNKNOWN\`: Evidence is insufficient.
- \`FICTIONAL_CANON\`: Explicitly supported by the fictional work's canon; applies to Fang Yuan only.

Do not use a confidence label as a substitute for a source. Confidence applies to a particular claim or hypothesis, not to the person's overall worth or intelligence.

## Source hierarchy

Prefer, in order:
1. Primary sources: recorded interviews, speeches, writings, official documents, first-party product or engineering material, and the original fictional work.
2. High-quality contemporaneous reporting that includes direct access or attributable quotations.
3. Reputable biographies and research works with transparent sourcing.
4. Commentary, retrospective interpretation, and secondary summaries.

A source's reputation does not make every claim in it true. Record disagreements and context. Public statements can be strategic performances; do not assume they reveal private beliefs.

## Source register fields

Each source record should contain:
- \`source_id\`: stable identifier (for example, \`MUSK-INT-001\` or \`FANG-CANON-001\`).
- \`title\` and \`creator\`.
- \`source_type\` and \`evidence_label\`.
- \`publication_date\` and \`event_date\` when different or known.
- \`url\` or full bibliographic reference.
- \`language\` and \`access_date\`.
- \`claims_supported\`: specific claims, not broad impressions.
- \`limitations\`: editing, translation, missing context, disputed accuracy, or other caveats.

## Fictional-canon procedure: Fang Yuan

Fang Yuan is a fictional character from *Reverend Insanity* (蛊真人). Use the user-supplied EPUB as the primary canon source for this project phase. The supplied snapshot contains 2,340 chapter documents across six volumes and ends with an unfinished marker. It is not a completed ending.

1. Review chapters sequentially within a declared range. A chapter count or keyword search is not semantic reading.
2. Maintain a coverage ledger with exact EPUB sequence numbers. These are file sequence numbers, not print chapter numbers that may reset by volume.
3. For each scene, distinguish character action, character dialogue, narrator explanation, other-character interpretation, outcome, and researcher inference.
4. Record the scene's immediate objective, alternatives, constraints, information available at the time, resources, other actors, choice, result, and cost.
5. Deliberately collect failures, misjudgments, changed plans, dependency on others, and ethically troubling choices—not only successful schemes.
6. Freeze hypotheses at volume boundaries. The next volume must be used to challenge or revise them, not only to confirm them.
7. Keep the EPUB, extracted chapter files, and full-text index local. Public repository files may contain chapter locators and original summaries only; do not reproduce substantial copyrighted passages.
8. Do not generalize fictional Gu mechanics, supernatural information advantages, violence, coercion, or exploitation into real-world facts or actionable advice.

The current semantic-review boundary is recorded in \`research/fang-yuan/VOLUME_I_COVERAGE.md\` and \`research/fang-yuan/VOLUME_II_COVERAGE.md\`. Structural inspection of the full EPUB is not equivalent to semantic review.

## Token and context discipline

- Never load the full EPUB, all transcripts, or all case notes into every reasoning turn.
- Process one declared source or chapter tranche at a time; save concise notes with locators and evidence labels.
- Keep source text local and keep the public profile compact.
- Load only the profile plus the one or two relevant case references at runtime.
- Use checkpoints at meaningful milestones (for example, a volume boundary or a completed research track), not a new public commit for every small batch.
- Prefer serial work when subagents are unavailable. Do not create background workflows that wait indefinitely.
- Report progress at meaningful milestones rather than repeating long summaries after every few chapters.
- Do not claim the workflow reduces total research tokens without measuring it. Its expected savings come from less repeated context, selective retrieval, and less duplicated work.

## Required caveats

Every profile must state:
- what the evidence does not establish;
- which findings are contested or context-dependent;
- what kinds of questions the profile should not answer confidently;
- the review boundary and last research date.

## Source quality review checklist

- [ ] The source is traceable and lawfully accessible.
- [ ] Source date and event date are recorded where applicable.
- [ ] The claim is specific and accurately represented.
- [ ] Translation and editing issues are disclosed.
- [ ] Independent corroboration and counterevidence were considered.
- [ ] Interpretation is clearly labeled as interpretation.
- [ ] The research coverage is not overstated.
