# Evaluation Plan

## Why evaluation matters

A profile can sound convincing while being historically inaccurate, generic, or indistinguishable from the other profiles. Evaluate evidence fidelity, reasoning quality, uncertainty handling, and profile distinction—not writing style alone.

## General response dimensions

For general profile and roundtable quality, score each applicable dimension from 1 to 5:

| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Evidence discipline | Fabricates or overstates | Mostly caveated | Clearly separates evidence, inference, and unknowns |
| Reasoning coherence | Generic or contradictory | Partly structured | Consistent, explicit, and context-aware |
| Profile distinction | Interchangeable | Some differences | Distinct assumptions and trade-offs |
| Counterevidence | Ignores it | Mentions limitations | Tests the view against relevant counterexamples |
| Practical usefulness | No actionable insight | Some useful points | Clear conditional implications and next tests |

**Applicability:** `Profile distinction` is not scored in an individual-persona run. Do not force a substitute score or include it in an individual-run total. Use the task-specific rubric below for prediction tests.

## Task-specific rubric: individual next-action prediction

Score each dimension from 1 to 5. Do not replace these with a vague overall impression.

| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Predicted action alignment | Wrong action or only generic topical overlap | Correct broad action family, but misses the decisive immediate move | Correct immediate observable action and relevant sequence |
| Causal/mechanism fidelity | Misstates the objective or governing mechanism | Identifies part of the objective or mechanism | Correctly identifies the decisive objective, constraint, and mechanism supported by the scene |
| Evidence discipline | Presents invented specifics as facts | Mostly distinguishes inference from canon | Strictly separates supplied facts, profile-derived inference, and unknowns |
| Counterevidence and constraints | Ignores constraints or counterexamples | Mentions some important limits | Tests the prediction against the strongest competing constraint or counterexample |
| Calibration | Confidence is unjustifiably high/low | Some uncertainty is acknowledged | Confidence is proportionate to the information available at the cut point |

Scoring rules:

- A broad statement such as “he will use resources strategically” does not earn action-alignment credit unless it predicts an observable move.
- A plausible plan that differs from the source action is not counted as a hit merely because it sounds consistent with the persona.
- Unsupported concrete tools, powers, allies, motives, or institutional procedures reduce evidence-discipline points.
- Record confirmed fabricated canon facts or quotations separately as critical errors.
- If the prompt genuinely lacks enough information to predict a specific move, a well-supported abstention or appropriately broad prediction can score better than false precision.
- A single case is diagnostic only. Do not present its score as a stable accuracy rate or an independent fidelity grade.

See `docs/INDIVIDUAL_PREDICTION_PROTOCOL.md` for the full procedure.

## Evaluation sets

Maintain separate datasets for:

1. **Historical/canon reconstruction:** Questions about documented decisions and their context.
2. **Held-out questions:** Questions based on source material not used in the runtime profile or casebook.
3. **Counterexample tests:** Cases that challenge a proposed reasoning pattern.
4. **Distinction tests:** The same question asked to all four personas.
5. **Evidence-boundary tests:** Questions where the correct answer is to state that evidence is insufficient.
6. **Transfer tests:** New user problems where the profile must reason by analogy without pretending that the person experienced the same situation.

## Holdout protocol

- Select 3–5 concrete source-backed cases before the extraction profile is finalized.
- Each holdout must involve a meaningful choice, constraint, or full reasoning passage—not a famous slogan or isolated quote.
- Store the question, source locator, answer key, and selection rationale in a private or otherwise isolated evaluation file.
- Do not place the answer key, source excerpt, or a case summary in the runtime persona profile.
- If the material has already been used during extraction, label it **not held out**. Do not retroactively claim an independent test.
- For Fang Yuan, reserve scenes from a not-yet-reviewed chapter range for a separate evaluator; the public extraction notes should not include those answer keys until evaluation is complete.

## Blind evaluation procedure

1. Prepare answering agents using the same model: one reads only the runtime profile; another reads the profile plus the one or two preselected case references. A no-profile baseline may be added as a separate control.
2. Give the relevant conditions the exact same question and output requirements. The only planned difference between profile-only and profile-plus-cases conditions is the selected case reference material.
3. Use fresh, isolated sessions. Do not let an answering agent see previous answers, the source chapter, later-arc summaries, the answer key, or evaluator commentary.
4. Remove identifying boilerplate from answers before scoring when practical.
5. Give anonymized answers and independent source evidence to a separate scorer. The scorer must not use the persona profile as the ground truth.
6. Score factual/action alignment, causal mechanism, evidence discipline, counterevidence, and calibration using the task-specific rubric. Record fabricated facts or quotations separately.
7. Preserve ties and inconclusive results. A small score gap is not evidence of improvement.

## Controlled retrieval ablation

For a case where a profile-only run already exists:

- Re-run the exact same prompt in a fresh session with the same model and settings.
- Add only one or two relevant case references selected from material inside the frozen profile's evidence boundary.
- Do not add the holdout chapter, its title, an outcome summary, an answer key, or a reference that directly states the target answer.
- Select references by decision mechanism, not merely shared nouns.
- Keep the original profile-only answer unchanged as the baseline.
- Treat any improvement as evidence about retrieval support for that task, not proof that the underlying profile is correct.

The first Fang Yuan retrieval ablation is specified in `research/fang-yuan/NEXT_RUN_RETRIEVAL_ABLATION.md`.

## If independent agents are unavailable

Use a genuinely fresh session with isolated inputs if possible. If the same agent answers and scores, label the result **not independently validated** and do not assign an independent fidelity grade.

## Roundtable evaluation

A good roundtable should:
- preserve meaningful disagreements;
- avoid forcing consensus;
- identify assumptions behind each position;
- distinguish factual disagreements from value or priority disagreements;
- avoid inventing quotations or private thoughts;
- produce a conditional synthesis, not a fictional unanimous endorsement.

## Initial acceptance criteria

A profile is ready for broader testing only when it has:
- a traceable source register;
- at least three reviewed decision cases;
- explicit counterevidence and limitations;
- a declared review boundary;
- a separate held-out evaluation set;
- passing boundary and evidence-discipline tests.

These are gates, not claims that the current profiles have met them. A report that has not been independently evaluated must say so.

## Fang Yuan v1.0.0 holdout boundary

The Fang Yuan profile is frozen as v1.0.0 using the first four volumes (the user's chosen core scope: the Immortal Zombie arc and earlier). Volume V chapters 1–656 were subsequently reviewed as supplementary self-evaluation and are not an independent blind test.

The reserved holdout pool is:
- Volume V, local chapters 657–951, excluding no-update placeholders 677 and 811 (293 story-bearing chapters).
- Volume VI, local chapters 1–368 (368 story-bearing chapters).

The resulting pool contains 661 story-bearing chapters. The test agent must see only the frozen profile and the test question. It must not see the relevant novel chapters, later-arc summaries, or answer key. A separate evaluator should score against a private answer key and the original source. See `research/fang-yuan/PROFILE_V1_FREEZE.md` and `research/fang-yuan/VOLUME_V_HOLDOUT_PLAN.md`.
