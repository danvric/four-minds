# Research Protocol

## Objective

Build useful, falsifiable reasoning profiles from public, attributable evidence. Do not optimize for catchphrases, superficial voice imitation, or flattering portrayals.

## Evidence labels

Use these labels in research notes:

- `OBSERVED`: Directly supported by a primary source or a reliable record of an action or statement.
- `CORROBORATED`: Supported by multiple independent, credible sources.
- `INFERRED`: An interpretation derived from evidence; explain the reasoning.
- `CONTESTED`: Credible sources or evidence materially conflict.
- `UNKNOWN`: Evidence is insufficient.
- `FICTIONAL_CANON`: Explicitly supported by the fictional work's canon; applies to Fang Yuan only.

## Source hierarchy

Prefer, in order:

1. Primary sources: recorded interviews, speeches, writings, official documents, first-party product or engineering material, and the original fictional work.
2. High-quality contemporaneous reporting that includes direct access or attributable quotations.
3. Reputable biographies and research works with transparent sourcing.
4. Commentary, retrospective interpretation, and secondary summaries.

A source's reputation does not make every claim in it true. Record disagreements and context.

## Source register fields

Each source record should contain:

- `source_id`: stable identifier (for example, `MUSK-INT-001`).
- `title` and `creator`.
- `source_type` and `evidence_label`.
- `publication_date` and `event_date` when different or known.
- `url` or full bibliographic reference.
- `language` and `access_date`.
- `claims_supported`: specific claims, not broad impressions.
- `limitations`: editing, translation, missing context, disputed accuracy, or other caveats.

## From evidence to a reasoning profile

For each candidate model:

1. State the proposed reasoning pattern in one sentence.
2. List at least two independent examples where it appears, where possible.
3. Record a counterexample or a context in which it does not apply.
4. Separate the person's own stated principle from behavior inferred by observers.
5. Specify when the model is useful and when it is dangerous or misleading.
6. Assign a confidence level and explain why.

Do not infer a stable personality trait from one isolated statement. Do not infer private beliefs from public performance. Do not use the person's fame as evidence.

## Special handling: fictional character

Fang Yuan is a fictional character from *Reverend Insanity* (蛊真人). Use `FICTIONAL_CANON` for direct support from the novel and `INFERRED` for interpretation. Distinguish the character's choices, the narrator's framing, other characters' interpretations, and the reader's interpretation. Do not generalize fictional success conditions into real-world facts. Do not include large portions of copyrighted text in the repository.

## Special handling: living or recently active public figures

Use public, lawfully accessible material. Record event dates separately from publication dates when relevant. Public statements can be strategic performances; do not assume they reveal private beliefs.

## Required caveats

Every profile must state:

- what the evidence does not establish;
- which findings are contested or context-dependent;
- what kinds of questions the profile should not answer confidently.

## Source quality review checklist

- [ ] The source is traceable and lawfully accessible.
- [ ] The source date and event date are recorded where applicable.
- [ ] The claim is specific and accurately represented.
- [ ] Translation and editing issues are disclosed.
- [ ] Independent corroboration and counterevidence were considered.
- [ ] Interpretation is clearly labeled as interpretation.
