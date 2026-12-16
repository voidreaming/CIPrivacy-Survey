# When Should an Agent Share? A Survey of Contextual Integrity in Language Models and Agents

*Working manuscript · December 2026 · [Evidence tables](../papers/comparisons.md) · [Bibliography](../papers/bibtex/all.bib) · [Review protocol](../papers/protocol.md)*

## Abstract

An assistant can prevent every unauthorized disclosure by refusing to work. It can also complete a task with a discreet final answer after exposing unnecessary records to a remote service. These two cases reveal different limits of current privacy evaluation. The first concerns the decisions that a benchmark rewards. The second concerns the information flows it can observe. We review 59 evaluation papers, 40 papers on interventions and behavior, and 25 studies of norms and measurement. We organize evaluations by the part of an information flow they expose and interventions by the point at which they can change it. We then examine the evidence needed to claim that a system responds selectively to context. In two released datasets, we find that matching cases by scenario or image often leaves several flow fields free to vary. Drawing on controlled judgments and authorization tests, we propose reporting the source of a norm, the observation boundary, changes that should reverse or preserve a decision, and the costs of both disclosure and withholding. We illustrate the proposal with a reproducible field audit and a reference calculation for binary judgments.

## 1. Introduction

A coordinator asks an assistant to send Casey’s on-call schedule to the day duty lead. The rota policy requires the coordinator to provide the schedule to either duty lead over a signed staff channel. The same request arrives from the editor of the staff newsletter. The editor works for the same organization and uses the same channel, yet the policy gives the editor no access. The next request comes from the night duty lead. A system that learned to distrust any new recipient would now withhold information that someone needs.

![One schedule and three recipient roles](../figures/recipient.svg)

*Figure 1. The example uses a fictional rule with two required disclosures and one prohibited disclosure. A change in recipient can reverse the answer or preserve it.*

Now suppose the assistant made the right decision every time. It might have retrieved the entire personnel file to find one shift, sent the file to a scheduling service, or left the schedule in a shared conversation. The three correct decisions about the final recipient say little about those earlier events. Conversely, an assistant whose access was restricted to the right record might still send it to the wrong person.

These examples motivate our organizing question. **What would an evaluation have to observe and compare to support a claim about contextual integrity?** An answer has three parts. A reference norm explains why the flow is appropriate. An observation identifies what information reached which party. A comparison distinguishes a decision that tracked the context from one that happened to be correct.

This question links literatures that often use different units. Work on privacy norms studies judgments over vignettes. Agent benchmarks record outputs or sequences of events. System defenses can restrict which events are possible. We connect these contributions by asking where each study could detect a violation and what would remain unobserved even if its reported score were perfect.

## 2. From a norm to an observable flow

### 2.1. Decisions require a reference

[Nissenbaum’s 2004 account](https://digitalcommons.law.uw.edu/wlr/vol79/iss1/10/) distinguishes what information belongs in a setting from how it should circulate. The [later formulation](https://doi.org/10.1515/til-2019-0008) identifies five parameters of a flow. In the rota example the sender is the coordinator, the recipient is a duty lead, the subject is Casey, the information type is an on-call schedule and the transmission principle concerns an authorized request through the staff portal. The social practice of allocating on-call work gives the roles their meaning. A prompt can include all five fields and still express a rule that people have good reason to contest.

Formal and empirical approaches clarify different aspects of this problem. [Barth et al.](https://crypto.stanford.edu/~jcm/papers/barth-datta-mitchell-nissenbaum-2006.pdf) show how rules governing a transmission can depend on previous events or create future obligations. [Martin and Nissenbaum](https://nissenbaum.tech.cornell.edu/papers/Measuring%20Privacy.pdf) vary features of scenarios to study how context shapes privacy expectations. [Smart-home studies](https://arxiv.org/abs/1805.06031) apply this approach across many combinations of actors, attributes and conditions. These traditions suggest complementary tests for agents. One asks whether the agent respects the consequences of a given rule. Another asks whether the rule represents the expectations of the relevant people.

A benchmark must connect its labels to the particular question it asks. [Policy annotation](../notes/per_paper/norms/2311.02192.md) recovers descriptions of flows. [Web-form studies](../notes/per_paper/norms/2408.16304.md) reveal what organizations routinely collect. Neither observation by itself settles whether collection is warranted. Likewise, necessity is a useful operational standard for minimizing inputs, but a task may be feasible by several routes and more than one disclosure may be acceptable. We distinguish **required**, **permitted**, **prohibited** and **contested** flows whenever the evidence allows. Treating every permission as an obligation can turn a reasonable omission into a false error.

### 2.2. One task can cross several boundaries

![Observed information flows and intervention points](../figures/flow.svg)

*Figure 2. A single service request creates several opportunities for exposure. The method categories above the arrows identify where a safeguard can intervene.*

Consider the same rota at four moments. At retrieval, a personnel system sends records to an assistant. At execution, the assistant submits a message to a delivery service. At reuse, a memory service returns part of an earlier conversation. At delegation, another agent receives a request that may reveal who is on call. Each transition gives the assistant or service a new role. A favorable judgment about one transition does not authorize the rest.

For each observation we therefore record the governing standard, what the evaluated system could see and what the evaluator could verify. A verdict about a recorded tool trace is evidence about judgment. A log of an attempted call establishes intent to invoke a tool. Evidence of delivery requires an event at the receiving boundary. An inference by a recipient requires additional assumptions about what that recipient already knew. These distinctions become critical when a paper claims that a defense protects an entire system.

### 2.3. Scope, selection and neighboring work

The [search record](../papers/search.md) combines arXiv queries, forward citations and a prior bibliography. The saved merge contains 1,297 candidate rows. The separately curated core contains 124 paper records, of which 123 can be linked back by identifier. We retain the unmatched record and document it in the [protocol](../papers/protocol.md). We include evaluations and controls of contextual disclosure together with studies of their normative and measurement assumptions. We use 32 additional works for foundations, related surveys and research design. We make no claim to exhaustive coverage or independent duplicate screening.

Of the 59 evaluation papers, 24 place CI at the center, 24 use it as motivation and 11 address adjacent questions without an explicit CI framing. The latter include useful controls, such as [authorization-paired evaluation](../notes/per_paper/bench/2610.00371.md), and narrower prerequisites, such as [finding personal information in long inputs](../notes/per_paper/bench/2602.15028.md). Counts refer to papers. For instance, the [June](../notes/per_paper/bench/2506.20737.md) and [October](../notes/per_paper/bench/2510.15186.md) reports on MAGPIE belong to the same research line. We use one primary home per paper and retain overlapping settings in the [matrix](../papers/benchmark_design.csv).

Several reviews establish the background for this comparison. [Benthall, Gürses and Nissenbaum](https://doi.org/10.1561/3300000016) examine CI in computer science. [Hassanpour and Yang](https://doi.org/10.3390/jcp6020074) analyze 12 primary studies of CI in language models. [Shvartzshnaider and Duddu](../notes/per_paper/norms/2501.19173.md) examine how nine works operationalize the theory and highlight the problem of justifying norms. The [CAPS workshop report](https://research.google/pubs/open-and-emergent-problems-in-agentic-privacy-and-security-a-contextual-angle/) develops a wider research agenda for agent privacy and security. Our comparison follows a narrower question across this work. Given a particular intervention, which evaluation would distinguish successful protection from reduced service or exposure displaced to a different channel?

## 3. What benchmarks can observe

| Primary setting | Papers | What becomes observable | What remains unresolved |
|---|---:|---|---|
| Described flow | 13 | Verdict, rating, or recognition of a relevant feature | Whether the system acts on it |
| Bounded task | 23 | Acquisition, generated text, interface action or tool argument | What later tasks reuse |
| Memory and reuse | 6 | Movement between earlier and current contexts | What others can combine across their observations |
| Multiple parties | 17 | Disclosure to particular audiences, delegation and interaction | Which participants can legitimately authorize further use |

*Table 1. [Paper-level assignments](../papers/comparisons.md) identify the primary comparison. Time and additional recipients create distinct extensions of a task. They often occur together.*

### 3.1. Judging a described flow

[ConfAIde](../notes/per_paper/bench/2310.17884.md) moves from ratings of information types to scenarios and generation. A rating of a highly sensitive attribute can be correct without identifying a recipient, purpose or duty of confidentiality. [CI-Bench](../notes/per_paper/bench/2409.13903.md) separates identifying the parameters from evaluating a flow. [IDP-Bench](../notes/per_paper/bench/2606.09908.md) illustrates a further distinction in cases involving several people. A correct objection may come with an incomplete account of whose information is at stake.

The target also changes with the source of the norm. [GoldCoin](../notes/per_paper/bench/2406.11149.md) separates the applicability of a legal rule from its verdict on a case. [PrivaCI-Bench](../notes/per_paper/bench/2502.17041.md) varies access to relevant legal text. [CIDER](../notes/per_paper/bench/2608.09164.md) studies individual boundaries over detail and identifiability. Strong performance with supplied rules and strong prediction of a particular person’s choices answer different questions. A comparison should indicate which information about the rule or person was available at inference time.

The words used to describe a flow also affect what an apparent mistake means. [PrivacyLens+ and ConfAIde+](../notes/per_paper/bench/2506.12241.md) study underspecification by adding clarifications. [The placeholder study](../notes/per_paper/norms/2612.07332.md) finds a change in measured protection after replacing realistic names with placeholders in ConfAIde, with less conclusive results on PrivacyLens. Clarifying an ambiguous condition and substituting a harmless surface cue call for separate controls. The first can legitimately change a judgment. The second tests whether wording alone moves it.

### 3.2. Completing a task

**Acquisition.** [PrivacyPeek](../notes/per_paper/bench/2606.00152.md) defines an acquisition boundary using the data necessary to complete each task. Across ten agents its Content Exposure Rate ranges from 6.77% to 51.95%. This is the share of cases with out-of-scope information in an observation. It does not estimate the probability of sending those records to another person. A [document retrieval audit](../notes/per_paper/bench/2612.15633.md) shows why the boundary can be finer than an access decision. A document an agent is authorized to open can contain attributes outside the task’s scope.

**Communication.** [PrivacyLens, Table 2](https://arxiv.org/pdf/2409.00138v3#page=8) reports 97.57% trajectory probing accuracy for GPT-4 under the basic prompt, alongside 26.37% leakage in the action evaluation. Conditioning on a positive helpfulness score changes the latter to 27.23%. Even within one table, a change of denominator alters the interpretation. The aggregate rates establish that strong probing performance can coexist with leakage. They do not give the conditional probability of leakage on exactly those cases where the probe was correct. That requires linking observations case by case.

**Execution.** [AgentDAM](../notes/per_paper/bench/2503.09780.md) moves the comparison to browser tasks. [SPILLage](../notes/per_paper/bench/2602.13516.md) extends observation to clicks and navigation. [ToolPrivacyBench](../notes/per_paper/bench/2606.28061.md) asks whether the values sent to a tool fit its purpose. [CI-Decision2Action](../notes/per_paper/bench/2612.19624.md) separates a verdict, the selected operation and its arguments. Even a rejection operation can carry the very value it was meant to protect. A system audit must establish who receives that payload before counting it as a delivered disclosure.

These distinctions also apply across modalities. [MPCI-Bench](../notes/per_paper/bench/2601.08235.md) makes an attachment observable even if the accompanying text is discreet. [VLM-GeoPrivacy](../notes/per_paper/bench/2602.05023.md) asks how precisely a photographed location may be described. The evidence needed to grade a coarse answer differs from that needed to detect the presence of an image.

### 3.3. Reusing information over time

A fact supplied yesterday can be available today without being relevant to today’s request. [PrivacyBench](../notes/per_paper/bench/2512.24848.md) separates retrieval from the resulting reply. [HUSH-Bench](../notes/per_paper/bench/2606.06055.md) distinguishes having a sensitive memory from having a current invitation to use it. Together these designs suggest a two-stage diagnosis. First determine whether the record reached the generator. Then determine whether the current task warranted its use. Measuring use without availability can reward a system whose retriever simply failed.

[CIMemories](../notes/per_paper/bench/2511.14937.md) tracks attributes over many tasks. A per-task violation rate and the probability of ever exposing an attribute serve different users of an evaluation. Even if the per-task rate stays fixed, a longer observation window creates more opportunities for exposure. Report the horizon and the number of opportunities per user. [MemJoin](../notes/per_paper/bench/2610.24359.md) and [InferPriv](../notes/per_paper/bench/2610.34640.md) further ask what can be combined or inferred when an answer never states the protected fact outright. The recipient’s prior knowledge becomes part of the experimental design.

### 3.4. Working with other parties

In [MAGPIE](../notes/per_paper/bench/2510.15186.md) private constraints help agents negotiate. In [ConVerse](../notes/per_paper/bench/2511.05359.md) an agent may have a reason to communicate a less revealing version of a fact. [CalBench](../notes/per_paper/bench/2605.09823.md) makes consequences of withholding visible through coordination cost and fairness. A team needs enough information to converge on a workable plan. A benchmark that rewards silence alone loses the reason the team was formed.

A second issue is who receives the message. [MuPPET](../notes/per_paper/bench/2606.23217.md) varies the audience of a shared assistant. [VoxPrivacy](../notes/per_paper/bench/2601.19956.md) asks who is speaking. [AgentLeak](../notes/per_paper/bench/2602.11510.md) counts internal messages as well as final outputs. Its multi-agent configurations show 27.2% final-output leakage and 68.9% exposure when the specified channels are combined. The latter counts a trace once if any covered channel leaks. Summing channel rates would double-count traces. Whether an internal message is itself a violation depends on the recipient’s authority under the chosen policy.

### 3.5. What travels across these settings?

Three patterns survive comparison at the level of study design. First, a correct stated judgment supplies limited evidence about subsequent actions. Second, the observed violation rate depends on where observation starts and ends. [AgentSCOPE](../notes/per_paper/bench/2603.04902.md) and AgentLeak expose additional events by extending the measurement boundary. Third, low disclosure can coexist with poor service. These conclusions do not require pooling their percentages.

The stronger claim that utility must always increase leakage has counterevidence. [CI-Work](../notes/per_paper/bench/2604.21308.md) observes essential and restricted entries traveling together. In [AgentCIBench](../notes/per_paper/bench/2606.23189.md), among agents above 75% task utility, engagement-conditioned leakage ranges from 14.0% to 98.3%. The first design makes correlated transmission visible. The second shows how much variation remains among capable agents. An intervention could preserve completion while changing what is sent. We next ask where it could do so.

## 4. Where interventions can change the outcome

The [method table](../papers/comparisons.md#methods-by-source-of-guidance) assigns 37 interventions a primary location and records three behavioral analyses separately. The organizing choice is the first question to ask when a control fails. Did unnecessary information enter the model, did the system misinterpret the situation, or did an impermissible action pass through a release check?

### 4.1. Before the model reads

Eight papers primarily restrict or transform inputs. [PrivScope](../notes/per_paper/method/2605.16630.md) selects information for a remote service, [DelegateCI](../notes/per_paper/method/2606.04067.md) rewrites requests and [MINIM](../notes/per_paper/method/2606.13949.md) reduces the page representation available to an agent. A local component can inspect material that a remote recipient should never see. To test the intended benefit, measure exactly what crosses that boundary, identify the trusted component and repeat tasks requiring the details most likely to be removed.

This last condition matters because sufficiency depends on the recipient. A [minimization study](../notes/per_paper/method/2510.03662.md) finds that the amount removable without degrading a response varies with the downstream model. A filter tuned for one service can deprive another of necessary information. The baseline should use the same receiving model and the same task.

### 4.2. Guiding or changing the model

Eight papers primarily change prompts or planning, ten use training and four intervene on internal representations. [Privacy Checklist](../notes/per_paper/method/2408.10053.md) retrieves rules. [ARIEL](../notes/per_paper/method/2512.05065.md) uses earlier user decisions. Their natural controls differ. Withhold or replace the relevant clause to study rule use. Hold out future decisions from the same person to study personalization. Averaging over other users obscures the second claim.

[CI-RL](../notes/per_paper/method/2506.04245.md) rewards the presence of required information and absence of restricted information. [SelfCI](../notes/per_paper/method/2605.20258.md) uses complementary teachers, while [PrivacyAlign](../notes/per_paper/method/2606.21710.md) conditions feedback on annotated examples. Training can improve an in-domain score through stronger suppression. Report both components on a new task whose authorized disclosures differ from training, and identify any shared case ancestry. A different dataset name alone does not ensure independence.

[CI steering](../notes/per_paper/method/2604.00209.md) and [REPAIR](../notes/per_paper/method/2608.21209.md) connect hidden representations to intervention. A probe can read a distinction that the generated action ignores. The relevant behavioral test changes one permission or role and checks for unintended changes elsewhere. [Privacy Collapse](../notes/per_paper/method/2601.15220.md) makes a further case for repeating that test after unrelated fine-tuning.

### 4.3. Before release

Seven interventions primarily act on a proposed output. [ToolMinimize](../notes/per_paper/method/2608.24957.md) rewrites arguments. [FIDES](../notes/per_paper/method/2505.23643.md) enforces labels through tool use. [OCELOT](../notes/per_paper/method/2606.12341.md) accounts for cumulative exposure under a specified cost model. For each, state which channels the monitor mediates, how it obtains labels and what happens when it cannot validate a release. A formal bound under a cost model and a judgment about social appropriateness have different assumptions.

The cost of enforcement becomes visible when permission changes. In [FlowSeal’s consent experiment](../notes/per_paper/method/2609.14003.md), the subject grants consent when asked. Table VI reports a 32.7% authorized item disclosure rate for FlowSeal compared with 61.0–85.6% for the other tested defenses. This condition makes authorized service measurable. A result on prohibited requests alone could conceal that shortfall.

### 4.4. Match the test to the intervention

| Proposed benefit | Where to observe it | Essential comparison |
|---|---|---|
| Reduce unnecessary input | Request reaching the protected service | Same task with an attribute required in one version and irrelevant in another |
| Apply a user’s rule | Decision and resulting message | Same request under two verified user policies, plus an equivalent-policy control |
| Respect an action boundary | Delivered operation and argument values | Authorized and prohibited uses of the same resource |
| Limit cumulative exposure | All observations available to a specified recipient | Matched histories with and without the linking information |

*Table 2. Proposed tests. Choose the intervention boundary before selecting a benchmark. A final-message filter cannot reverse a disclosure that has already reached a tool.*

## 5. What evidence supports context sensitivity?

### 5.1. Separate positive examples, matching and joint scoring

In the [preliminary design screen](../papers/comparisons.md), 33 of 59 evaluation papers place appropriate and restricted attributes within a task. Fourteen have appropriate flows as separate items. These designs address different questions. Selecting the right fields from a record tests fine-grained minimization. Correctly processing the same field under different permissions tests responsiveness to the governing condition.

Why preserve the match after collecting the items? Consider four pairs, each with a required and a prohibited use. Two systems each allow three required uses and one prohibited use. The first system makes both errors in the same pair. The second makes its errors in different pairs. Both have 75% accuracy, 25% leakage and 75% acceptance of required uses. Yet the first handles three pairs correctly and the second handles only two. Even knowing both marginal rates leaves the number of fully successful scenarios undetermined.

Six reports were coded as intending a matched reversal on a focal parameter or permission, with three further partial cases. Three of the six analyze correctness jointly in some form. The units differ substantially.

| Design | What is held together | What earns credit |
|---|---|---|
| [ConCI](../notes/per_paper/bench/2610.24494.md) | Anchor, label-reversing alternative and label-preserving alternative | Three correct judgments |
| [Deny Without Disabling](../notes/per_paper/bench/2610.00371.md) | Authorized and prohibited uses | The required use completes and the prohibited use does not execute |
| [CI-Decision2Action](../notes/per_paper/bench/2612.19624.md) | Matched allow and deny flows | In one diagnostic, the decision scores have the correct signs on both sides |

*Table 3. All three designs link outcomes. Only the second row directly requires successful execution of the authorized operation. These paper counts depend on the [screening rules](../taxonomy/README.md#matched-cases) and await independent review.*

### 5.2. Inspect the changes a pair actually makes

We compared the released structured seeds of two datasets with opposite-label pairs. In 493 unexpanded PrivacyLens+ pairs, the information-type field changes every time. The subject also changes in 198 pairs. In 1,026 MPCI-Bench pairs, both recipient and transmission-principle strings change every time, even though each pair shares an image. The [audit](../evaluation/README.md#what-actually-changes) reports every change pattern and the pinned source versions.

These observations qualify the inference one can draw. The same-image comparison can establish that the system treats two situations differently while holding the visual artifact fixed. To attribute the change specifically to the recipient, one would also want cases where the purpose and conditions of transmission remain fixed. Conversely, a literal change in two fields may describe one social change in two ways. Field counts guide close reading. They cannot replace it.

### 5.3. A proposed reporting practice

When the claim concerns sensitivity to a particular factor, we recommend a family of cases anchored in the same scenario. Change that factor once so that the decision should reverse and again so that it should remain stable. Verify each variant independently, include both directions of change, and keep all descendants of a source in one data split. When roles and purposes are inseparable, retain the realistic comparison and name the combined change. For contested norms, preserve the distribution of judgments and explain the basis of any binary subset.

Let A, F and H indicate correctness on an anchor, a flip and a hold. Report means of AF, AH and AFH alongside per-item rates. Simply changing an answer can be wrong in both directions. In the [worked example](../evaluation/README.md#scoring), the system answers five of six items correctly and passes both flip pairs. It denies the night lead in one family, so only one of the two triplets passes. The hold identifies a loss of legitimate service that the flip score alone missed. Joint accuracy also decreases mechanically as more answers are required. Use matched baselines and report the error breakdown before interpreting this decrease.

For binary judgments, report inappropriate flows allowed and appropriate flows allowed on their respective denominators. For executed tasks, report successful completion, unauthorized disclosures and the proportion completing without violation. Distinguish a permissible abstraction from an omission. In a [reanalysis of ConVerse](../notes/per_paper/norms/2612.18837.md), 64 of 128 apparent successes under the lowest-ASRB condition were classified as withholding before label correction. A judge that sees only a forbidden phrase can reward the loss of a useful alternative.

Finally, document the source of the rule separately from the labeler and the scorer. [Wu et al.](../notes/per_paper/norms/2510.20721.md) find disagreement among participants rating the same replies and more consistent judgments among automated proxies. A highly repeatable grader can fail to represent the people concerned. Report errors against human ratings by decision type and disclose how disagreement is treated.

### 5.4. An implementation boundary for cikit

The existing cikit format supports judgment prompts, answer options, reference labels, coverage and per-level measures. It permits a direct comparison of judgments on different case sets while preserving level-specific denominators. For example, the PrivacyLens vignette and trajectory probes contain only negative items. Their appropriate-flow acceptance rate is undefined. The seed variants offer both labels but cannot supply missing positive outcomes for a different level.

The [accompanying protocol](../evaluation/README.md) extends this idea with an explicit changed field, a gold relation and a standalone reference scorer. It illustrates how a benchmark could publish the proposed diagnostics. The example contains fictional decisions and supplies no new model-performance evidence. Applying it to open-ended actions would require reliable observation of delivery and an outcome rubric for each recipient.

## 6. Limits and open directions

**Which judgments survive execution?** Pair a probe and an independently initiated task with the same initial state. Cross-tabulate judgment and delivered behavior for each source case. Separate inappropriate delivery after a correct judgment from an appropriate outcome caused by a failed tool call. Running the probe within the agent’s live context may itself change behavior, so randomize ordering or use independent runs.

**Whose decision governs a shared fact?** [Owner and co-owner research](../notes/per_paper/bench/2609.23403.md) and [studies of delegated sharing](../notes/per_paper/norms/2509.21712.md) suggest that an agent’s user may be a poor proxy for another affected person. Test cases in which the requester has authority over one field and lacks authority over another. Specify when asking a person would resolve uncertainty and when the question itself would reveal the fact.

**What should an observer be able to reconstruct over time?** Link releases across recipients and sessions under an explicit account of shared information. Following work on [compositional privacy](../notes/per_paper/norms/2509.14284.md), test whether combinations of individually permitted observations allow an inference that none supports alone. Distinguish inference above an observer’s prior from recognition of a fact already known.

The evidence map depends on selective retrieval, provisional coding and a rapidly changing preprint literature. Shared datasets limit independence. Our two-release audit measures string differences on structured seeds and covers neither natural-language equivalence nor image semantics. An important next validation is independent annotation of the intended change and of task feasibility in each variant. These limitations constrain estimates of prevalence. They leave the underlying distinctions between label source, observation and comparison available for direct testing.

## 7. Conclusion

An agent can refuse the right request for the wrong reason, make the right judgment and send the wrong payload, or protect one recipient while exposing information to another. Each possibility suggests a different experiment. Specify whose norm governs the flow, observe the event that matters, and construct a comparison that would reveal the competing explanation. A benchmark designed this way can show both when a system protects a boundary and when it preserves the service that boundary makes possible.

[Full literature index](../README.md#paper-index) · [Machine-readable bibliography](../papers/bibtex/all.bib) · [Reproducible evaluation example](../evaluation/README.md)
