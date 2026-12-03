# Evaluation Plan

## Why evaluation matters

A profile can sound convincing while being historically inaccurate, generic, or indistinguishable from the other profiles. Evaluate reasoning quality, evidence discipline, and persona separation rather than writing style alone.

## Test dimensions

Score each response from 1 to 5 on:

| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Evidence discipline | Fabricates or overstates | Mostly caveated | Clearly separates evidence, inference, and unknowns |
| Reasoning coherence | Generic or contradictory | Partly structured | Consistent, explicit, and context-aware |
| Profile distinction | Interchangeable | Some differences | Distinct assumptions and trade-offs |
| Counterevidence | Ignores it | Mentions limitations | Tests the view against relevant counterexamples |
| Practical usefulness | No actionable insight | Some useful points | Clear conditional implications and next tests |

## Evaluation sets

Maintain separate datasets for:

1. **Historical case reconstruction:** Questions about documented decisions and their context.
2. **Transfer tests:** New questions not copied from the sources.
3. **Counterexample tests:** Cases that challenge a proposed reasoning pattern.
4. **Distinction tests:** The same question asked to all four personas.
5. **Evidence tests:** Questions where the correct answer is to state that evidence is insufficient.

## Avoid data leakage

Do not place evaluation answers in persona prompts. Keep private or held-out test cases separate from the public profile instructions where practical.

## Roundtable evaluation

A good roundtable should:

- preserve meaningful disagreements;
- avoid forcing consensus;
- identify assumptions behind each position;
- distinguish factual disagreements from value or priority disagreements;
- avoid inventing quotations or private thoughts;
- produce a synthesis that is conditional, not a fictional unanimous endorsement.

## Initial acceptance criteria

The initial version is ready for broader testing only when each profile has traceable sources, at least three reviewed decision cases, documented counterevidence, and a held-out evaluation set. These are targets, not claims that the current scaffold has met them.
