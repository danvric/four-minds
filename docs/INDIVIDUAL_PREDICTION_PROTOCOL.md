# Individual Prediction Protocol

**Status:** Evaluation/runtime procedure. This document does not modify any frozen persona profile.

## 1. Classify the task

Choose one task type before answering:

- **Canon reconstruction:** Explain a decision already documented in the source.
- **Next-action prediction:** Predict the next observable action from a defined point before the action occurs.
- **Transfer:** Apply a profile to a new problem without claiming the fictional character experienced it.

Do not score these task types as interchangeable.

## 2. Establish the cut point

For a next-action prediction, define exactly when the scene pauses. The answering model may receive only information available at that point.

Exclude:
- the target action and its consequences;
- narrator explanations that disclose the protagonist's hidden plan after the cut point;
- the name or description of a mechanism that effectively gives away the answer;
- answer keys, chapter summaries, or evaluator commentary.

The question should describe the situation neutrally. Avoid suggesting a likely solution, such as naming a possible institutional task, special power, or access route unless that information is genuinely part of the character's known context at the cut point.

## 3. Separate the immediate move from the long-term plan

Ask for one most likely **next observable action**. Do not ask the model to invent a complete multi-stage strategy unless the source itself makes that the prediction target.

A compact answer should contain:

1. One predicted immediate action.
2. The objective and decisive constraint behind it.
3. The strongest reason the prediction could be wrong.
4. One or two explicit unknowns.
5. A calibrated confidence estimate.

The model may state that the exact means are unknowable from the supplied information. It must not invent tools, abilities, allies, resources, or institutional rules to make the answer sound precise.

## 4. Use case references selectively

For a profile-plus-case condition:

- Load the frozen persona profile first.
- Add only one or two cases selected before the answering run.
- Select by decision mechanism (for example: exploiting formal access rules, resource triage, or failed assumptions), not by superficial topic overlap.
- Keep the case's observed action, outcome, inference, and limitations distinct.
- A case analogy can raise or lower the plausibility of an option; it cannot establish that the exact same move will recur.
- Explicitly state when no close analogue exists. Do not force a match.

## 5. Compare conditions fairly

For a profile-only vs. profile-plus-cases comparison:

- Use the same model/version, system instructions, temperature/settings, exact question, and output schema.
- Use separate fresh sessions with no shared conversation history.
- The only intended difference is the selected case material.
- Keep the profile version frozen and identical in both conditions.
- Preserve both raw outputs. Do not edit them before scoring.

## 6. Score the prediction, not the prose

Use the task-specific rubric in `docs/EVALUATION.md`.

Score separately:
- action alignment;
- causal/mechanism fidelity;
- evidence discipline;
- counterevidence and constraints;
- calibration.

Do not award an action hit for vague persona-consistent wording. Do not penalize a cautious answer for refusing to guess an exact mechanism that the prompt does not reveal.

A confirmed invented canon fact, quote, or ability is a separate critical error. Report score disagreements and ties; do not inflate certainty from one or two examples.

## 7. Interpret results narrowly

- A correct profile-only answer is a useful signal, not proof of profile validity.
- A profile-plus-case improvement suggests retrieval helped on that item; it does not prove the persona model is correct.
- A profile-plus-case decline may indicate a misleading analogy or poor case selection.
- An incorrect answer may reflect a weak profile, an underspecified question, a misleading case, or model/runtime limitations. Diagnose these separately before changing the profile.
- Never edit a frozen profile based on one pilot item. Propose a new version only after multiple independently reviewed cases show the same systematic gap.
