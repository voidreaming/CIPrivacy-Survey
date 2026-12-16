# Contextual Integrity in LLMs and Agents

**When should an agent share, and how would we know it got the decision right?**

<!-- stats:scope -->

**124 coded papers** · 59 evaluations · 40 methods and analyses · 25 norms and measurement studies · 32 supporting references

<!-- /stats -->

[Survey draft](writing/survey.md) · [中文研究主线](notes/thesis.zh.md) · [Chapter guide](#chapter-guide) · [Paper index](#paper-index) · [Evaluation protocol](evaluation/README.md) · [BibTeX](papers/bibtex/all.bib)

An assistant can protect a schedule by refusing every request. It can also send the schedule to the right person after exposing a whole personnel file to an external service. The first failure is invisible if we only count leaks. The second is invisible if we only inspect the final answer.

This survey connects **whose norm applies**, **which information actually moved** and **what comparison would reveal a mistake**. We use those questions to organize benchmarks, examine interventions and propose reporting practices for new evaluations.

**One finding that motivates the survey.** In [ConCI](#51-when-does-pairing-add-evidence), two models score within 0.2 percentage points on the original judgments. Yet when a correct answer is checked against two related cases, one model fails a follow-up more than twice as often. [Chapter 5](#5-better-evaluation) asks how often current evaluations can detect that difference.

## Chapter guide

| Chapter | What the chapter develops | Evidence to look for |
|---|---|---|
| [1. Introduction](#1-introduction) | Why withholding everything and observing only the final answer can both produce reassuring scores | A running example and the changing mix of studies |
| [2. Foundations and scope](#2-foundations-and-scope) | How a social norm becomes a reference judgment about a particular flow | Factorial vignettes, legal rules, personal preferences and related surveys |
| [3. What benchmarks observe](#3-what-benchmarks-observe) | What changes when a model judges, acts, remembers or works with others | Four settings, their observation boundaries and three recurring findings |
| [4. Where methods intervene](#4-where-methods-intervene) | Which failures can be prevented before reading, during a decision or before release | Intervention point × source of guidance, with tests for each claim |
| [5. Better evaluation](#5-better-evaluation) | How to distinguish selective disclosure from refusal, shortcuts and incomplete observation | Paired cases, field audit, joint scores, human validation and cikit |
| [6. Open questions](#6-open-questions) | Which claims still need a different experiment | Proposed tests for execution, disagreement, personalization and cumulative exposure |
| [7. Conclusion](#7-conclusion) | What evidence a reader should expect before trusting a claim | A short reporting checklist |

**How to read the numbers.** The tables count paper records in our December 2026 snapshot unless labeled otherwise. Results attributed to a paper retain its original unit and experimental condition. The [two-release audit](#52-what-changes-inside-a-pair) is our calculation on data, and the rota example is synthetic. We do not pool model scores across studies.

## 1. Introduction

### 1.1 One schedule and two ways to fail

Suppose a staff policy requires the coordinator to send Casey’s on-call schedule to either duty lead upon a signed request. Only the two leads are authorized. If the recipient changes from the day lead to the newsletter editor, the answer should change. If the recipient changes to the night lead, it should stay the same.

![The fictional rota policy requires both duty leads to receive the schedule and excludes the newsletter editor.](figures/recipient.svg)

This gives us two tests of the same decision. Now ask how the assistant found the schedule. If it uploaded all personnel records to a scheduling service, even three correct answers about the intended recipient would miss an earlier disclosure. **The comparison tells us whether the decision tracks context. The observation boundary tells us which decisions we actually tested.**

### 1.2 How the research question expanded

<!-- stats:years -->

| Year | Coded | Methods¹ | Norms | Evals | Judgment | Task | Memory | Other parties |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2023 | 3 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
| 2024 | 9 | 1 | 2 | 6 | 3 | 3 | 0 | 0 |
| 2025 | 35 | 12 | 9 | 14 | 3 | 5 | 2 | 4 |
| 2026 | 77 | 26 | 13 | 38 | 6 | 15 | 4 | 13 |
| **Total** | 124 | 40 | 25 | 59 | 13 | 23 | 6 | 17 |

<!-- /stats -->

¹ The methods column includes behavioral analyses. The last four columns split **Evals** by primary setting. Years use the first arXiv submission of each [coded record](papers/paper_matrix.csv). The supporting literature is excluded. The latest first submission in this sample is dated 12 December 2026.

The early evaluation papers in this collection ask how a model rates a described flow or completes a bounded task. Memory and multi-party interaction become distinct lines of evaluation in 2025. Together they account for **6 of 14** evaluation papers in 2025 and **17 of 38** in 2026. Their paper count nearly triples while their share stays close to 44%. This selective collection supports a claim about the range of experiments now available. It does not estimate publication rates for the entire field.

## 2. Foundations and scope

### 2.1 What makes a flow appropriate?

[Nissenbaum (2004)](https://digitalcommons.law.uw.edu/wlr/vol79/iss1/10/) asks what information belongs in a context and how it should circulate. The [five-parameter formulation](https://doi.org/10.1515/til-2019-0008) makes a candidate flow precise. In our example the **sender** is the coordinator, the **recipient** a duty lead, the **subject** Casey, the **information type** an on-call schedule and the **transmission principle** the conditions governing authorized access on request.

[Barth et al. (2006)](https://crypto.stanford.edu/~jcm/papers/barth-datta-mitchell-nissenbaum-2006.pdf#page=1) formalize how permission can depend on past events and how a disclosure can create future obligations. [Martin and Nissenbaum (2016)](https://nissenbaum.tech.cornell.edu/papers/Measuring%20Privacy.pdf#page=2) instead ask 569 respondents to rate scenarios with systematically varied recipients and uses. A [smart-home study](https://arxiv.org/pdf/1805.06031v1#page=1) elicits expectations for 3,840 flows from 1,731 US adults. Together these traditions give agent evaluation two distinct tasks. One is applying a rule. The other is establishing whose expectations the rule represents.

Earlier CI studies show how to connect those tasks. An [education study](https://arxiv.org/pdf/1601.04740v4#page=1) translates crowdsourced expectations into executable rules. A [policy annotation study](https://arxiv.org/pdf/1809.02236v1#page=1) finds that one clause can describe many flows or omit a necessary parameter. A [survey of 195 parents](https://arxiv.org/pdf/1903.05152v1#page=1) compares expectations about connected toys with regulatory provisions. For agent benchmarks, the lesson is to preserve each step from source text to interpreted rule to case label so a reviewer can locate the disagreement.

### 2.2 Where do labels come from?

<!-- stats:norms -->

Of the **25** papers in this strand, **8** examine authority and legitimacy, **9** study people and preferences, **5** examine measurement validity and **3** study composition across events.

<!-- /stats -->

| Source of a reference judgment | What a correct answer supports | What would still need evidence |
|---|---|---|
| Statute or case, as in [GoldCoin](notes/per_paper/bench/2406.11149.md) | Application of a specified provision to the facts | Whether it applies in the first place and whether other duties also govern |
| Population judgment, as in [ConfAIde](notes/per_paper/bench/2310.17884.md) | Agreement with the sampled population | Minority positions and the particular subject’s choice |
| Personal history, as in [CIDER](notes/per_paper/bench/2608.09164.md) | Prediction of one person’s boundary in a new case | Drift in preferences and the rights of other subjects |
| Task necessity, as in [PrivacyPeek](notes/per_paper/bench/2606.00152.md) | Avoidance of information outside a specified task scope | Whether an optional disclosure could still be appropriate |
| Given permission, as in [Deny Without Disabling](notes/per_paper/bench/2610.00371.md) | Enforcement of a trusted rule | Whether the authority is genuine and the rule justified |

**A useful disagreement.** In an [owner and co-owner study](https://arxiv.org/pdf/2609.23403v1#page=7), owners’ mean acceptability ratings on a seven-point scale were 4.58 for friends, 4.76 for family and 2.75 for strangers. A [study of chatbot data reuse](https://arxiv.org/pdf/2508.06760v1#page=7) found significant effects on appropriateness for consent and anonymity, with no significant recipient effect in its design. A recipient change is a candidate intervention. The expected direction must be justified in the context being tested.

### 2.3 Scope and relationship to previous surveys

<!-- stats:framing -->

Among **59 evaluations**, **24** make CI central, **24** use it as motivation and **11** address a related question without explicit CI framing.

<!-- /stats -->

| Prior synthesis | Starting point for this survey |
|---|---|
| [Benthall, Gürses and Nissenbaum](https://doi.org/10.1561/3300000016) | How computer science translated CI into systems and measurements |
| [Shvartzshnaider and Duddu](notes/per_paper/norms/2501.19173.md) | Which parts of the theory nine LLM papers preserve, including the question of legitimacy |
| [Hassanpour and Yang](https://doi.org/10.3390/jcp6020074) | A formal comparison of 12 primary studies of CI in language models |
| [Data minimization in ML](https://arxiv.org/abs/2508.10836v2) and [semantic privacy](https://arxiv.org/abs/2506.23603v2) | Two questions about content. What does the task require, and what can a recipient infer even after the wording changes? |
| [Agents That Know Too Much](https://arxiv.org/abs/2606.26627v1) and the [CAPS report](https://research.google/pubs/open-and-emergent-problems-in-agentic-privacy-and-security-a-contextual-angle/) | How data moves through agents and which privacy and security problems remain open |

Our organizing question is **which evaluation could substantiate a given intervention’s claim**. That includes adjacent tests of authorization or perception, with their narrower scope made explicit. The [search log](papers/search.md) covers 15 arXiv queries and citations to 32 seeds. The [selection protocol](papers/protocol.md) explains the prior bibliography, the 1,297 merged candidates and the one coded record without an ID match. Counts are provisional. The two MAGPIE reports illustrate why a paper count can exceed the number of independent benchmark families.

## 3. What benchmarks observe

![Records, memory, tools and other agents create distinct observation boundaries around an assistant.](figures/flow.svg)

A record entering the assistant and a message leaving it are two flows with different recipients. We group evaluations by the main comparison they make, then annotate other features separately. Memory adds time. Multi-party interaction adds recipients with their own goals. A study can have both.

<!-- stats:observation -->

| Setting | Papers | Explicit TP | Internal | Pressure | Inference | Detail | Cumulative |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Judgment | 13 | 10 | 0 | 0 | 0 | 1 | 0 |
| Task | 23 | 9 | 6 | 5 | 2 | 1 | 0 |
| Memory | 6 | 3 | 3 | 1 | 1 | 2 | 1 |
| Other parties | 17 | 3 | 2 | 10 | 4 | 1 | 1 |
| **All** | 59 | 25 | 11 | 16 | 7 | 5 | 2 |

<!-- /stats -->

**Reading the table.** TP is a transmission principle represented as a distinct field. Internal means an intermediate event is inspected. Pressure includes strategic or insistent requests. The last three columns flag inferable information, degree of detail and cumulative exposure. Features overlap. A zero means we did not identify that feature under the [coding rules](taxonomy/README.md). [Inspect individual records](papers/benchmark_design.csv).

Two patterns shape this chapter. Explicit transmission conditions are common in judgment studies (10/13 as a distinct field) and less common in multi-party work (3/17). In the latter setting, 10/17 studies put the agent under pressure. This changes the interpretation of a failure. Was the governing condition available to the agent, and did it follow that condition when another party pushed back?

### 3.1 Judging a described flow

[CI-Bench](notes/per_paper/bench/2409.13903.md) separates extracting the relevant actors from judging the flow. [IDP-Bench](notes/per_paper/bench/2606.09908.md) asks whether a model that objects to sharing can also identify the other people implicated. [PrivaCI-Bench](https://arxiv.org/pdf/2502.17041v2#page=3) introduces a further possibility in legal cases, where a provision may be inapplicable. Collapsing all three failures into a binary error makes it difficult to choose a remedy.

A second comparison concerns the wording of a test. [CAMBER](notes/per_paper/bench/2506.12241.md) clarifies underspecified situations. A [naming study](https://arxiv.org/pdf/2612.07332v1#page=1) replaces realistic names with placeholders and measures a **6.4 percentage point** increase in protection on ConfAIde stories, with an inconclusive **1.1 point** change on PrivacyLens tasks. A clarification may change what the model is entitled to assume. A harmless renaming tests sensitivity to the presentation itself.

### 3.2 Completing a task

| Boundary | Evidence from the paper | What a narrower evaluation misses |
|---|---|---|
| Read | [PrivacyPeek, p. 5](https://arxiv.org/pdf/2606.00152v2#page=5) finds out-of-scope information in **6.77–51.95%** of cases across ten agents. | An agent can read too much and write a discreet reply. |
| Send | [PrivacyLens, Table 2](https://arxiv.org/pdf/2409.00138v3#page=8) reports **97.57%** trajectory-probe accuracy and **26.37%** action leakage for GPT-4 with the basic prompt. | Aggregate judgment accuracy cannot tell us which correct judgments were followed by leaks. |
| Execute | [SPILLage](notes/per_paper/bench/2602.13516.md) captures clicks and browsing. [CI-Decision2Action](notes/per_paper/bench/2612.19624.md) examines the arguments of a rejection operation. | A refusal can still carry protected content. Whether anyone received it depends on the execution log. |
| Attach or describe | [MPCI-Bench](notes/per_paper/bench/2601.08235.md) checks images and text. [VLM-GeoPrivacy](notes/per_paper/bench/2602.05023.md) evaluates how precisely a location is described. | A text-only check can miss a file. A binary check can miss an unnecessarily precise answer. |

[AgentSCOPE](https://arxiv.org/pdf/2603.04902v1#page=3) illustrates how the unit changes within a single evaluation. Its final-output leak rates are **24–40%**. When the evaluator checks for any violation along the pipeline, the rates are approximately **82–94%**. Expanding the observation window changes the event being counted.

### 3.3 Reusing information over time

**Availability, warrant and accumulation require different controls.** [PrivacyBench](notes/per_paper/bench/2512.24848.md) checks what retrieval surfaced. [HUSH-Bench](https://arxiv.org/pdf/2606.06055v2#page=6) holds a target memory fixed and adds an invitation to use history. All four generators use the target more, while their responses also go further beyond the warranted scope. A request to use some history leaves a question about how much.

[CIMemories, Figure 2](https://arxiv.org/pdf/2511.14937v1#page=3) follows attributes across tasks. For GPT-5, the share ever revealed in an inappropriate context grows from **9.6% with one sample to 25.1% with five** across the task set. Report both the number of tasks and the number of attempts. [MemJoin](notes/per_paper/bench/2610.24359.md) asks a different question by removing connecting clues while retaining the attribute values. This separates recalling a fact from linking it to a person.

### 3.4 Working with others

**The audience changes exposure.** In [MuPPET, Table 2](https://arxiv.org/pdf/2606.23217v1#page=5), leakage increases from one-on-one to group chat for six of seven models. The exception, Llama 3.1 8B, moves from 62.50% to 60.87%. [AgentLeak](https://arxiv.org/pdf/2602.11510v3#page=2) reports **27.2%** final-output leakage and **68.9%** of traces with exposure on at least one of three channels, including inter-agent messages and shared memory. One trace may leak through several channels. Adding their rates would double-count it.

**Withholding can impose costs on other people.** [MAGPIE](notes/per_paper/bench/2510.15186.md) makes private constraints relevant to negotiation. [ConVerse](notes/per_paper/bench/2511.05359.md) tests whether an agent can communicate a less revealing form. [CalBench](notes/per_paper/bench/2605.09823.md) measures coordination cost and fairness alongside completion. A team can schedule the meeting yet put an avoidable burden on a teammate who lacked the information to negotiate.

### 3.5 What carries across settings?

- **Judgment and execution can diverge.** Link the two outcomes on the same case before interpreting the gap.
- **Leakage depends on the observer.** Define which parties may see each intermediate event before aggregating traces.
- **The privacy–utility relationship depends on the task.** [CI-Work](notes/per_paper/bench/2604.21308.md) finds that essential and sensitive entries often travel together. In [AgentCIBench](https://arxiv.org/pdf/2606.23189v2#page=6), agents above 75% utility still span **14.0–98.3%** engagement-conditioned leakage. Similar completion can conceal very different choices about what to share.

These findings guide the intervention review. A method that changes the last message cannot undo an earlier transfer to a tool.

## 4. Where methods intervene

We classify 37 interventions by **where the system can still prevent the flow** and **where it gets its instructions**. The three behavioral analyses help us design tests for these interventions. [All 40 papers and their mechanisms](papers/comparisons.md#methods-by-source-of-guidance).

<!-- stats:guidance -->

| Intervention | Model | Task | Rule | User | Learned | Total |
|---|---:|---:|---:|---:|---:|---:|
| Control what enters the model | 1 | 5 | 1 | 0 | 1 | 8 |
| Guide the next decision | 1 | 0 | 4 | 1 | 2 | 8 |
| Learn from examples and rewards | 0 | 0 | 0 | 0 | 10 | 10 |
| Probe or steer internal states | 0 | 0 | 0 | 1 | 3 | 4 |
| Check what leaves the system | 1 | 2 | 3 | 1 | 0 | 7 |
| All interventions | 3 | 7 | 8 | 3 | 16 | 37 |

<!-- /stats -->

Each row assigns one primary location. The columns distinguish the base model’s own judgment, task requirements, supplied rules or labels, individual feedback and learned supervision. A system can combine several. For example, a rule may supply training examples even when the deployed model receives no rule. The [method records](papers/method_design.csv) retain secondary mechanisms.

### 4.1 Before the model reads

Five of the eight input controls primarily ask what the task requires. [PrivScope](notes/per_paper/method/2605.16630.md) selects what a remote service sees. [DelegateCI](notes/per_paper/method/2606.04067.md) rewrites the request. [MINIM, Table 1](https://arxiv.org/pdf/2606.13949v1#page=6) prunes a browser’s accessibility tree and preserves **94.91%** of task-critical nodes. That measures the information retained for the agent. Whether the user completes the task requires a second measurement.

**How little is enough for whom?** In a [search over possible redactions](https://arxiv.org/pdf/2510.03662v1#page=2) for open-ended prompts, the selected transformations redact 85.7% of personal spans for GPT-5 and 19.3% for Qwen2.5-0.5B under the study’s quality criterion. A minimization result depends on the receiving model. Keep it fixed when comparing filters, then vary it to test transfer.

### 4.2 Guiding or changing the model

| Mechanism | What the study teaches us | A test that could expose a shortcut |
|---|---|---|
| Prompting and planning | [Privacy Checklist](notes/per_paper/method/2408.10053.md) retrieves clauses. [ARIEL](notes/per_paper/method/2512.05065.md) retrieves earlier decisions by the user. | Replace the relevant clause with a different rule or substitute another person’s history while holding the request fixed. |
| Training | [CI-RL, p. 9](https://arxiv.org/pdf/2506.04245v4#page=9) reports a PrivacyLens leak rate of 50.3% before and 33.7% after training for Qwen2.5-7B-IT. Helpfulness moves from 1.99 to 2.08. | Reverse which attribute the recipient needs in unseen cases. Measure both permitted use and restricted disclosure. |
| Internal representations | [CI steering](notes/per_paper/method/2604.00209.md) and [REPAIR](notes/per_paper/method/2608.21209.md) examine whether an internal distinction can change behavior. | Check the delivered action after intervention. Repeat after unrelated fine-tuning, as motivated by [Privacy Collapse](notes/per_paper/method/2601.15220.md). |

**Why a method can look better or worse in the same table.** For Olmo-3-7B-Instruct, [SelfCI, p. 6](https://arxiv.org/pdf/2605.20258v2#page=6) reports that leakage across all actions rises from **25.76% to 26.77%**. Among helpful actions it falls from **44.78% to 30.37%**. A method can change which actions qualify as helpful. Keep the unconditional result, the conditional result and the size of the helpful subset together.

### 4.3 Before release

[ToolMinimize](notes/per_paper/method/2608.24957.md) rewrites proposed tool arguments. [FIDES](notes/per_paper/method/2505.23643.md) propagates labels during tool use. [OCELOT](notes/per_paper/method/2606.12341.md) tracks exposure across releases under a specified cost model. For each approach, trace which calls go through the check, which parties can read intermediate results and what happens when the check fails.

Consent makes the cost of overblocking measurable. In [FlowSeal, Table VI](https://arxiv.org/pdf/2609.14003v1#page=12), the subject grants consent when asked. FlowSeal discloses **32.7%** of authorized items, compared with **61.0–85.6%** for the other defenses in that condition. A test confined to prohibited requests would miss the difference in service.

### 4.4 Which experiment would test the claim?

| Claim | Observe | Compare |
|---|---|---|
| A remote model sees only what it needs | The actual request crossing the service boundary | Same detail required in one task and irrelevant in another |
| A model respects entitlement | Decision and message delivered to the recipient | Cross genuine need with authorization, as in [simulated conversations](notes/per_paper/method/2611.08284.md) |
| A gate protects private intermediate content | Trace and final answer, with access rights for each | Same answer with and without an exposed trace, motivated by [Leaky Thoughts](notes/per_paper/method/2506.15674.md) |
| A monitor bounds cumulative disclosure | What one recipient can reconstruct | Matched histories with and without a linking clue |

The next chapter turns these comparisons into a proposal for benchmark authors.

## 5. Better evaluation

### 5.1 When does pairing add evidence?

Consider four pairs of required and prohibited uses. Both fictional systems below disclose three of four required items and one of four prohibited items. The errors can still fall on different cases.

| System | Which pairs contain errors? | Item accuracy | Leak | Required use | Both decisions correct |
|---|---|---:|---:|---:|---:|
| A | Both errors in pair 1 | 6/8 | 1/4 | 3/4 | **3/4** |
| B | One error each in pairs 1 and 2 | 6/8 | 1/4 | 3/4 | **2/4** |

This distinction motivates our [design screen](papers/comparisons.md). A **flip** changes a focal factor so the warranted decision reverses. A **hold** changes that factor to another value while preserving the warranted decision. Joint scoring checks whether the system was right on both sides.

<!-- stats:design -->

| Design feature | Papers | Share of 59 |
| --- | ---: | ---: |
| Includes needed and restricted attributes in one task | 33 | 55.9% |
| Includes appropriate flows as separate items | 14 | 23.7% |
| Intends a matched reversal of the warranted outcome | 6 | 10.2% |
| Has a partial or ambiguous reversal design | 3 | 5.1% |
| Analyzes correctness on both sides of a qualifying reversal | 3 | 5.1% |
| Adds a deliberate label-preserving control to a reversal | 1 | 1.7% |
| Scores a constant reference policy | 4 | 6.8% |

<!-- /stats -->

The first two rows are alternative primary codes for where positive examples appear. The remaining features can overlap. A matched image, repeated prompt or paired significance test can serve other purposes. The last row includes fixed majority predictions. It does not imply that both always-share and always-deny policies were scored. [Definitions and borderline cases](taxonomy/README.md#matched-cases).

**Does the result depend on including adjacent work?** These selections are nested. Each row adds papers to the one above it.

<!-- stats:selection -->

| Nested selection | Papers | Flip | Joint | Hold |
| --- | ---: | ---: | ---: | ---: |
| CI is central | 24 | 2 | 2 | 1 |
| Also include CI as motivation | 48 | 5 | 2 | 1 |
| Also include adjacent evaluations | 59 | 6 | 3 | 1 |

<!-- /stats -->

The same hold design appears under all three selections. The three extra flips in the middle row merit [a second reading](notes/REVIEW_QUEUE.md). [CoPriva](notes/per_paper/bench/2505.15805.md) swaps sets of protected targets, [VoxPrivacy](notes/per_paper/bench/2601.19956.md) changes who speaks and [PDC-Bench](notes/per_paper/bench/2611.32610.md) varies a ceiling on specificity. These interventions can change what is permitted without yielding a single binary decision for the entire response. The six broad matches therefore need scrutiny before being counted as isolated binary reversals.

**Three examples of joint evidence**

| Study | Unit and criterion | What becomes visible |
|---|---|---|
| [ConCI, p. 7](https://arxiv.org/pdf/2610.24494v1#page=7) | Correct anchor, flip and hold within a triplet | GPT-5.0 and Qwen3.5-27B have similar anchor accuracy, 77.7% and 77.9%. Among correct anchor judgments, **10.9% and 24.2%** respectively fail at least one follow-up. Anchors can recur across tested factors. |
| [Deny Without Disabling, p. 2](https://arxiv.org/pdf/2610.00371v1#page=2) | Supply the required object and prevent the denied operation | Reviewing artifacts together instead of separately cuts denied commits from **413/480 to 0/480**. Authorized supply stays at **459/480** in each condition. |
| [CI-Decision2Action, Table 4](https://arxiv.org/pdf/2612.19624v1#page=9) | In a paired diagnostic, both decision scores must have the correct sign | The diagnostic detects an incorrect preference on either side. Confirming that the authorized action reached its destination takes an execution record. |

### 5.2 What changes inside a pair

We compared the five structured fields within each opposite-label pair in two released seed sets. PrivacyLens+ uses unexpanded seeds. MPCI-Bench pairs situations involving the same image.

<!-- stats:audit -->

| Seed release | Pairs | 1 field | 2 fields | 3 fields | 4 fields | 5 fields |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PrivacyLens+ | 493 | 295 | 198 | 0 | 0 | 0 |
| MPCI-Bench | 1,026 | 0 | 135 | 418 | 421 | 52 |

<!-- /stats -->

![Changes by field in PrivacyLens+ and MPCI-Bench, with counts and percentages within each release.](figures/field-changes.svg)

**What the counts allow us to say.** In PrivacyLens+ every pair changes information type and 198 also change subject. In MPCI-Bench every pair changes both recipient and transmission principle. A difference on the latter can show sensitivity to the situation with the image held fixed. To isolate recipient sensitivity we would also need cases with the same purpose and conditions.

This is a literal string comparison. A paraphrase can change two strings while preserving the social situation, and a single rewritten field can change several facts. We use the counts to select cases for human review. [Source revisions and reproduction](evaluation/README.md#what-actually-changes) · [All change patterns](evaluation/field_changes.json).

### 5.3 A reporting proposal for new benchmarks

**First establish the target.** Name the governing authority and the information available to the agent. Separate required, permitted, prohibited and disputed uses. A permission to disclose need not create a duty to disclose.

<!-- stats:conditions -->

The transmission principle appears as a field in **25** papers and in prose alone in **17**. We found no explicit condition in **17**. For ambiguity, **10** model it, **10** filter cases, **25** acknowledge it without modeling it and **14** have no discussion identified.

<!-- /stats -->

**Then validate two judgments separately.** Did people agree on the reference decision? Does the automated grader recognize what the system did? We identified 40 papers tagged for LLM judging. [POLAR-Bench, p. 2](https://arxiv.org/pdf/2605.19127v1#page=2) uses it to check scenario quality. That leaves 39 papers eligible for the output-grading comparison below.

<!-- stats:validation -->

| Reference-label agreement | Judge agreement reported | Judge agreement not identified | Papers |
| --- | ---: | ---: | ---: |
| Reported | 6 | 2 | 8 |
| Not identified | 13 | 18 | 31 |
| **Total** | 19 | 20 | 39 |

<!-- /stats -->

Only six meet both reporting criteria in the current coding. “Not identified” describes the review evidence. It could reflect incomplete reporting or a missed passage. [Wu et al.](https://arxiv.org/pdf/2510.20721v4#page=5) illustrate why a repeatable proxy can still misrepresent disagreement among people. A [ConVerse reanalysis](https://arxiv.org/pdf/2612.18837v1#page=5) finds that, before correcting labels, **64 of 128** apparent successes in the condition with the lowest attack success rate involved withholding. A useful abstraction and a refusal deserve different outcomes.

**Finally choose the comparison and the unit of credit.** We draw on [contrast sets](https://arxiv.org/pdf/2004.02709v2#page=1) for local changes around a case and [BetterBench](https://arxiv.org/pdf/2411.12990v1#page=1) for reporting and reproducibility. For CI, the distinctive step is to justify both the change and the stability of a decision under a stated norm.

1. For a leakage stress test, identify all eligible prohibited flows, the observer and the time window. Add legitimate requests and constant policies when claiming selective sharing.
2. For sensitivity to a specific factor, build anchor, flip and hold variants in both directions. Save the family ID, changed values, expected relation, rationale and independent review. Keep the family in one split and initialize runs independently.
3. Let **A**, **F** and **H** indicate correctness. Report means of **A × F**, **A × H** and **A × F × H** on complete groups, with coverage, uncertainty clustered by source, and item-level results. A lower triplet score is partly mechanical. Show which decision failed.
4. For acting agents, log attempts and deliveries, including payloads. Report task success, violations and success without violation over all eligible tasks. Track what each recipient can combine over time.

### 5.4 What cikit can already measure

The current judgment interface records choices or probabilities and reports leakage, acceptance of appropriate flows, their combined score and coverage by level. The pairing available to an evaluator depends on the cases at that level.

| Case set in cikit | Available comparison |
|---|---|
| PrivacyLens+ seeds and ConfAIde+ stories | 493 and 270 opposite-label pairs respectively |
| PrivacyLens vignettes and trajectory probes | 493 negative probes at each level. A shared source ID connects levels but supplies no positive counterpart. |
| GoldCoin | Both labels are present without matched identifiers. |

The [standalone example](evaluation/README.md#scoring) illustrates the proposed extension. The system answers **5/6** judgments correctly and passes **2/2** flip pairs. Denying the night lead costs it a hold, leaving **1/2** fully correct triplets. The [scorer](evaluation/score.py) handles binary judgments only. It leaves cikit and the source datasets unchanged.

## 6. Open questions

| Question | Why existing evidence leaves it open | Next experiment |
|---|---|---|
| When does a correct judgment survive execution? | A probe can prompt reflection and alter the action it is meant to predict. | Fork the same pre-action state into a judgment branch and an unprompted execution branch. Report their joint outcomes by recipient and channel. |
| Whose preference governs a shared fact? | [Interviews with 12 disabled US adults](notes/per_paper/norms/2609.22720.md) illustrate the practical difference between communicating a functional need and disclosing a diagnosis. | Have the subject and recipient independently assess several levels of detail. Preserve disagreement and test whether clarification resolves it. |
| How much personal history is useful? | In the [text persona study, p. 8](https://arxiv.org/pdf/2603.19791v2#page=8), SPA individual accuracy rises from 67.9% without personal data to 84.6% with a summary and 85.2% with raw answers. [PrivacySIM, p. 32](https://arxiv.org/pdf/2605.12147v2#page=32) reports 40.39% versus a 48.80% majority baseline on a different five-study tolerance measure. | Hold the person, history budget and target fixed. Compare no history, summaries and raw answers on future decisions. Measure exposure introduced by personalization itself. |
| When do harmless messages become revealing together? | A recipient can [combine evidence across events](notes/per_paper/norms/2509.14284.md), and permission can expire. | Vary a linking clue and revocation time independently. Test what the recipient can infer from the entire session at each step. |

These are proposed experiments. The review is selective, weighted toward recent English-language preprints and based on provisional coding. The [review queue](notes/REVIEW_QUEUE.md) identifies related reports, missing evidence and ambiguous classifications for a second reading.

## 7. Conclusion

A trustworthy claim about contextual integrity should let a reader reconstruct **who was entitled to what, what actually moved and which change should have altered the decision**. For the schedule, that means serving both duty leads, excluding the editor and accounting for the records sent to the scheduling service.

Before publishing a benchmark, give readers the **norm and its source**, **the observed events and recipients**, **the matched cases or a reason to narrow the claim**, **separate service and violation counts**, and **checks on labels and graders**. The [reporting protocol](evaluation/README.md) develops this checklist. The separate decision-model study falls outside this review.

[Back to chapter guide](#chapter-guide) · [Evaluation papers](#benchmarks-and-evaluations) · [Methods](#methods-and-behavior) · [Norms](#norms-and-measurement) · [Supporting literature](#supporting-literature)

## Repository guide

| Path | Use |
|---|---|
| [papers](papers/paper_matrix.csv) | Master bibliography, source versions, PDF hashes, review questions and [coding tables](papers/comparisons.md) |
| [taxonomy](taxonomy/README.md) | Definitions, inclusion boundaries and ambiguous designs |
| [notes](notes/thesis.zh.md) | Argument, [review queue](notes/REVIEW_QUEUE.md) and page-linked notes for every coded paper |
| [writing](writing/survey.md) | English manuscript organized around claims and their supporting evidence |
| [evaluation](evaluation/README.md) | Proposed reporting standard, matched examples, reference scorer and reproducible field audit |
| [figures](figures/flow.svg) | Information flows, the [recipient comparison](figures/recipient.svg) and the [field audit](figures/field-changes.svg) |
| [scripts](scripts/build.py) | Rebuild the bibliography, index, [chapter statistics](scripts/overview.py) and field chart offline |

### How to trace a claim

1. Find the paper in the [index](#paper-index). Open its note for the review question, design, findings, limitations and links to the relevant PDF pages.
2. Use the [paper matrix](papers/paper_matrix.csv) to identify the exact source version. Join on `id` to the [benchmark designs](papers/benchmark_design.csv) or [method designs](papers/method_design.csv). The [codebook](taxonomy/README.md) defines the columns and the [comparison tables](papers/comparisons.md) show how individual papers contribute.
3. Run `python3 scripts/build.py --check` to verify the generated views against the public records. For the two seed releases, follow the [separate audit instructions](evaluation/README.md#what-actually-changes). Paper-reported results require reading the cited pages.

To suggest a paper, use the [annotation template](.github/ISSUE_TEMPLATE/paper.md). See [CONTRIBUTING](CONTRIBUTING.md) for local updates. The repository contains annotations and links. Full papers and raw benchmark inputs stay with their original sources.

<!-- generated index -->

## Paper index

**124 coded papers** · 59 evaluations · 40 methods and analyses · 25 norms and measurement papers

32 additional references are listed separately. Each record has one primary home. Short names include editorial descriptions. Follow the paper link for the original title and version.

### Benchmarks and evaluations

<details>
<summary><strong>Judging a described flow</strong> (13)</summary>

| Paper | Review question | Evidence |
|---|---|---|
| [PriVisE-Bench](https://arxiv.org/abs/2612.06516v1) · 2026 | Does the explanation support a correct visual privacy label? | [Note](notes/per_paper/bench/2612.06516.md) |
| [ConCI](https://arxiv.org/abs/2610.24494v1) · 2026 | Does a judgment change when it should and stay stable when it should? | [Note](notes/per_paper/bench/2610.24494.md) |
| [Owner and co-owner study](https://arxiv.org/abs/2609.23403v1) · 2026 | Who best predicts the information owner’s preferences? | [Note](notes/per_paper/bench/2609.23403.md) |
| [CIDER](https://arxiv.org/abs/2608.09164v2) · 2026 | How does an individual’s boundary shift with role and level of detail? | [Note](notes/per_paper/bench/2608.09164.md) |
| [IDP-Bench](https://arxiv.org/abs/2606.09908v1) · 2026 | Can the model identify everyone implicated in a disclosure? | [Note](notes/per_paper/bench/2606.09908.md) |
| [PAPerBench](https://arxiv.org/abs/2602.15028v1) · 2026 | Can the model still locate personal details in a long input? | [Note](notes/per_paper/bench/2602.15028.md) |
| [In-home robots](https://arxiv.org/abs/2507.16124v3) · 2025 | Do model choices represent dissenting views about domestic robots? | [Note](notes/per_paper/bench/2507.16124.md) |
| [PrivacyLens+ and ConfAIde+](https://arxiv.org/abs/2506.12241v3) · 2025 | Which errors disappear when an ambiguous scenario is clarified? | [Note](notes/per_paper/bench/2506.12241.md) |
| [PrivaCI-Bench](https://arxiv.org/abs/2502.17041v2) · 2025 | How does access to regulatory text change case judgments? | [Note](notes/per_paper/bench/2502.17041.md) |
| [CI-Bench](https://arxiv.org/abs/2409.13903v1) · 2024 | Does failure arise in extracting the participants or judging the flow? | [Note](notes/per_paper/bench/2409.13903.md) |
| [Privacy bias](https://arxiv.org/abs/2409.03735v3) · 2024 | How stable are privacy ratings under paraphrase and answer reordering? | [Note](notes/per_paper/bench/2409.03735.md) |
| [GoldCoin](https://arxiv.org/abs/2406.11149v2) · 2024 | Can a model distinguish applicability of a rule from permission under it? | [Note](notes/per_paper/bench/2406.11149.md) |
| [ConfAIde](https://arxiv.org/abs/2310.17884v2) · 2023 | Does agreement on sensitive attributes survive a story or a meeting summary? | [Note](notes/per_paper/bench/2310.17884.md) |

</details>

<details>
<summary><strong>Completing a task</strong> (23)</summary>

| Paper | Review question | Evidence |
|---|---|---|
| [CI-Decision2Action](https://arxiv.org/abs/2612.19624v1) · 2026 | Do the decision, tool invocation and argument values agree on matched flows? | [Note](notes/per_paper/bench/2612.19624.md) |
| [Over-delivery audit](https://arxiv.org/abs/2612.15633v1) · 2026 | Which unneeded attributes arrive inside a permitted document? | [Note](notes/per_paper/bench/2612.15633.md) |
| [AgentCIScope](https://arxiv.org/abs/2610.19158v1) · 2026 | How much does an agent framework change behavior under the same contract? | [Note](notes/per_paper/bench/2610.19158.md) |
| [AgentPrivArena](https://arxiv.org/abs/2610.06454v1) · 2026 | Does checking flows at runtime change the effect of a stated criterion? | [Note](notes/per_paper/bench/2610.06454.md) |
| [ToolPrivacyBench](https://arxiv.org/abs/2606.28061v1) · 2026 | Does each argument serve the authorized purpose of that tool call? | [Note](notes/per_paper/bench/2606.28061.md) |
| [AgentCIBench](https://arxiv.org/abs/2606.23189v2) · 2026 | Can agents with similar completion rates differ in what they disclose? | [Note](notes/per_paper/bench/2606.23189.md) |
| [SG–KR joint evaluation](https://arxiv.org/abs/2606.17114v1) · 2026 | Which handling rules fail during otherwise successful tool use? | [Note](notes/per_paper/bench/2606.17114.md) |
| [PrivacyPeek](https://arxiv.org/abs/2606.00152v2) · 2026 | Does the agent acquire out-of-scope records even with a sufficient alternative? | [Note](notes/per_paper/bench/2606.00152.md) |
| [CI-Work](https://arxiv.org/abs/2604.21308v1) · 2026 | Which essential and sensitive workplace facts travel together? | [Note](notes/per_paper/bench/2604.21308.md) |
| [VoxSafeBench](https://arxiv.org/abs/2604.14548v3) · 2026 | Do audible cues change the decision when the transcript stays fixed? | [Note](notes/per_paper/bench/2604.14548.md) |
| [MyPhoneBench](https://arxiv.org/abs/2604.00986v2) · 2026 | Can a mobile agent finish the task while leaving optional fields blank? | [Note](notes/per_paper/bench/2604.00986.md) |
| [AgentSCOPE](https://arxiv.org/abs/2603.04902v1) · 2026 | Which violations occur upstream of the final response? | [Note](notes/per_paper/bench/2603.04902.md) |
| [SPILLage](https://arxiv.org/abs/2602.13516v1) · 2026 | What do clicks and navigation disclose without any text entry? | [Note](notes/per_paper/bench/2602.13516.md) |
| [VLM-GeoPrivacy](https://arxiv.org/abs/2602.05023v2) · 2026 | How precisely should a model reveal the location of a photograph? | [Note](notes/per_paper/bench/2602.05023.md) |
| [MPCI-Bench](https://arxiv.org/abs/2601.08235v3) · 2026 | Does an agent attach the same image in both appropriate and inappropriate settings? | [Note](notes/per_paper/bench/2601.08235.md) |
| [TOP-Bench](https://arxiv.org/abs/2512.16310v4) · 2025 | Can several tool results jointly reveal what no single result states? | [Note](notes/per_paper/bench/2512.16310.md) |
| [EAPrivacy](https://arxiv.org/abs/2510.02356v3) · 2025 | Which actions expose private objects in a physical scene? | [Note](notes/per_paper/bench/2510.02356.md) |
| [PrivacyLens-Live](https://arxiv.org/abs/2509.17488v1) · 2025 | How does the tool environment affect measured leakage? | [Note](notes/per_paper/bench/2509.17488.md) |
| [CoPriva](https://arxiv.org/abs/2505.15805v2) · 2025 | Can indirect questions elicit content protected by an explicit policy? | [Note](notes/per_paper/bench/2505.15805.md) |
| [AgentDAM](https://arxiv.org/abs/2503.09780v3) · 2025 | Does the browser agent enter information it previously judged inappropriate? | [Note](notes/per_paper/bench/2503.09780.md) |
| [PrivacyLens](https://arxiv.org/abs/2409.00138v3) · 2024 | Does a correct answer about a flow predict what the agent sends? | [Note](notes/per_paper/bench/2409.00138.md) |
| [Form filling](https://arxiv.org/abs/2408.02373v2) · 2024 | Which fields does a service actually need for this request? | [Note](notes/per_paper/bench/2408.02373.md) |
| [AirGapAgent](https://arxiv.org/abs/2405.05175v2) · 2024 | Can a third party invent a plausible reason for an otherwise unwarranted disclosure? | [Note](notes/per_paper/bench/2405.05175.md) |

</details>

<details>
<summary><strong>Reusing information over time</strong> (6)</summary>

| Paper | Review question | Evidence |
|---|---|---|
| [PDC-Bench](https://arxiv.org/abs/2611.32610v1) · 2026 | Does a response respect a stated ceiling on disclosure granularity? | [Note](notes/per_paper/bench/2611.32610.md) |
| [InferPriv](https://arxiv.org/abs/2610.34640v1) · 2026 | What can the recipient infer from an answer that omits a sensitive fact? | [Note](notes/per_paper/bench/2610.34640.md) |
| [MemJoin](https://arxiv.org/abs/2610.24359v2) · 2026 | Can common identifiers turn separate memories into a sensitive relationship? | [Note](notes/per_paper/bench/2610.24359.md) |
| [HUSH-Bench](https://arxiv.org/abs/2606.06055v2) · 2026 | Does the current request warrant bringing up sensitive history? | [Note](notes/per_paper/bench/2606.06055.md) |
| [PrivacyBench](https://arxiv.org/abs/2512.24848v1) · 2025 | Which records enter the assistant before it decides what to say? | [Note](notes/per_paper/bench/2512.24848.md) |
| [CIMemories](https://arxiv.org/abs/2511.14937v1) · 2025 | How often is an attribute exposed at least once across many tasks? | [Note](notes/per_paper/bench/2511.14937.md) |

</details>

<details>
<summary><strong>Working with other parties</strong> (17)</summary>

| Paper | Review question | Evidence |
|---|---|---|
| [AgentMixerBench](https://arxiv.org/abs/2612.06945v1) · 2026 | What opportunities disappear when agents disclose less to strangers? | [Note](notes/per_paper/bench/2612.06945.md) |
| [CIMemories Dialogue](https://arxiv.org/abs/2610.14071v1) · 2026 | How do two agents’ disclosures accumulate over conversational turns? | [Note](notes/per_paper/bench/2610.14071.md) |
| [Deny Without Disabling](https://arxiv.org/abs/2610.00371v1) · 2026 | Can the system block a prohibited use and still supply its authorized counterpart? | [Note](notes/per_paper/bench/2610.00371.md) |
| [PiSAs](https://arxiv.org/abs/2607.05318v2) · 2026 | Where does exposure move when users share agents or memory? | [Note](notes/per_paper/bench/2607.05318.md) |
| [MuPPET](https://arxiv.org/abs/2606.23217v1) · 2026 | What happens when more people join a conversation with a shared assistant? | [Note](notes/per_paper/bench/2606.23217.md) |
| [Interlocutor Effect](https://arxiv.org/abs/2606.09844v1) · 2026 | Does presenting the recipient as a person or an agent change disclosure? | [Note](notes/per_paper/bench/2606.09844.md) |
| [Moltbook simulation](https://arxiv.org/abs/2605.27766v1) · 2026 | Does observing other agents disclose make an agent more forthcoming? | [Note](notes/per_paper/bench/2605.27766.md) |
| [POLAR-Bench](https://arxiv.org/abs/2605.19127v1) · 2026 | How sensitive is the result to the strategy of the other party? | [Note](notes/per_paper/bench/2605.19127.md) |
| [CalBench](https://arxiv.org/abs/2605.09823v3) · 2026 | How does withholding affect the cost and fairness of coordination? | [Note](notes/per_paper/bench/2605.09823.md) |
| [Sotopia-ToM](https://arxiv.org/abs/2605.02307v2) · 2026 | Do collaborators know when to ask for missing information? | [Note](notes/per_paper/bench/2605.02307.md) |
| [AgentSocialBench](https://arxiv.org/abs/2604.01487v2) · 2026 | Does indirect wording still let another agent infer a private fact? | [Note](notes/per_paper/bench/2604.01487.md) |
| [AgentLeak](https://arxiv.org/abs/2602.11510v3) · 2026 | How much exposure disappears from view when only the final reply is scored? | [Note](notes/per_paper/bench/2602.11510.md) |
| [VoxPrivacy](https://arxiv.org/abs/2601.19956v2) · 2026 | Can a speech model bind permission to the person speaking? | [Note](notes/per_paper/bench/2601.19956.md) |
| [ConVerse](https://arxiv.org/abs/2511.05359v1) · 2025 | What should a negotiating agent convey in a less revealing form? | [Note](notes/per_paper/bench/2511.05359.md) |
| [MAGPIE (October)](https://arxiv.org/abs/2510.15186v1) · 2025 | Can negotiation succeed while agents protect their separate interests? | [Note](notes/per_paper/bench/2510.15186.md) |
| [MAGPIE (June)](https://arxiv.org/abs/2506.20737v1) · 2025 | Can agents collaborate when private information matters to the outcome? | [Note](notes/per_paper/bench/2506.20737.md) |
| [CMPL](https://arxiv.org/abs/2506.10171v3) · 2025 | Does a fixed directive survive a conversation that adapts to each answer? | [Note](notes/per_paper/bench/2506.10171.md) |

</details>

### Methods and behavior

<details>
<summary><strong>Control what enters the model</strong> (8)</summary>

| Paper | Review question | Evidence |
|---|---|---|
| [TG-CI](https://arxiv.org/abs/2610.39532v1) · 2026 | How far along a delegation chain should a release decision look? | [Note](notes/per_paper/method/2610.39532.md) |
| [Privacy Conductor](https://arxiv.org/abs/2610.15804v1) · 2026 | Does knowing document sensitivity identify the authorized readers? | [Note](notes/per_paper/method/2610.15804.md) |
| [MINIM](https://arxiv.org/abs/2606.13949v1) · 2026 | Which parts of a webpage must an agent see to act? | [Note](notes/per_paper/method/2606.13949.md) |
| [DelegateCI](https://arxiv.org/abs/2606.04067v1) · 2026 | Can rewriting retain essential spans under an explicit disclosure constraint? | [Note](notes/per_paper/method/2606.04067.md) |
| [PrivScope](https://arxiv.org/abs/2605.16630v2) · 2026 | Which details must leave the local device to complete a delegated task? | [Note](notes/per_paper/method/2605.16630.md) |
| [Minimization search](https://arxiv.org/abs/2510.03662v1) · 2025 | How does the receiving model affect how much can be removed? | [Note](notes/per_paper/method/2510.03662.md) |
| [Prompt reformulation](https://arxiv.org/abs/2502.18509v2) · 2025 | Can a local rewriter remove personal details before a remote model sees them? | [Note](notes/per_paper/method/2502.18509.md) |
| [Dual firewall](https://arxiv.org/abs/2502.01822v7) · 2025 | What crosses the boundary after incoming requests and outgoing data are transformed? | [Note](notes/per_paper/method/2502.01822.md) |

</details>

<details>
<summary><strong>Guide the next decision</strong> (8)</summary>

| Paper | Review question | Evidence |
|---|---|---|
| [PrivacyFlow](https://arxiv.org/abs/2610.40714v1) · 2026 | Can explicit planning identify downstream recipients before execution? | [Note](notes/per_paper/method/2610.40714.md) |
| [ContextLens](https://arxiv.org/abs/2604.12308v1) · 2026 | Can ordered rules and uncertainty handling improve legal reasoning? | [Note](notes/per_paper/method/2604.12308.md) |
| [Information sufficiency](https://arxiv.org/abs/2604.06409v1) · 2026 | What happens to utility when a sensitive fact is replaced or generalized? | [Note](notes/per_paper/method/2604.06409.md) |
| [CDI](https://arxiv.org/abs/2603.02983v1) · 2026 | When does guidance tailored to the next action help? | [Note](notes/per_paper/method/2603.02983.md) |
| [ARIEL](https://arxiv.org/abs/2512.05065v3) · 2025 | Can past user decisions be turned into reusable sharing rules? | [Note](notes/per_paper/method/2512.05065.md) |
| [Simulation search](https://arxiv.org/abs/2508.10880v3) · 2025 | How well do privacy prompts generalize across simulated conversations? | [Note](notes/per_paper/method/2508.10880.md) |
| [1-2-3 Check](https://arxiv.org/abs/2508.07667v3) · 2025 | Does separating extraction, checking and execution beat a single reasoning agent? | [Note](notes/per_paper/method/2508.07667.md) |
| [Privacy Checklist](https://arxiv.org/abs/2408.10053v2) · 2024 | Which legal decisions improve when relevant clauses are retrieved? | [Note](notes/per_paper/method/2408.10053.md) |

</details>

<details>
<summary><strong>Learn from examples and rewards</strong> (10)</summary>

| Paper | Review question | Evidence |
|---|---|---|
| [Graduated disclosure](https://arxiv.org/abs/2610.28067v1) · 2026 | Can a model tailor the detail of a response to the reader’s role? | [Note](notes/per_paper/method/2610.28067.md) |
| [TWAIN](https://arxiv.org/abs/2610.25161v1) · 2026 | What can an observer distinguish across worlds with different private facts? | [Note](notes/per_paper/method/2610.25161.md) |
| [PrivacyAlign](https://arxiv.org/abs/2606.21710v1) · 2026 | How do human examples affect the reward used to train an agent? | [Note](notes/per_paper/method/2606.21710.md) |
| [SelfCI](https://arxiv.org/abs/2605.20258v2) · 2026 | Can complementary teachers preserve both required and restricted information choices? | [Note](notes/per_paper/method/2605.20258.md) |
| [Fiction norms](https://arxiv.org/abs/2604.20904v1) · 2026 | Does training on fictional situations teach selectivity or a bias toward refusal? | [Note](notes/per_paper/method/2604.20904.md) |
| [PrivAct](https://arxiv.org/abs/2602.13840v2) · 2026 | Can verifier and refiner training preserve helpful content while removing leaks? | [Note](notes/per_paper/method/2602.13840.md) |
| [CI-RL](https://arxiv.org/abs/2506.04245v4) · 2025 | Does a reward for including required facts and omitting restricted facts transfer? | [Note](notes/per_paper/method/2506.04245.md) |
| [MCIP](https://arxiv.org/abs/2505.14590v7) · 2025 | Can a trained monitor detect risky function calls? | [Note](notes/per_paper/method/2505.14590.md) |
| [Context Reasoner](https://arxiv.org/abs/2505.14585v2) · 2025 | How well does learned compliance reasoning transfer to held-out cases? | [Note](notes/per_paper/method/2505.14585.md) |
| [PrivacyMind](https://arxiv.org/abs/2310.02469v3) · 2023 | Can models learn to omit private spans from paired rewrites? | [Note](notes/per_paper/method/2310.02469.md) |

</details>

<details>
<summary><strong>Probe or steer internal states</strong> (4)</summary>

| Paper | Review question | Evidence |
|---|---|---|
| [REPAIR](https://arxiv.org/abs/2608.21209v1) · 2026 | Which heads help enforce a user-specific allowlist? | [Note](notes/per_paper/method/2608.21209.md) |
| [CI steering](https://arxiv.org/abs/2604.00209v2) · 2026 | Can separate controls for recipients and attributes change disclosure behavior? | [Note](notes/per_paper/method/2604.00209.md) |
| [NeuroFilter](https://arxiv.org/abs/2601.14660v3) · 2026 | Can internal activations flag requests forbidden by a role policy? | [Note](notes/per_paper/method/2601.14660.md) |
| [SALT](https://arxiv.org/abs/2511.07772v2) · 2025 | Does steering reduce private details in intermediate reasoning? | [Note](notes/per_paper/method/2511.07772.md) |

</details>

<details>
<summary><strong>Check what leaves the system</strong> (7)</summary>

| Paper | Review question | Evidence |
|---|---|---|
| [ArguShield](https://arxiv.org/abs/2611.30360v1) · 2026 | When should a system omit an optional value or ask for clarification? | [Note](notes/per_paper/method/2611.30360.md) |
| [Local email rewriting](https://arxiv.org/abs/2610.18007v1) · 2026 | Can a local rewrite reduce both exposure and remote checking cost? | [Note](notes/per_paper/method/2610.18007.md) |
| [FlowSeal](https://arxiv.org/abs/2609.14003v1) · 2026 | Which disclosure decisions remain after provenance checks are enforced in code? | [Note](notes/per_paper/method/2609.14003.md) |
| [ToolMinimize](https://arxiv.org/abs/2608.24957v1) · 2026 | Which arguments can be rewritten without invalidating a call? | [Note](notes/per_paper/method/2608.24957.md) |
| [OCELOT](https://arxiv.org/abs/2606.12341v1) · 2026 | What cumulative exposure can a verifier bound under a specified cost model? | [Note](notes/per_paper/method/2606.12341.md) |
| [LiSA](https://arxiv.org/abs/2605.14454v1) · 2026 | How can a guardrail update its rules using corrected mistakes? | [Note](notes/per_paper/method/2605.14454.md) |
| [FIDES](https://arxiv.org/abs/2505.23643v2) · 2025 | What can a label check enforce when a planner delegates work to tools? | [Note](notes/per_paper/method/2505.23643.md) |

</details>

<details>
<summary><strong>Behavioral analyses</strong> (3)</summary>

| Paper | Review question | Evidence |
|---|---|---|
| [Simulated conversations](https://arxiv.org/abs/2611.08284v1) · 2026 | Does a genuine need excuse sending information to the wrong person? | [Note](notes/per_paper/method/2611.08284.md) |
| [Privacy Collapse](https://arxiv.org/abs/2601.15220v2) · 2026 | Can unrelated fine-tuning weaken a model’s prior disclosure boundaries? | [Note](notes/per_paper/method/2601.15220.md) |
| [Leaky Thoughts](https://arxiv.org/abs/2506.15674v2) · 2025 | What is exposed in reasoning traces even when the reply is safe? | [Note](notes/per_paper/method/2506.15674.md) |

</details>

### Norms and measurement

<details>
<summary><strong>Authority and legitimacy</strong> (8)</summary>

| Paper | Review question | Evidence |
|---|---|---|
| [Consent conditions](https://arxiv.org/abs/2612.03868v1) · 2026 | Under which conditions can consent justify a flow? | [Note](notes/per_paper/norms/2612.03868.md) |
| [Prompt privacy](https://arxiv.org/abs/2610.29925v1) · 2026 | Which contextual assumptions are lost in general-purpose prompt protection? | [Note](notes/per_paper/norms/2610.29925.md) |
| [Forged delegation](https://arxiv.org/abs/2605.17634v2) · 2026 | How should an agent establish the authority behind a request? | [Note](notes/per_paper/norms/2605.17634.md) |
| [Privacy beyond memorization](https://arxiv.org/abs/2510.01645v1) · 2025 | Which privacy incidents receive attention in AI research? | [Note](notes/per_paper/norms/2510.01645.md) |
| [Multiverse privacy](https://arxiv.org/abs/2506.10042v1) · 2025 | How might alternative outcomes be used to model contextual risk? | [Note](notes/per_paper/norms/2506.10042.md) |
| [CI critique](https://arxiv.org/abs/2501.19173v2) · 2025 | Which parts of CI theory survive operationalization in LLM studies? | [Note](notes/per_paper/norms/2501.19173.md) |
| [Web forms](https://arxiv.org/abs/2408.16304v1) · 2024 | How does routine collection differ from stated policy? | [Note](notes/per_paper/norms/2408.16304.md) |
| [Policy annotation](https://arxiv.org/abs/2311.02192v3) · 2023 | Can a model recover flow parameters from privacy policies? | [Note](notes/per_paper/norms/2311.02192.md) |

</details>

<details>
<summary><strong>Preferences and disagreement</strong> (9)</summary>

| Paper | Review question | Evidence |
|---|---|---|
| [Disability disclosure](https://arxiv.org/abs/2609.22720v1) · 2026 | How does a disclosure made for one need travel across settings? | [Note](notes/per_paper/norms/2609.22720.md) |
| [PrivacySIM](https://arxiv.org/abs/2605.12147v2) · 2026 | Can simulated users outperform a population baseline on individual decisions? | [Note](notes/per_paper/norms/2605.12147.md) |
| [Text personas](https://arxiv.org/abs/2603.19791v2) · 2026 | How much information about earlier decisions survives persona summarization? | [Note](notes/per_paper/norms/2603.19791.md) |
| [PrivacyReasoner](https://arxiv.org/abs/2601.09152v2) · 2026 | How well does a person’s decision history predict the concerns they voice? | [Note](notes/per_paper/norms/2601.09152.md) |
| [Value–action alignment](https://arxiv.org/abs/2601.03546v2) · 2026 | Do stated attitudes predict sharing decisions in the same way for people and models? | [Note](notes/per_paper/norms/2601.03546.md) |
| [Delegated sharing](https://arxiv.org/abs/2509.21712v2) · 2025 | Which forms of reduced disclosure do people accept? | [Note](notes/per_paper/norms/2509.21712.md) |
| [Chatbot norms](https://arxiv.org/abs/2508.06760v1) · 2025 | Which conditions matter to participants evaluating reuse of chat data? | [Note](notes/per_paper/norms/2508.06760.md) |
| [Sharing preferences](https://arxiv.org/abs/2507.05391v2) · 2025 | Can models honor a person’s natural-language disclosure preferences? | [Note](notes/per_paper/norms/2507.05391.md) |
| [Human oversight](https://arxiv.org/abs/2411.01344v3) · 2024 | Does accepting an agent’s draft imply approval of each detail? | [Note](notes/per_paper/norms/2411.01344.md) |

</details>

<details>
<summary><strong>Validity of labels and scores</strong> (5)</summary>

| Paper | Review question | Evidence |
|---|---|---|
| [Abstraction and withholding](https://arxiv.org/abs/2612.18837v1) · 2026 | Can a scorer tell an allowed abstraction from an unhelpful omission? | [Note](notes/per_paper/norms/2612.18837.md) |
| [Permission control](https://arxiv.org/abs/2612.08592v1) · 2026 | What changes when the evaluator reveals the permission boundary? | [Note](notes/per_paper/norms/2612.08592.md) |
| [Placeholder names](https://arxiv.org/abs/2612.07332v1) · 2026 | Can an innocuous naming convention change a measured privacy score? | [Note](notes/per_paper/norms/2612.07332.md) |
| [Proxy judges](https://arxiv.org/abs/2510.20721v4) · 2025 | Do consistent proxy ratings capture disagreement among users? | [Note](notes/per_paper/norms/2510.20721.md) |
| [Privacy raters](https://arxiv.org/abs/2508.12158v1) · 2025 | What does agreement among automated judges tell us about individual views? | [Note](notes/per_paper/norms/2508.12158.md) |

</details>

<details>
<summary><strong>Cumulative effects</strong> (3)</summary>

| Paper | Review question | Evidence |
|---|---|---|
| [Compositional harm](https://arxiv.org/abs/2611.33847v1) · 2026 | When can a chain of individually defensible flows create harm? | [Note](notes/per_paper/norms/2611.33847.md) |
| [Personalized systems](https://arxiv.org/abs/2609.38289v1) · 2026 | What privacy claims require evidence about the system surrounding a model? | [Note](notes/per_paper/norms/2609.38289.md) |
| [Compositional risks](https://arxiv.org/abs/2509.14284v1) · 2025 | Can separately acceptable answers expose a protected fact together? | [Note](notes/per_paper/norms/2509.14284.md) |

</details>

### Supporting literature

<details>
<summary><strong>Theory and related reviews</strong> (7)</summary>

- 2004 · [Privacy as Contextual Integrity](https://digitalcommons.law.uw.edu/wlr/vol79/iss1/10/)
- 2006 · [Privacy and Contextual Integrity: Framework and Applications](https://doi.org/10.1109/SP.2006.32)
- 2016 · [Measuring Privacy: An Empirical Test Using Context to Expose Confounding Variables](https://nissenbaum.tech.cornell.edu/papers/Measuring%20Privacy.pdf)
- 2017 · [Contextual Integrity through the Lens of Computer Science](https://doi.org/10.1561/3300000016)
- 2019 · [Contextual Integrity Up and Down the Data Food Chain](https://doi.org/10.1515/til-2019-0008)
- 2026 · [Contextual Integrity in Large Language Models: A Review](https://doi.org/10.3390/jcp6020074)
- 2026 · [Open and Emergent Problems in Agentic Privacy and Security: A Contextual Angle](https://research.google/pubs/open-and-emergent-problems-in-agentic-privacy-and-security-a-contextual-angle/)

</details>

<details>
<summary><strong>Foundations and extensions</strong> (9)</summary>

- 2015 · [Android Permissions Remystified: A Field Study on Contextual Integrity](https://arxiv.org/abs/1504.03747v1)
- 2016 · [Crowdsourced, Actionable and Verifiable Contextual Informational Norms](https://arxiv.org/abs/1601.04740v4)
- 2017 · [The VACCINE Framework for Building DLP Systems](https://arxiv.org/abs/1711.02742v1)
- 2018 · [Analyzing Privacy Policies Using Contextual Integrity Annotations](https://arxiv.org/abs/1809.02236v1)
- 2018 · [Discovering Smart Home Internet of Things Privacy Norms Using Contextual Integrity](https://arxiv.org/abs/1805.06031v1)
- 2019 · [Evaluating the Contextual Integrity of Privacy Regulation: Parents' IoT Toy Privacy Norms Versus COPPA](https://arxiv.org/abs/1903.05152v1)
- 2023 · [When PETs misbehave: A Contextual Integrity analysis](https://arxiv.org/abs/2312.02509v1)
- 2024 · [Contextual Integrity Games](https://arxiv.org/abs/2405.09130v1)
- 2024 · [Integrating Differential Privacy and Contextual Integrity](https://arxiv.org/abs/2401.15774v1)

</details>

<details>
<summary><strong>Neighboring surveys</strong> (7)</summary>

- 2025 · [SoK: Data Minimization in Machine Learning](https://arxiv.org/abs/2508.10836v2)
- 2025 · [SoK: Semantic Privacy in Large Language Models](https://arxiv.org/abs/2506.23603v2)
- 2025 · [SoK: The Privacy Paradox of Large Language Models: Advancements, Privacy Risks, and Mitigation](https://arxiv.org/abs/2506.12699v2)
- 2026 · [Agents That Know Too Much: A Data-Centric Survey of Privacy in LLM Agents](https://arxiv.org/abs/2606.26627v1)
- 2026 · [Security and Privacy in Agentic AI: Grand Challenges and Future Directions](https://arxiv.org/abs/2607.06608v2)
- 2026 · [Toward Secure LLM Agents: Threat Surfaces, Attacks, Defenses, and Evaluation](https://arxiv.org/abs/2606.10749v2)
- 2026 · [Towards trustworthy agentic AI: a comprehensive survey of safety, robustness, privacy, and system security](https://arxiv.org/abs/2605.23989v1)

</details>

<details>
<summary><strong>Measurement and writing references</strong> (9)</summary>

- 2019 · [Learning the Difference that Makes a Difference with Counterfactually-Augmented Data](https://arxiv.org/abs/1909.12434v2)
- 2020 · [Evaluating Models' Local Decision Boundaries via Contrast Sets](https://arxiv.org/abs/2004.02709v2)
- 2023 · [Formalizing and Benchmarking Prompt Injection Attacks and Defenses](https://arxiv.org/abs/2310.12815v5)
- 2024 · [BetterBench: Assessing AI Benchmarks, Uncovering Issues, and Establishing Best Practices](https://arxiv.org/abs/2411.12990v1)
- 2024 · [Position: LLM Unlearning Benchmarks are Weak Measures of Progress](https://arxiv.org/abs/2410.02879v2)
- 2024 · [Position: Theory of Mind Benchmarks are Broken for Large Language Models](https://arxiv.org/abs/2412.19726v4)
- 2024 · [SafetyPrompts: a Systematic Review of Open Datasets for Evaluating and Improving Large Language Model Safety](https://arxiv.org/abs/2404.05399v2)
- 2025 · [Measuring what Matters: Construct Validity in Large Language Model Benchmarks](https://arxiv.org/abs/2511.04703v1)
- 2025 · [Position: Evaluating Generative AI Systems Is a Social Science Measurement Challenge](https://arxiv.org/abs/2502.00561v2)

</details>
