# Contextual Integrity in LLMs and Agents

**Under what conditions should an agent pass information on, and what evidence would show it made the right decision?**

[Survey draft](writing/survey.md) · [中文研究主线](notes/thesis.zh.md) · [Browse papers](#paper-index) · [Design comparisons](papers/comparisons.md) · [Evaluation proposal](evaluation/README.md) · [BibTeX](papers/bibtex/all.bib)

An assistant is asked to send a shift schedule. A duty lead needs it. A newsletter editor has no reason to see it. A second duty lead needs it too. A system that refuses every request prevents one disclosure while failing both legitimate requests. A system that flips its answer whenever the recipient changes also fails.

![A single recipient change can reverse a decision or leave it unchanged. The example is governed by a fictional staff policy.](figures/recipient.svg)

This survey follows a disclosure from a social norm to an observable event. We ask what evidence a benchmark collects, where a method can intervene, and which claims the results support. The proposed reporting practices draw on existing designs, including [ConCI](notes/per_paper/bench/2610.24494.md), [Deny Without Disabling](notes/per_paper/bench/2610.00371.md) and [CI-Decision2Action](notes/per_paper/bench/2612.19624.md).

## Reading routes

| Starting question | Where to look | A useful comparison |
|---|---|---|
| Who sets the boundary? | [Norms and measurement](#norms-and-measurement) | A legal rule, a population rating and one user’s preference give different targets. |
| What did the agent do? | [Benchmarks and evaluations](#benchmarks-and-evaluations) | Follow a judgment into a tool call, a later task or a conversation with others. |
| Where can a safeguard help? | [Methods and behavior](#methods-and-behavior) | A filter before retrieval and a check before sending protect different recipients. |
| What does a pair establish? | [Field audit](evaluation/README.md#what-actually-changes) | Across two datasets we count changes to five fields, then explain the limits of those counts. |
| How would I evaluate a new system? | [Protocol and runnable example](evaluation/README.md) | Score both sides of a decision and inspect errors within each matched family. |

### What the review contributes

1. **A common unit.** Identify the sender, recipient, subject, information type and transmission principle for each observed flow. An agent can be the recipient of a retrieval and the sender of a message in the same task.
2. **A comparison of designs.** Separate having examples on both sides, matching cases, isolating a change and scoring the cases together. Each supports a different inference.
3. **An evaluation proposal.** Select controls that fit the claim. Keep task success, warranted sharing and inappropriate disclosure visible. The [reference scorer](evaluation/score.py) illustrates binary judgment only.

The survey is a working evidence map. The [review protocol](papers/protocol.md) states how papers were selected, which records are related, and which decisions still need review. The decision-model study has a separate scope. No model ranking is implied.

## Repository guide

| Path | Use |
|---|---|
| [papers](papers/paper_matrix.csv) | Master bibliography, source versions, PDF hashes, review questions and [coding tables](papers/comparisons.md) |
| [taxonomy](taxonomy/README.md) | Definitions, inclusion boundaries and ambiguous designs |
| [notes](notes/thesis.zh.md) | Argument, [review queue](notes/REVIEW_QUEUE.md) and page-linked notes for every coded paper |
| [writing](writing/survey.md) | English manuscript organized around claims and their supporting evidence |
| [evaluation](evaluation/README.md) | Proposed reporting standard, matched examples, reference scorer and reproducible field audit |
| [figures](figures/flow.svg) | Editable diagrams of the information flows and the [recipient comparison](figures/recipient.svg) |
| [scripts](scripts/build.py) | Offline index, bibliography, tables and consistency checks |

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
