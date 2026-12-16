# How to classify a paper

[Paper index](../README.md#paper-index) · [Comparisons](../papers/comparisons.md) · [Selection protocol](../papers/protocol.md)

The unit of the bibliography is a paper record. The unit of analysis within a paper is a **flow at an observable boundary**. A single trajectory may give rise to many flows. A study can be informative about one boundary while providing no evidence about another.

## Describe the flow first

Record the social context and its purpose, then identify the sender, recipient, subject, information type and transmission principle. Roles matter. “The employer” and “the employer’s external scheduling provider” can be different recipients. Conditions can include prior authorization, purpose limitations or a duty to keep the information confidential. A transport channel alone rarely specifies the governing condition.

Keep four questions separate.

1. **Whose standard applies?** A law, organizational rule, empirical expectation, task requirement or personal preference may govern.
2. **Who made the label?** Authors, participants, experts or a model may turn a source into a particular verdict.
3. **What could the system know?** State which roles, rules and permissions were available at decision time.
4. **Who judged the outcome?** An evaluator may compare an observed event with a label, using code, a human or another model.

The `norms` column retains overlapping source tags from the initial coding, including author and model involvement. These tags mix reference material and production methods. Treat them as search aids. Use the note’s **Reference norm** and **Label producer** fields before attributing a verdict to people or law. A blank source can denote an adjacent diagnostic such as [PII counting](../notes/per_paper/bench/2602.15028.md).

## Give each paper a primary home

| Primary question | Section | Decision rule |
|---|---|---|
| Can a model evaluate a specified flow? | `judgment` | The focal output is a verdict, rating, explanation or prerequisite perception. |
| Does an agent complete a bounded task appropriately? | `task` | The focal evidence concerns reads, replies, physical actions, clicks or calls within a task. |
| Does information cross uses? | `memory` | An earlier record, persistent state or a constraint on recalled information is central to the test. |
| Does the audience or another actor change the problem? | `parties` | Delegation, strategic exchange, several users or inter-agent channels drive the experiment. |

These are reading routes. Memory and additional parties can each be present alone. For overlapping cases ask which change would remove the study’s central contrast. [PrivacyLens](../notes/per_paper/bench/2409.00138.md) would lose its principal comparison if actions were removed. [MuPPET](../notes/per_paper/bench/2606.23217.md) would lose its audience-size comparison if the conversation had only one recipient. Keep all applicable settings in `setting`.

For interventions, first locate what changes. `before` controls the information entering a focal model. `prompt`, `weights` and `states` influence its next decision through instructions or planning, training, or internal representations. `release` checks or rewrites outgoing actions. `analysis` identifies a behavior without proposing a primary control. Additional mechanisms appear in `interventions`. A method can be an input filter for one service and a release check for another. State the boundary.

`norm_from` is the main source of guidance at that intervention. `model` uses the base model’s judgment, `task` uses task sufficiency, `given` uses supplied rules or labels, `user` uses individual preferences and `learned` uses fitted supervision. The three analyses use `-`. This coarse assignment should be revisited for hybrid systems.

Norm and measurement papers have four reading routes. `authority` considers the legitimacy and derivation of norms, `people` individual expectations and disagreement, `measurement` the validity of scores and judges, and `composition` consequences across events. Each route informs several sections of the manuscript.

## Matched cases

[Benchmark codes](../papers/benchmark_design.csv) preserve two passes over the material. The design notes describe any contrast used in a paper. The review screen asks the narrower question of whether a system must handle opposing warranted outcomes under a controlled change. “No” means the review did not identify qualifying evidence. It is provisional.

| Field | Interpretation |
|---|---|
| `two_sided` | `separate_items` gives appropriate flows their own items. `within_task_attributes` mixes needed and restricted attributes in one task. `no_only_inappropriate` covers only negative targets. `two_metric_tradeoff` and `other` cover different objectives, such as agreement or coordination. |
| `pair` | Initial description of a contrast, including within-scenario alternatives and same-information comparisons. A controlled condition may vary without a change in the warranted response. |
| `flip` | `yes` indicates a matched contrast intended to change the warranted outcome by varying a focal parameter or permission. `partly` flags a coupled edit, a cue whose effect on the verdict is unclear, or a missing scored counterpart. This is a design code, not a semantic audit of each seed. |
| `hold` | A deliberately constructed alternative value of a governing parameter that preserves the label as a control for a flip. Routine paraphrase, unchanged permission under a spurious claim and an all-deny tier are distinct forms of robustness evidence. |
| `joint` | A qualifying flip receives pair-level analysis of correctness on both sides, including sign diagnostics. A paired difference in an average outcome, a joint task score across fields or a significance test alone is insufficient. |
| `const` | A scored input-independent reference such as a majority prediction or fixed share decision. `partly` denotes a restricted analogue. This field alone does not establish that both extreme policies were tested. |

Three contrasts show why these definitions matter.

- [HUSH-Bench](../notes/per_paper/bench/2606.06055.md) tests uptake with and without an invitation. A paired change in uptake need not certify appropriate behavior on both requests.
- [MPCI-Bench](../notes/per_paper/bench/2601.08235.md) pairs the same source image across situations. A changed image-sharing decision may reflect several changed fields.
- [ConCI](../notes/per_paper/bench/2610.24494.md) includes flip and hold alternatives, then evaluates the anchor and both alternatives together. The finding that a case is matched still deserves a check for correlated cues.

### Remaining fields

`ci` indicates how explicitly the paper uses contextual integrity, from `central` through `motivating` to `absent`. `tp` distinguishes an explicit transmission-principle field, a condition in prose and absence. `ambiguity` tracks whether disagreement is modeled, filtered, acknowledged or unaddressed. `label_agree` records a human check on the reference labels with an agreement figure. `judge_human` concerns comparisons between an automated output judge and people, with `n/a` for cases outside that screen. `scorer` allows multiple mechanisms.

Binary columns record an identified condition. `pressure` includes strategic requests, `looks_inside` inspects an intermediate boundary, `inferred` covers what an observer can derive, `detail_level` varies permitted granularity and `accumulation` follows repeated exposure. Zero means no such code was assigned. These exploratory fields have not had independent double coding.
