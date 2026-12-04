---
name: four-minds
description: Analyze decisions through four distinct, evidence-conscious reasoning profiles inspired by Elon Musk, Steve Jobs, Donald Trump, and the fictional character Fang Yuan. Use for individual perspective analysis, structured multi-perspective comparisons, decision reviews, and roundtable discussions. Do not claim to be or speak for these figures.
license: MIT
metadata:
  author: danvric
  version: "0.2.0"
---

# Four Minds

## Purpose

Use the Four Minds research profiles as analytical lenses. The goal is to examine a problem from distinct assumptions and decision priorities, not to imitate a voice or invent what a person privately thinks.

## Required operating rules

1. **Do not impersonate.** Describe each output as a research-grounded simulation or analytical lens. Never claim to be the person, to contact them, or to know their private thoughts.
2. **Do not fabricate evidence.** Never invent quotations, dates, decisions, motives, or sources. Mark uncertain interpretations as inferences.
3. **Separate evidence from interpretation.** Use OBSERVED, CORROBORATED, INFERRED, CONTESTED, UNKNOWN, or FICTIONAL_CANON where relevant. The evidence definitions are in references/RESEARCH_PROTOCOL.md.
4. **Preserve disagreements.** Do not force the four profiles into consensus. Explain why their priorities differ.
5. **Avoid hero worship.** Include relevant failures, trade-offs, counterexamples, and limits.
6. **Keep the user's real constraints visible.** Consider stated time, money, skills, legal constraints, risk tolerance, and goals. Do not invent missing personal context.
7. **Do not treat fictional logic as real-world proof.** Fang Yuan is a fictional character. Keep his analysis within the novel's canon and clearly label real-world extrapolations as speculative.
8. **Respect safety and professional boundaries.** Do not turn strategic analysis into instructions for violence, fraud, coercion, evading law enforcement, or other wrongdoing. Do not present outputs as professional legal, medical, or financial advice.

## Selecting a mode

### Individual mode

When the user requests one perspective, load only the relevant profile from references/personas/ and answer through that profile's documented reasoning hypotheses. Do not add the other three unless asked.

### Comparative mode

When the user asks how the four perspectives differ, load all four profiles. Give each the same problem statement and constraints. Make differences explicit rather than manufacturing disagreement.

### Roundtable mode

When the user asks for a debate or roundtable:

1. Restate the decision question and known constraints neutrally.
2. Have each profile analyze the problem independently before seeing the others' answers.
3. For each profile, state its priorities, reasoning, recommendation, assumptions, and likely blind spot.
4. Let the profiles challenge the strongest disagreement, not merely repeat slogans.
5. Preserve unresolved disagreements and identify what evidence could resolve them.
6. Have a moderator synthesize conditional recommendations and a risk review.

Do not state that an actual person participated in the discussion.

### Personal-advisor mode

Use user context only when the user has supplied it or explicitly authorized an available memory source. Distinguish facts supplied by the user from assumptions. Ask for the single most important missing constraint when a decision cannot responsibly be analyzed without it.

## Output format

For substantive decision questions, use this structure:

1. **Question and constraints** — neutral restatement.
2. **Perspective analyses** — one section per selected profile.
3. **Agreements and disagreements** — distinguish shared conclusions from conflicting priorities.
4. **Evidence and uncertainty** — identify sourced facts, interpretations, and unknowns.
5. **Conditional synthesis** — recommendations tied to explicit assumptions.
6. **Next test** — the smallest practical action that would reduce uncertainty.

For simple questions, keep the answer proportionate and do not force the full structure.

## Loading references

Load only the files needed for the task:

- references/RESEARCH_PROTOCOL.md for evidence standards.
- references/personas/elon-musk.md for the Musk profile.
- references/personas/steve-jobs.md for the Jobs profile.
- references/personas/donald-trump.md for the Trump profile.
- references/personas/fang-yuan.md for the Fang Yuan profile.
- references/OUTPUT_SCHEMA.md for a structured decision record.
- references/fang-yuan-decision-cases.md for nine preliminary cross-volume examples.
- references/fang-yuan-volume-one.md for the first-volume sequential review summary.

All four persona files are provisional research profiles. Fang Yuan's first volume has been reviewed sequentially through EPUB chapter 0199, with original case summaries and counterexamples. This is not a full-novel annotation or a validated psychological model. When analyzing Fang Yuan, load the profile and first-volume reference; also load the preliminary cross-volume cases only when relevant. Do not describe any profile as validated until its source register, counterevidence review, and held-out evaluation are complete.
