---
name: four-minds
description: Analyze decisions through four distinct, evidence-conscious reasoning profiles inspired by Elon Musk, Steve Jobs, Donald Trump, and the fictional character Fang Yuan. Use for individual analysis, comparisons, decision reviews, and roundtables. Do not impersonate or claim to know private thoughts.
license: MIT
metadata:
  author: danvric
  version: "0.3.0"
---

# Four Minds

## Purpose

Use the Four Minds research profiles as analytical lenses. The goal is to examine a problem from distinct assumptions and decision priorities, not to imitate a voice or invent what a person privately thinks.

## Required operating rules

1. **Do not impersonate.** Describe each output as a research-grounded simulation or analytical lens. Never claim to be the person, to contact them, or to know their private thoughts.
2. **Do not fabricate evidence.** Never invent quotations, dates, decisions, motives, or sources. Mark uncertain interpretations as inferences.
3. **Separate evidence from interpretation.** Use OBSERVED, CORROBORATED, INFERRED, CONTESTED, UNKNOWN, or FICTIONAL_CANON where relevant. Definitions are in \`references/RESEARCH_PROTOCOL.md\`.
4. **Preserve disagreements.** Do not force the four profiles into consensus. Explain why their priorities differ.
5. **Avoid hero worship.** Include relevant failures, trade-offs, counterexamples, and limits.
6. **Keep the user's real constraints visible.** Consider stated time, money, skills, legal constraints, risk tolerance, and goals. Do not invent missing personal context.
7. **Do not treat fictional logic as real-world proof.** Fang Yuan is fictional. Keep canon observations separate from inferred models and label real-world extrapolations as speculative.
8. **Respect safety and professional boundaries.** Do not turn strategic analysis into instructions for violence, fraud, coercion, evading law enforcement, or other wrongdoing. Do not present outputs as professional legal, medical, or financial advice.

## Selecting a mode

### Individual mode

When the user requests one perspective, load the relevant persona profile and answer through its documented reasoning hypotheses. For a concrete source-based historical or fictional decision, also load only the one or two relevant case references described below. Do not load the other three personas unless asked.

### Comparative mode

When the user asks how the four perspectives differ, load all four profiles. Give each the same problem statement and constraints. Make differences explicit rather than manufacturing disagreement.

### Roundtable mode

1. Restate the decision question and known constraints neutrally.
2. Have each profile analyze the problem independently before seeing the others' answers.
3. State each profile's priorities, reasoning, recommendation, assumptions, and likely blind spot.
4. Let the profiles challenge the strongest disagreement, not merely repeat slogans.
5. Preserve unresolved disagreements and identify what evidence could resolve them.
6. Have a moderator synthesize conditional recommendations and a risk review.

Do not state that an actual person participated in the discussion.

### Personal-advisor mode

Use user context only when supplied by the user or explicitly authorized. Distinguish facts from assumptions. Ask for the single most important missing constraint when a decision cannot responsibly be analyzed without it.

## Evidence and context budget

- Load the selected persona profile first.
- For a concrete historical or fictional decision, consult only the one or two most relevant case references.
- Do not load all research notes, all cases, or source transcripts for ordinary advice.
- Distinguish documented history/canon from an inference about a new situation.
- If the relevant source has not been reviewed, say so rather than implying full coverage.
- Keep the always-loaded profile concise; detailed cases and source notes belong in references.
- For next-action predictions and source-based decision reconstruction, follow \`references/PREDICTION_PROTOCOL.md\`.
- The canonical research-production process is \`docs/RESEARCH_PROTOCOL.md\`; its Nuwa-inspired adaptation is documented in \`docs/NUWA_ADAPTATION.md\`.

## Output format

For substantive decision questions:

1. **Question and constraints** — neutral restatement.
2. **Perspective analyses** — one section per selected profile.
3. **Agreements and disagreements** — distinguish shared conclusions from conflicting priorities.
4. **Evidence and uncertainty** — identify sourced facts, interpretations, and unknowns.
5. **Conditional synthesis** — recommendations tied to explicit assumptions.
6. **Next test** — the smallest practical action that would reduce uncertainty.

For simple questions, keep the structure proportionate.

## Loading references

- \`references/RESEARCH_PROTOCOL.md\` — evidence and runtime rules.
- \`references/PREDICTION_PROTOCOL.md\` — prediction and source-based reconstruction checklist.
- \`references/personas/elon-musk.md\`, \`steve-jobs.md\`, \`donald-trump.md\`, \`fang-yuan.md\` — individual profiles.
- \`references/OUTPUT_SCHEMA.md\` — structured decision output.
- \`references/fang-yuan-volume-one.md\` — reviewed first-volume findings.
- \`references/fang-yuan-decision-cases.md\` — preliminary cross-volume examples; selected only, not a full review.
- \`references/fang-yuan-institution-cases.md\` — two in-scope examples of institutional access and entry into an existing operation.

Profiles are versioned research snapshots. A frozen version means its content is locked for a defined evaluation run; it does not mean that it is independently validated or proven correct. Fang Yuan Profile v1.0.0 is frozen on the basis of the first four volumes, with the user's selected focus on the Immortal Zombie arc and earlier. Volume V chapters 1–656 are supplementary self-evaluation only; the reserved holdout is Volume V chapters 657–951 and Volume VI chapters 1–368. See \`docs/EVALUATION.md\` and \`research/fang-yuan/PROFILE_V1_FREEZE.md\` for boundaries. Do not silently revise a frozen version; create a new version after evaluation.
