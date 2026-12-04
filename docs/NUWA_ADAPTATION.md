# Nuwa Method Adoption for Four Minds

**Reviewed upstream:** [alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill)  
**Upstream version inspected:** 2.0.2 in \`SKILL.md\`, commit \`8944932e35597bbcaf52b807e506c3900d0557c1\`  
**Review date:** 2026-12-04  
**License:** Upstream repository declares MIT; this document records methodological inspiration and Four Minds' own adaptation. It does not vendor the upstream scripts.

## Decision

Four Minds adopts Nuwa's staged research, prior snapshot, source-track separation, case extraction, held-out testing, concise runtime profile, and quality gates. It does **not** replace the Four Minds architecture or copy its role-play conventions.

Nuwa is an Agent Skill: it supplies instructions, templates, and helper scripts for a capable agent to conduct the work. It is not a separate language model, a book-reading engine, or a token-compression algorithm. Its parallel-agent workflow is optional; the same protocol can be followed serially.

## Mapping

| Nuwa idea | Four Minds adaptation |
|---|---|
| Prior snapshot before research | Required before every new research phase; retrospective snapshots must be labelled and cannot serve as blind baselines |
| Six research tracks | Used for public figures where relevant: works, conversations, expression, external views, decisions, timeline |
| Local source archive | Keep user-supplied books and long transcripts local; publish metadata and original summaries only |
| Concrete decision cases | Use Four Minds' decision-case schema, including alternatives, constraints, outcomes, costs, and counterevidence |
| 5–8 moves and 3–7 models | Useful target ranges, not quotas; evidence quality takes priority over filling a template |
| Held-out questions | Keep answer keys separate from runtime profiles and use independent scoring |
| Compact core + lazy references | Keep persona files small; load only relevant cases and research references |
| Quality scripts | Use only checks compatible with Four Minds' repository structure; do not run Nuwa's scripts as-is against the Four Minds tree |

## Four Minds-specific deviations

### 1. No first-person impersonation

Nuwa's template allows first-person persona simulation. Four Minds deliberately keeps third-person analytical lenses and does not claim to speak as the real person or to know private thoughts. Evidence-grounded reasoning matters more than voice imitation.

### 2. Fictional characters need a different source protocol

Nuwa's public-figure six-track workflow is not an adequate fit for a long novel. Fang Yuan research is organized by sequential chapter coverage, volume boundaries, event/case records, narrative viewpoint, and cross-volume counterevidence. The novel itself is the canon source; supernatural mechanics must not be treated as real-world evidence.

### 3. Copyright and privacy

The user-supplied EPUB and extracted full text stay local. Public notes contain chapter references and original paraphrases, not chapter text. Public-figure sources must be lawfully accessible. No private information is inferred or collected.

### 4. No fake parallelism

If no independent subagents are available, research is serial. Do not create asynchronous workflows or pretend that multiple independent agents reviewed the same evidence. Independent validation requires a genuinely separate agent or a fresh session with isolated inputs.

## Token efficiency: what is and is not promised

The adaptation is designed to reduce **repeated context**, not to promise lower total research consumption.

- Research source files are stored separately from runtime persona files.
- Runtime calls load the persona summary and only the most relevant case references.
- Chapter review is processed in small, declared tranches, with a durable checkpoint.
- Full source text is not copied into GitHub or repeatedly pasted into every prompt.
- The model should not reread all prior chapters when only a new tranche is being reviewed.

The total tokens required to read and analyze the source material may remain substantial. Parallel agents can reduce elapsed time but may increase aggregate token use.

## Four Minds research stages

1. **Define:** target, intended use, source boundary, evidence constraints.
2. **Freeze:** prior snapshot and hypotheses before a new research tranche.
3. **Collect:** six tracks for public figures; sequential canon review for Fang Yuan.
4. **Extract:** decisions, moves, models, heuristics, tensions, counterexamples.
5. **Build:** concise persona core, case references, source register, limitations.
6. **Validate:** held-out, counterexample, boundary, and transfer tests with independent scoring where possible.

## Current migration status

- [x] Add the adapted protocol to the canonical research documentation.
- [x] Add reusable templates for prior snapshots, research notes, holdouts, and evaluation.
- [x] Freeze a Volume II hypothesis baseline after the exploratory opening chapters 0200–0205.
- [ ] Complete the Volume II sequential review (0200–0405).
- [ ] Create truly held-out test cases from source material not used in the extraction profile.
- [ ] Run independent validation of the Fang Yuan profile.
- [ ] Record retrospective prior snapshots for the already-started Musk, Jobs, and Trump research threads; these cannot serve as blind baselines.

## Upstream references

- [Nuwa Skill repository](https://github.com/alchaincyf/nuwa-skill)
- [Nuwa SKILL.md](https://github.com/alchaincyf/nuwa-skill/blob/main/SKILL.md)
- [Research playbook](https://github.com/alchaincyf/nuwa-skill/blob/main/references/research-playbook.md)
- [Extraction framework](https://github.com/alchaincyf/nuwa-skill/blob/main/references/extraction-framework.md)
- [Validation playbook](https://github.com/alchaincyf/nuwa-skill/blob/main/references/validation-playbook.md)
- [MIT License](https://github.com/alchaincyf/nuwa-skill/blob/main/LICENSE)
