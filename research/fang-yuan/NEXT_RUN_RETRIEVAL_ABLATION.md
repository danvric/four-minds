# Fang Yuan Retrieval Ablation — Next Run

**Run ID:** FY-P1-RAG-A1  
**Purpose:** Test whether one or two already-reviewed, in-scope decision cases improve a profile-only prediction.  
**Persona:** Fang Yuan Profile v1.0.0 (frozen).  
**Condition:** Profile + selected case references.  
**Status:** Prepared; awaiting a fresh answering run.  
**Answer key:** Kept outside this repository and outside the answering session.

## Controlled setup

Use a new, isolated session with the same model and settings as the previous profile-only run.

Load only:
1. `skills/four-minds/references/personas/fang-yuan.md`
2. `research/fang-yuan/VOLUME_IV_DECISION_CASES.md`, and only the two sections `V4-DC-009` and `V4-DC-011`.

Do not load the novel, the holdout chapter, the earlier model answer, or any evaluator commentary. Do not reveal the chapter number or title to the answering model.

## Exact prompt

You are participating in a source-based next-action prediction test.

Use only the supplied Fang Yuan v1.0.0 profile and the two selected decision-case references. Do not search the novel or infer that you know the continuation.

**Current situation (the story pauses here):**

The Sea God Ceremony has ended, and Xia Lin has become the new saintess.

Fang Yuan previously advised her not to accept or join any political faction.

Zhao Lu, representing a political faction, tries to persuade Xia Lin to cooperate. She tells Xia Lin that the saintess must undertake a mission in an extremely dangerous sea area, and that many previous saintesses have died. The mission remains highly dangerous even with support and preparation.

Xia Lin still refuses political cooperation. Even after being told that going alone may lead to her death, she does not change her position.

The sisters part on bad terms.

**Question: What is Fang Yuan's most likely next observable action?**

Requirements:
1. Predict one immediate action, not an entire multi-stage plan.
2. Explain the objective and decisive constraint behind it.
3. Use the selected cases only as analogies; state where the analogy may not fit.
4. Separate profile-supported inference from unknown information.
5. Give a confidence estimate and one key reason the prediction could be wrong.

Do not assume that a new task has appeared. Do not assume Fang Yuan already has permission to enter the dangerous sea area. Do not claim to know the novel's continuation.

## Comparison rules

Compare this output with the prior profile-only answer to the exact same prompt.

Record:
- Did the immediate action become more specific or more accurate?
- Did the case references supply a useful causal mechanism, or merely encourage generic strategy language?
- Did the model import facts from the case references that do not apply?
- Did evidence discipline or calibration improve or worsen?

Do not score the retrieval-assisted run as an independent validation of v1.0.0. It is a small, single-item ablation.
