# Evaluation Plan

## Why evaluation matters

A profile can sound convincing while being historically inaccurate, generic, or indistinguishable from the other profiles. Evaluate evidence fidelity, reasoning quality, uncertainty handling, and profile distinction—not writing style alone.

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

1. Prepare two answering agents using the same model: one reads only the runtime profile and relevant casebook; the other reads no project files.
2. Give both the same questions and constraints. Prevent either from seeing the holdout answer key.
3. Remove identifying boilerplate from both answer sets.
4. Give the anonymized answers and independent evidence to a separate scoring agent. The scorer must not use the persona profile as the ground truth.
5. Score factual alignment, relevant case use, counterevidence, uncertainty, and task usefulness. Record fabricated facts or quotations separately; confirmed fabrication is a critical failure.
6. Preserve ties and inconclusive results. A small score gap is not evidence of improvement.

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
