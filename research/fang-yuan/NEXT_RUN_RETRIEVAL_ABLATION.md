# Fang Yuan Retrieval Ablation — Next Run

**Run ID:** FY-P1-RAG-A1  
**Purpose:** Test whether selected in-scope decision cases improve a profile-only prediction.  
**Persona:** Fang Yuan Profile v1.0.0 (frozen).  
**Condition:** Profile + two selected case references.  
**Status:** Prepared; awaiting a fresh answering run.  
**Answer key:** Kept outside this repository and outside the answering session.

## Controlled setup

Use a new, isolated session with the same model and settings as the previous profile-only run.

Load only:
1. `skills/four-minds/references/personas/fang-yuan.md`
2. `skills/four-minds/references/fang-yuan-institution-cases.md`

The second file contains only V4-DC-009 and V4-DC-011, both inside the frozen profile's declared evidence boundary.

Do not load the novel, the holdout chapter, the earlier model answer, or any evaluator commentary. Do not reveal the chapter number or title to the answering model.

## Exact prompt

You are participating in a decision-prediction test.

Use only the supplied Fang Yuan v1.0.0 profile and the two selected decision-case references. Do not search the novel, guess the continuation, or use other persona profiles.

**Current situation (the story pauses here):**

The Sea God Ceremony has ended, and Xia Lin has become the new saintess.

Fang Yuan previously advised her not to accept or join any political faction.

Zhao Lu, representing a political faction, tries to persuade Xia Lin to cooperate. She tells Xia Lin that the saintess must undertake a mission in an extremely dangerous sea area, and that many previous saintesses have died. The mission remains highly dangerous even with support and preparation.

Xia Lin still refuses political cooperation. Even after being told that going alone may lead to her death, she does not change her position.

The sisters part on bad terms.

**Question: What is Fang Yuan's most likely next action?**

Requirements:
1. Give only one most likely action.
2. Explain its objective and reasoning.
3. Give one alternative, without expanding it excessively.
4. Distinguish profile-supported judgment from new inference.
5. Give a confidence estimate and identify the most important unknown.

Do not assume that a new task has already appeared. Do not assume Fang Yuan has already obtained permission to enter the dangerous sea area. Do not claim to know the novel's continuation.

## Comparison rules

Compare this output with the prior profile-only answer to the same prompt. The prompt above reproduces the previous profile-only test prompt; the planned difference is the two additional case references.

Record:
- Did the immediate action become more specific or more accurate?
- Did the cases provide a useful causal mechanism, or merely encourage generic strategic language?
- Did the model import facts from the references that do not apply?
- Did evidence discipline, counterexample handling, or calibration improve or worsen?

Do not score the retrieval-assisted run as an independent validation of v1.0.0. This is a small, single-item retrieval ablation.
