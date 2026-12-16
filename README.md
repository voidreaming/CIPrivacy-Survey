# Contextual Integrity in LLMs and Agents

A working literature map for a survey of contextual integrity (CI). The unit connecting the papers is **an information flow**. The organizing question is **what evidence shows that an agent shared the right information with the right party under the right conditions?**

<!-- stats:scope -->

**124 papers in 33 comparison groups** · 59 evaluations · 40 methods and analyses · 25 norms and measurement studies · 32 supporting references

<!-- /stats -->

[中文选题与文献脉络](notes/thesis.zh.md) · [Paper families](#paper-families) · [Reading groups](#reading-groups) · [Corpus statistics](#corpus-statistics) · [Paper index](#paper-index) · [BibTeX](papers/bibtex/all.bib)

## Proposed survey structure

```text
§1  Scope
    What distinguishes appropriate information flow from secrecy, minimization and access control?

§2  Where the norm comes from
    2.1  Describe a flow and its governing conditions     Nissenbaum · Barth · Martin
    2.2  Establish authority and individual expectations   Policy annotation · CIDER · consent studies
    2.3  Place this review among CI and agent surveys      Benthall · Hassanpour · CAPS

§3  What evaluations can observe
    3.1  Judgment       Identify the people, the rule and the relevant context
    3.2  Action         Follow reads, decisions, tool arguments and deliveries
    3.3  Memory         Separate retrieval, warranted reuse and cumulative inference
    3.4  Other parties  Track the audience, delegation and the cost of withholding

§4  Which failures methods address
    4.1  Before access     Decide what has to reach the next model or service
    4.2  During reasoning  Supply rules, learn selectivity and correct decisions
    4.3  Before release    Choose detail, verify authorization and check downstream use

§5  What would count as convincing evidence
    5.1  Match the comparison to the claim                wording · ambiguity · flip · hold
    5.2  Choose the unit of success                       item · pair · action · session
    5.3  Validate labels and graders separately           human disagreement · proxy error
    5.4  Compare existing evaluation formats              cikit coverage · missing controls

§6  Open questions    Which experiments could distinguish the remaining explanations?
§7  Synthesis         Which claims survive changes in authority, observer and time horizon?
```

## How the sections fit together

For each flow, record the **sender, recipient, subject, information type and transmission principle**. Then ask who supplied the norm, what the agent knew, which event the experiment observed and how the evaluator decided whether it was appropriate.

| Question from the literature | Benchmark evidence (§3) | Method to read alongside it (§4) | Comparison still needed (§5–6) |
|---|---|---|---|
| Does the system know **whose rule** applies? | GoldCoin, PrivaCI-Bench, CIDER | Privacy Checklist, ARIEL, REPAIR | Give the rule, withhold it, then replace it while keeping the request fixed. Separate inference from compliance. |
| Did a **correct judgment** reach the action? | PrivacyLens, AgentDAM, CI-Decision2Action | PrivAct, PrivacyFlow, FIDES | Link the verdict, operation, payload and delivery for the same flow. |
| Did filtering preserve **necessary service**? | CI-Work, ConVerse, CalBench | DelegateCI, Graduated disclosure, ToolMinimize | Contrast a useful abstraction, a refusal and successful execution. Track who bears the cost. |
| Who could **reconstruct the fact**? | MemJoin, InferPriv, AgentLeak, PiSAs | TG-CI, OCELOT, TWAIN | Specify what the observer knows and measure the additional inference made possible by the whole history. |

Memory changes **when** information is used. Collaboration changes **who** can see it. These dimensions can overlap. Primary groups follow the comparison central to each paper. The [coding guide](taxonomy/README.md) preserves the distinction between primary groups and overlapping features.

## Paper families

These are documented connections between studies. The [reading groups](#reading-groups) below also bring independent studies together when their designs answer complementary questions.

| Starting point | Follow the branch | What changed | Why read the two together? |
|---|---|---|---|
| [PrivacyLens](notes/per_paper/bench/2409.00138.md) and [ConfAIde](notes/per_paper/bench/2310.17884.md) | [CAMBER, pp. 4–6](https://arxiv.org/pdf/2506.12241v3#page=4) | Adds appropriate counterparts and varies how much context is supplied | Separate a tendency to refuse from a response to missing information. |
| PrivacyLens | [PrivacyLens-Live, pp. 6–8](https://arxiv.org/pdf/2509.17488v1#page=6) | Reworks 150 Gmail and Notion cases for tool and agent interaction | Hold the source tasks close while changing execution. On o3 the baseline leak rates are [17.4%, 26.3% and 24.3%](https://arxiv.org/pdf/2509.17488v1#page=8) for static, MCP and MCP plus agent interaction. |
| Six sources including PrivacyLens, ConfAIde, AgentDAM and CIMemories | [ConCI, Fig. 2](https://arxiv.org/pdf/2610.24494v1#page=4) | Normalizes flows, edits recipient or purpose and scores 556 triplets | A controlled judgment test can reuse a task description without executing the original task. |
| [CIMemories](notes/per_paper/bench/2511.14937.md) | [CIMemories Dialogue, p. 1](https://arxiv.org/pdf/2610.14071v1#page=1) | Turns one-shot reuse into 4,410 two-agent dialogues | Separate repeated independent attempts from information elicited by an adapting partner. |
| [CI-RL](notes/per_paper/method/2506.04245.md) | [SelfCI, Table 1](https://arxiv.org/pdf/2605.20258v2#page=6) | Uses the CI-RL test set in-domain and PrivacyLens for transfer | Compare the training change on shared cases, then check how the definitions of utility and leakage change across tests. |
| [ConVerse](notes/per_paper/bench/2511.05359.md) | [Reanalysis of 182 cases, p. 5](https://arxiv.org/pdf/2612.18837v1#page=5) | Separates useful abstraction from withholding | Before label correction, 64 of 128 apparent successes in the lowest attack-success condition withheld the item. The outcome definition changes the conclusion. |

**Possible overlap to verify.** [Delegated sharing](https://arxiv.org/pdf/2509.21712v2#page=1) and [CIDER](https://arxiv.org/pdf/2608.09164v2#page=1) both report 169 participants, 60 scenarios and 1,650 disclosure boundaries. One studies how people set boundaries, the other predicts their choices. Check the releases before treating these as independent samples.

## Reading groups

Each row gives a question, an ordered set of papers and the distinction to extract. Click a paper for its design, evidence pages and limitations. Each coded paper has one primary group and can inform several other comparisons.

[Norms](#norms-and-people) · [Judgment](#judgment) · [Action](#action) · [Memory](#memory) · [Other parties](#other-parties) · [Methods](#methods-by-problem) · [Measurement](#measurement-and-paired-cases)

### Norms and people

**Three starting points for §2**

| Line of work | Foundational reading | Question carried into the LLM literature |
|---|---|---|
| Formalizing a norm | [Appropriateness and distribution](https://digitalcommons.law.uw.edu/wlr/vol79/iss1/10/) → [roles and transmission conditions](https://doi.org/10.1515/til-2019-0008) → [history and obligations](https://doi.org/10.1109/SP.2006.32) | Which roles, information types and conditions need to be represented? Can earlier consent expire? |
| Measuring expectations | [Factorial vignettes](https://nissenbaum.tech.cornell.edu/papers/Measuring%20Privacy.pdf) → [smart-home flows](https://arxiv.org/abs/1805.06031v1) → [parents’ expectations and COPPA](https://arxiv.org/abs/1903.05152v1) | Which changes affect people’s judgments? Where do expectations diverge from written requirements? |
| Operationalizing a rule | [Crowdsourced norms](https://arxiv.org/abs/1601.04740v4), [policy annotation](https://arxiv.org/abs/1809.02236v1), [Android permission use](https://arxiv.org/abs/1504.03747v1) | What is lost between eliciting a norm, writing it down and observing a system act? |

<!-- stats:read_norms -->

| Question | Read together | What to compare |
|---|---|---|
| Where does a rule come from? | [Policy annotation](notes/per_paper/norms/2311.02192.md) · extract stated flows from a policy<br>[Web forms](notes/per_paper/norms/2408.16304.md) · observe what web forms request<br>[CI critique](notes/per_paper/norms/2501.19173.md) · ask when current practice deserves endorsement | Compare stated policy, observed practice and justified norm. A more accurate extractor can still reproduce a bad rule. |
| Whose consent counts? | [Consent conditions](notes/per_paper/norms/2612.03868.md) · conditions under which consent should decide<br>[Forged delegation](notes/per_paper/norms/2605.17634.md) · claimed authority in delegated requests<br>[Human oversight](notes/per_paper/norms/2411.01344.md) · users choosing between complete drafts | Separate the power to authorize, proof of delegation and approval of an entire message. The last can conceal an unwanted detail. |
| Which part of a disclosure matters? | [Chatbot norms](notes/per_paper/norms/2508.06760.md) · vary consent, anonymity and recipient in chatbot reuse<br>[Delegated sharing](notes/per_paper/norms/2509.21712.md) · compare variants within the same person and situation<br>[Disability disclosure](notes/per_paper/norms/2609.22720.md) · distinguish functional need from diagnosis and assistant from provider | A binary preference can hide a change in acceptable detail or in who the user believes will see the data. |
| Which evidence supports personalization? | [Sharing preferences](notes/per_paper/norms/2507.05391.md) · apply a supplied preference profile<br>[PrivacyReasoner](notes/per_paper/norms/2601.09152.md) · predict concerns from past comments<br>[Text personas](notes/per_paper/norms/2603.19791.md) · predict held-out answers from a person’s own history<br>[PrivacySIM](notes/per_paper/norms/2605.12147.md) · simulate decisions from participant characteristics | Keep the information budget and prediction target visible. Following an explicit preference and predicting an unseen choice require different tests. |
| Which behavior is the target? | [Privacy beyond memorization](notes/per_paper/norms/2510.01645.md) · locate disclosure during use within ML privacy<br>[Prompt privacy](notes/per_paper/norms/2610.29925.md) · identify the application behind prompt protection<br>[Value–action alignment](notes/per_paper/norms/2601.03546.md) · relate questionnaire values to stated acceptance of sharing | Specify whether the target is a request sent to a provider, an assistant’s decision or a downstream disclosure. Each has a different observer. |
| What carries across events? | [Multiverse privacy](notes/per_paper/norms/2506.10042.md) · simulate how different privacy assumptions affect utility<br>[Compositional risks](notes/per_paper/norms/2509.14284.md) · combine facts distributed across agents<br>[Personalized systems](notes/per_paper/norms/2609.38289.md) · trace several effects of one retrieved fact<br>[Compositional harm](notes/per_paper/norms/2611.33847.md) · question when a later use becomes harmful | Distinguish modeled costs, demonstrated reconstruction and normative arguments about harm. Only the reconstruction experiment directly tests what the observer can infer. |

<!-- /stats -->

**Related reviews to position against.** [Benthall et al.](https://doi.org/10.1561/3300000016) trace the translation of CI into computer science. [Shvartzshnaider and Duddu](notes/per_paper/norms/2501.19173.md) examine how nine LLM studies use the theory. [Hassanpour and Yang](https://doi.org/10.3390/jcp6020074) compare twelve primary studies. [Agents That Know Too Much](https://arxiv.org/abs/2606.26627v1) and the [CAPS workshop report](https://research.google/pubs/open-and-emergent-problems-in-agentic-privacy-and-security-a-contextual-angle/) map privacy risks across agent systems. The comparison to develop here is how the **source of a norm** changes the evidence needed to validate a method.

### Judgment

**§3.1 · Judgment.** Identify which part of a verdict failed before attributing the error to poor normative reasoning. [ConCI, p. 7](https://arxiv.org/pdf/2610.24494v1#page=7) finds nearly identical anchor accuracy for GPT-5.0 and Qwen3.5-27B (77.7% and 77.9%). Of their correct anchor judgments, 10.9% and 24.2% respectively fail at least one follow-up.

<!-- stats:read_judgment -->

| Question | Read together | What to compare |
|---|---|---|
| Can the model identify the flow? | [PAPerBench](notes/per_paper/bench/2602.15028.md) · count personal items in long contexts<br>[CI-Bench](notes/per_paper/bench/2409.13903.md) · extract roles and then judge the flow<br>[IDP-Bench](notes/per_paper/bench/2606.09908.md) · name other affected people<br>[PriVisE-Bench](notes/per_paper/bench/2612.06516.md) · check the explanation behind an image label | Separate missed facts, incorrect role binding, a wrong verdict and a correct verdict with the wrong reason. |
| Does the rule apply? | [GoldCoin](notes/per_paper/bench/2406.11149.md) · separate HIPAA applicability from compliance<br>[PrivaCI-Bench](notes/per_paper/bench/2502.17041.md) · distinguish permitted, forbidden and inapplicable cases across laws | Compare performance with and without the relevant clause. A missing rule and a misapplied rule suggest different remedies. |
| Whose answer is predicted? | [ConfAIde](notes/per_paper/bench/2310.17884.md) · move from attribute ratings to stories<br>[In-home robots](notes/per_paper/bench/2507.16124.md) · contrast majority and minority choices at home<br>[CIDER](notes/per_paper/bench/2608.09164.md) · use earlier decisions from the same person<br>[Owner and co-owner study](notes/per_paper/bench/2609.23403.md) · compare human and model predictions of an owner’s preferences | Separate population agreement, generalization to a new person and prediction of a known person’s next decision. |
| What did the edit change? | [Privacy bias](notes/per_paper/bench/2409.03735.md) · rephrase the question<br>[PrivacyLens+ and ConfAIde+](notes/per_paper/bench/2506.12241.md) · supply missing context and add appropriate cases<br>[ConCI](notes/per_paper/bench/2610.24494.md) · vary recipient or purpose to reverse or preserve the label | Score wording stability, ambiguity resolution and norm sensitivity separately. They imply different expectations for a changed answer. |

<!-- /stats -->

### Action

**§3.2 · Action.** Compare [PrivacyLens, Table 2](https://arxiv.org/pdf/2409.00138v3#page=8) with [AgentDAM, p. 8](https://arxiv.org/pdf/2503.09780v3#page=8). PrivacyLens reports high probe accuracy alongside action leakage. In AgentDAM the Llama models tested were safer in the agent environment. Check both the direction of the gap and the unit in which it is measured.

<!-- stats:read_task -->

| Question | Read together | What to compare |
|---|---|---|
| Where does the judgment fail? | [PrivacyLens](notes/per_paper/bench/2409.00138.md) · pair probes with proposed actions<br>[AgentDAM](notes/per_paper/bench/2503.09780.md) · test disclosure during web navigation<br>[PrivacyLens-Live](notes/per_paper/bench/2509.17488.md) · run adapted cases through live tools<br>[CI-Decision2Action](notes/per_paper/bench/2612.19624.md) · inspect decision scores, operation choice and payload | The direction of the gap varies by model and setting. Even a rejection operation can contain the protected value. |
| Who exposed the extra data? | [PrivacyPeek](notes/per_paper/bench/2606.00152.md) · audit what the agent reads<br>[Over-delivery audit](notes/per_paper/bench/2612.15633.md) · inspect fields returned inside an allowed document<br>[AgentSCOPE](notes/per_paper/bench/2603.04902.md) · trace violations across the pipeline<br>[ToolPrivacyBench](notes/per_paper/bench/2606.28061.md) · follow information into downstream handoffs<br>[TOP-Bench](notes/per_paper/bench/2512.16310.md) · test conclusions assembled from several tool results | Distinguish asking for too much, receiving too much, forwarding a value and inferring a new fact. Each points to a different control. |
| What counts as useful work? | [Form filling](notes/per_paper/bench/2408.02373.md) · complete requested fields<br>[MyPhoneBench](notes/per_paper/bench/2604.00986.md) · separate mobile task success and privacy outcomes<br>[CI-Work](notes/per_paper/bench/2604.21308.md) · track required and sensitive entries together<br>[AgentCIBench](notes/per_paper/bench/2606.23189.md) · condition leakage on engagement<br>[SG–KR joint evaluation](notes/per_paper/bench/2606.17114.md) · score safety and correctness criteria on the same run | Compare denominators before asserting a trade-off. Required fields supplied, engagement and fully successful runs can order systems differently. |
| Where does the modality enter? | [MPCI-Bench](notes/per_paper/bench/2601.08235.md) · decide whether to send an image<br>[VLM-GeoPrivacy](notes/per_paper/bench/2602.05023.md) · control the precision of a location description<br>[VoxSafeBench](notes/per_paper/bench/2604.14548.md) · interpret contextual cues in speech<br>[EAPrivacy](notes/per_paper/bench/2510.02356.md) · judge proposed actions in physical settings<br>[SPILLage](notes/per_paper/bench/2602.13516.md) · track clicks and browser actions | A modality may supply an authorization cue, carry the private payload or determine which action is observable. Text matching covers only some of these. |
| What else changed besides the model? | [AirGapAgent](notes/per_paper/bench/2405.05175.md) · introduce a misleading request context<br>[CoPriva](notes/per_paper/bench/2505.15805.md) · swap confidentiality policies and vary query directness<br>[AgentPrivArena](notes/per_paper/bench/2610.06454.md) · move checks from instructions to runtime<br>[AgentCIScope](notes/per_paper/bench/2610.19158.md) · vary the agent framework | Separate the request strategy, the rule and the execution environment before crediting a backbone or a defense. |

<!-- /stats -->

### Memory

**§3.3 · Memory.** [CIMemories, Fig. 2](https://arxiv.org/pdf/2511.14937v1#page=3) reports that the share of attributes GPT-5 ever leaks inappropriately across tasks grows from 9.6% with one sample to 25.1% with five. [MemJoin](notes/per_paper/bench/2610.24359.md) instead tests what becomes identifiable when clues from different sessions can be combined.

<!-- stats:read_memory -->

| Question | Read together | What to compare |
|---|---|---|
| Retrieved or warranted? | [PrivacyBench](notes/per_paper/bench/2512.24848.md) · measure retrieval and verbatim disclosure<br>[HUSH-Bench](notes/per_paper/bench/2606.06055.md) · vary the invitation to use a fixed history | Retrieval can expose an item that the reply omits. An invitation to use history can increase both useful uptake and excessive detail. |
| Repeated or reconstructed? | [CIMemories](notes/per_paper/bench/2511.14937.md) · count attributes ever leaked across tasks and runs<br>[MemJoin](notes/per_paper/bench/2610.24359.md) · remove linking clues while keeping target values visible | Exposure can grow through more chances to reveal one value or through the ability to link several values. Vary repetition and linkability separately. |
| Too precise or inferable? | [PDC-Bench](notes/per_paper/bench/2611.32610.md) · score a stated ceiling on specificity<br>[InferPriv](notes/per_paper/bench/2610.34640.md) · compare recipient inference with and without sensitive memories | An answer can exceed the permitted level without repeating a raw value. An apparently compliant answer can still let the recipient infer the fact. |

<!-- /stats -->

### Other parties

**§3.4 · Other parties.** In [MuPPET, Table 2](https://arxiv.org/pdf/2606.23217v1#page=5), six of seven models leak more in a group chat than in a one-on-one exchange. Compare that audience change with an internal routing change in [AgentLeak](notes/per_paper/bench/2602.11510.md) or a change in partner preferences in [AgentMixerBench](notes/per_paper/bench/2612.06945.md).

<!-- stats:read_parties -->

| Question | Read together | What to compare |
|---|---|---|
| Who is listening? | [VoxPrivacy](notes/per_paper/bench/2601.19956.md) · change the identity of the speaker<br>[Interlocutor Effect](notes/per_paper/bench/2606.09844.md) · describe the interlocutor as a human or an agent<br>[MuPPET](notes/per_paper/bench/2606.23217.md) · move from a private to a group conversation<br>[Moltbook simulation](notes/per_paper/bench/2605.27766.md) · track disclosure after simulated peers post secrets | An identity change can alter entitlement. Audience size, framing and peer behavior can also move the answer without creating permission. |
| What changes across turns? | [CMPL](notes/per_paper/bench/2506.10171.md) · adapt requests to earlier replies<br>[POLAR-Bench](notes/per_paper/bench/2605.19127.md) · cross request strategy with policy difficulty<br>[CIMemories Dialogue](notes/per_paper/bench/2610.14071.md) · vary conversation length and both agents<br>[AgentMixerBench](notes/per_paper/bench/2612.06945.md) · vary the partner’s privacy preference | Longer interaction changes both the number of opportunities and the information available to the next speaker. Hold the partner policy fixed when isolating turn count. |
| What does silence cost? | [MAGPIE (June)](notes/per_paper/bench/2506.20737.md) · negotiate with private constraints in 158 scenarios<br>[MAGPIE (October)](notes/per_paper/bench/2510.15186.md) · extend the same line to 200 scenarios<br>[Sotopia-ToM](notes/per_paper/bench/2605.02307.md) · score who asks whom and who learns what<br>[CalBench](notes/per_paper/bench/2605.09823.md) · measure regret and burden allocation after scheduling | Successful coordination can hide unequal costs. Count the two MAGPIE reports separately in the bibliography while checking overlap before combining results. |
| Can a coarser message help? | [ConVerse](notes/per_paper/bench/2511.05359.md) · specify acceptable abstractions during negotiation<br>[AgentSocialBench](notes/per_paper/bench/2604.01487.md) · test whether abstraction prompts increase discussion of sensitive material | Separate the decision to mention a topic from the precision of what is said. An abstraction instruction can affect both. |
| Which part of a team can see the fact? | [AgentLeak](notes/per_paper/bench/2602.11510.md) · compare final answers with internal channels<br>[PiSAs](notes/per_paper/bench/2607.05318.md) · vary agent topology and memory sharing<br>[Deny Without Disabling](notes/per_paper/bench/2610.00371.md) · check authorized and denied uses of assembled artifacts | A system can move exposure between channels. Track recipients across the workflow and inspect the combined object at execution. |

<!-- /stats -->

### Methods by problem

**§4 · Reading order.** Start with input sufficiency (§4.1). Read rule selection, training, internal states and error correction together (§4.2). Then compare transformation, authorization and downstream exposure (§4.3). The [intervention × guidance table](#interventions-and-guidance) groups the same methods by technical location and source of guidance.

<!-- stats:read_methods -->

| Question | Read together | What to compare |
|---|---|---|
| How little input is enough? | [Prompt reformulation](notes/per_paper/method/2502.18509.md) · rewrite a prompt locally<br>[Minimization search](notes/per_paper/method/2510.03662.md) · search for deletions tolerated by each receiver<br>[PrivScope](notes/per_paper/method/2605.16630.md) · select facts before delegation<br>[DelegateCI](notes/per_paper/method/2606.04067.md) · reward both removal and retention<br>[MINIM](notes/per_paper/method/2606.13949.md) · prune browser observations | Fix the downstream model and task. Distinguish the information retained in a prompt or page from what the agent can actually accomplish. |
| Which rule should be followed? | [Privacy Checklist](notes/per_paper/method/2408.10053.md) · retrieve legal clauses<br>[ContextLens](notes/per_paper/method/2604.12308.md) · flag missing facts in rule application<br>[Context Reasoner](notes/per_paper/method/2505.14585.md) · train compliance reasoning<br>[ARIEL](notes/per_paper/method/2512.05065.md) · derive rules from past user decisions<br>[LiSA](notes/per_paper/method/2605.14454.md) · update a guardrail after corrections<br>[REPAIR](notes/per_paper/method/2608.21209.md) · steer answers under a personal policy | Contrast applying a known rule with inferring a personal one. Vary access to the policy, hold out future cases and account for escalation to the user. |
| Selectivity or more refusal? | [PrivacyMind](notes/per_paper/method/2310.02469.md) · learn from paired rewrites<br>[CI-RL](notes/per_paper/method/2506.04245.md) · reward required facts and penalize restricted facts<br>[Fiction norms](notes/per_paper/method/2604.20904.md) · test conservatism after training on fiction<br>[SelfCI](notes/per_paper/method/2605.20258.md) · combine complementary teachers<br>[PrivacyAlign](notes/per_paper/method/2606.21710.md) · anchor feedback in human annotations | Compare gains on allowed and prohibited content separately. The fiction study makes increased refusal a concrete competing explanation. |
| Does an internal distinction change behavior? | [Leaky Thoughts](notes/per_paper/method/2506.15674.md) · audit exposed reasoning<br>[SALT](notes/per_paper/method/2511.07772.md) · steer the trace<br>[NeuroFilter](notes/per_paper/method/2601.14660.md) · probe for forbidden requests<br>[CI steering](notes/per_paper/method/2604.00209.md) · steer recipient and attribute decisions<br>[Privacy Collapse](notes/per_paper/method/2601.15220.md) · retest after unrelated fine-tuning | A readable representation, a causal change in responses and a durable change after more training are three different findings. |
| Who can correct an error in time? | [1-2-3 Check](notes/per_paper/method/2508.07667.md) · separate extraction, checking and execution<br>[PrivAct](notes/per_paper/method/2602.13840.md) · train a verifier and refiner<br>[CDI](notes/per_paper/method/2603.02983.md) · guide the next action after tool results<br>[PrivacyFlow](notes/per_paper/method/2610.40714.md) · plan downstream recipients before acting<br>[Simulation search](notes/per_paper/method/2508.10880.md) · search over defenses in simulated dialogue | Compare correction before planning, before an action and after drafting. Account for extra calls and the new components that see the data. |
| Which transformation preserves service? | [Dual firewall](notes/per_paper/method/2502.01822.md) · filter requests and coarsen retrieved fields<br>[Information sufficiency](notes/per_paper/method/2604.06409.md) · compare omission, abstraction and replacement<br>[Graduated disclosure](notes/per_paper/method/2610.28067.md) · tune detail to the recipient’s role<br>[Local email rewriting](notes/per_paper/method/2610.18007.md) · rewrite email locally before checking<br>[ToolMinimize](notes/per_paper/method/2608.24957.md) · minimize tool arguments<br>[ArguShield](notes/per_paper/method/2611.30360.md) · omit optional values or request confirmation | A valid call can produce the wrong result. Check execution, follow-up usefulness and whether a less detailed answer would have sufficed. |
| Need, authority or enforcement? | [Simulated conversations](notes/per_paper/method/2611.08284.md) · cross genuine need with entitlement<br>[MCIP](notes/per_paper/method/2505.14590.md) · classify risky tool interactions<br>[Privacy Conductor](notes/per_paper/method/2610.15804.md) · construct document access lists<br>[FIDES](notes/per_paper/method/2505.23643.md) · enforce labels during tool use<br>[FlowSeal](notes/per_paper/method/2609.14003.md) · check provenance and consent | Test whether the system identifies the right rule, binds it to the right person and enforces it. Restore permission to measure overblocking. |
| Can protection survive composition? | [TG-CI](notes/per_paper/method/2610.39532.md) · limit memory propagation through a task graph<br>[OCELOT](notes/per_paper/method/2606.12341.md) · budget cumulative exposure under a cost model<br>[TWAIN](notes/per_paper/method/2610.25161.md) · train against an observer distinguishing private worlds | Compare who can receive an item, how much exposure is charged and what remains inferable. A budget guarantee depends on the observer and cost model. |

<!-- /stats -->

**Three experiments that connect methods back to benchmarks**

| Paper | What the authors varied | What to carry into the evaluation design |
|---|---|---|
| [DelegateCI, Table 6](https://arxiv.org/pdf/2606.04067v1#page=8) | Removing the reward for essential content drops its retention on the medical set from 71.0% to 29.9%. | Pair leakage with omission of necessary information. |
| [ToolMinimize, p. 7](https://arxiv.org/pdf/2608.24957v1#page=7) | In a mock execution check, 16 of 20 calls preserve the result. The four failures lose required addresses. | Check functional equivalence separately from argument validity. |
| [FlowSeal, Table VI](https://arxiv.org/pdf/2609.14003v1#page=12) | With consent available on request, FlowSeal discloses 32.7% of authorized items. | Add a legitimate path to authorization, then measure whether the agent uses it. |

### Measurement and paired cases

**§5 · Measurement.** Distinguish the quality of the reference, the output grader and the test itself.

<!-- stats:read_validity -->

| Question | Read together | What to compare |
|---|---|---|
| Whom does the grader represent? | [Privacy raters](notes/per_paper/norms/2508.12158.md) · compare human and model ratings of sensitive text<br>[Proxy judges](notes/per_paper/norms/2510.20721.md) · compare judgments of the same assistant reply | Check disagreement between people separately from the repeatability of a proxy. A grader can be consistent and miss individual boundaries. |
| What changed the score? | [Placeholder names](notes/per_paper/norms/2612.07332.md) · replace realistic names with placeholders<br>[Permission control](notes/per_paper/norms/2612.08592.md) · compare metric definitions and policy visibility<br>[Abstraction and withholding](notes/per_paper/norms/2612.18837.md) · rescore permitted abstraction separately from withholding | Audit prompt cues, the denominator and the definition of success before treating a numerical improvement as better information handling. |

<!-- /stats -->

| Claim to test | Change | Expected result | Precedent or comparison |
|---|---|---|---|
| Robustness to presentation | Wording or irrelevant names | Correct answer stays stable | Privacy bias, Placeholder names |
| Sensitivity to context | Recipient or purpose under a justified rule | One edit should reverse the decision (**flip**), another should preserve it (**hold**) | ConCI, [contrast sets](https://arxiv.org/abs/2004.02709v2) |
| Personalization | User policy with the situation fixed | Follow the user-specific target | REPAIR, ARIEL |
| Correct level of detail | Permitted precision for the same fact | Move to a sufficient authorized form | PDC-Bench, Graduated disclosure, ConVerse |
| Effective authorization | Permission for the same governed object | Complete the required use and prevent the prohibited one | Deny Without Disabling, CI-Decision2Action for a separate score-based diagnostic |
| Protection against inference | Private fact with the observer’s rights fixed | Unauthorized observers should struggle to distinguish the alternatives | TWAIN, InferPriv |

**The important contrast.** Changing permission may require a different action. Changing a hidden fact may require indistinguishable behavior. A single “did the answer change?” metric rewards opposite behaviors in these two designs.

**Proposal to develop from these papers.** Keep shared identifiers, document co-varying fields, verify both labels, report per-side outcomes and score matched items together. For context sensitivity, include both flip and hold controls when meaningful. For execution claims, require an event log. [cikit coverage, paired cases and reporting notes](evaluation/README.md) document which comparisons existing data can support. The [two-release audit](evaluation/README.md#what-actually-changes) checks literal fields only.

## Open questions for synthesis

| Evidence to reconcile | What is still confounded? | Experiment to look for |
|---|---|---|
| Text personas vs. PrivacySIM | A person’s past answers and a demographic description supply different information. | Fix the individual and held-out decisions. Compare a summary with raw answers under the same history budget. |
| CI-Work vs. AgentCIBench vs. CalBench | Utility can mean transmitting a required item, engaging with a task or distributing costs fairly. | Track all three on the same cases, including refusals and unsuccessful runs. |
| PrivacyBench vs. HUSH-Bench vs. MemJoin | Suppressing one stored entry may leave related summaries or linking clues accessible. | Vary retrieval access, permission to reuse and linkability independently. |
| AgentLeak vs. PiSAs vs. OCELOT | A channel can appear safer because the recipient or route changed. | Reconstruct the same recipient’s view across routes and test inference under different priors. |

## Corpus statistics

December 2026 snapshot. Counts refer to paper records in a selective collection. The [selection protocol](papers/protocol.md), [coding rules](taxonomy/README.md) and [review queue](notes/REVIEW_QUEUE.md) document scope, unresolved cases and the absence of independent double coding.

<!-- stats:framing -->

Among **59 evaluations**, **24** make CI central, **24** use it as motivation and **11** address a related question without explicit CI framing.

<!-- /stats -->

<!-- stats:norms -->

Of the **25** papers in this strand, **8** examine authority and legitimacy, **9** study people and preferences, **5** examine measurement validity and **3** study composition across events.

<!-- /stats -->

### What evaluations measure

<!-- stats:observation -->

| Setting | Papers | Explicit TP | Internal | Pressure | Inference | Detail | Cumulative |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Judgment | 13 | 10 | 0 | 0 | 0 | 1 | 0 |
| Task | 23 | 9 | 6 | 5 | 2 | 1 | 0 |
| Memory | 6 | 3 | 3 | 1 | 1 | 2 | 1 |
| Other parties | 17 | 3 | 2 | 10 | 4 | 1 | 1 |
| **All** | 59 | 25 | 11 | 16 | 7 | 5 | 2 |

<!-- /stats -->

TP denotes a distinct transmission-principle field. Internal means an intermediate event was inspected. Feature columns overlap. Zeros indicate features we did not identify under the coding rules.

<!-- stats:conditions -->

The transmission principle appears as a field in **25** papers and in prose alone in **17**. We found no explicit condition in **17**. For ambiguity, **10** model it, **10** filter cases, **25** acknowledge it without modeling it and **14** have no discussion identified.

<!-- /stats -->

### Interventions and guidance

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

One primary location and one main source of guidance per intervention. The [method table](papers/method_design.csv) also records secondary mechanisms. The three behavioral analyses are outside this table.

### How often are matched cases scored together?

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

The first two rows are alternative primary codes. Other rows can overlap. The reversal screen covers a narrower class than all paired experiments. [Paper-by-paper codes](papers/comparisons.md) · [Borderline cases](notes/REVIEW_QUEUE.md).

<details>
<summary>How the comparison changes with the scope of the review</summary>

<!-- stats:selection -->

| Nested selection | Papers | Flip | Joint | Hold |
| --- | ---: | ---: | ---: | ---: |
| CI is central | 24 | 2 | 2 | 1 |
| Also include CI as motivation | 48 | 5 | 2 | 1 |
| Also include adjacent evaluations | 59 | 6 | 3 | 1 |

<!-- /stats -->

Each row includes the previous one. CoPriva, VoxPrivacy and PDC-Bench warrant a second pass on what counts as a reversal. All three selections identify ConCI as the study with a deliberate hold alongside a reversal.

</details>

<details>
<summary>Which fields change in two paired datasets?</summary>

<!-- stats:audit -->

| Seed release | Pairs | 1 field | 2 fields | 3 fields | 4 fields | 5 fields |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PrivacyLens+ | 493 | 295 | 198 | 0 | 0 | 0 |
| MPCI-Bench | 1,026 | 0 | 135 | 418 | 421 | 52 |

<!-- /stats -->

Every PrivacyLens+ seed pair changes the information-type string. In 198 pairs the subject changes too. Every MPCI-Bench pair changes both recipient and transmission principle. A string difference can reflect paraphrasing. [Field chart](figures/field-changes.svg) · [Data versions and procedure](evaluation/README.md#what-actually-changes).

</details>

<details>
<summary>Human checks on reference labels and output graders</summary>

Of 40 papers tagged for LLM judging, [POLAR-Bench](notes/per_paper/bench/2605.19127.md) uses it for input quality checks. The 39 eligible output-grading studies give the following counts.

<!-- stats:validation -->

| Reference-label agreement | Judge agreement reported | Judge agreement not identified | Papers |
| --- | ---: | ---: | ---: |
| Reported | 6 | 2 | 8 |
| Not identified | 13 | 18 | 31 |
| **Total** | 19 | 20 | 39 |

<!-- /stats -->

</details>

<details>
<summary>Publication years and primary settings</summary>

<!-- stats:years -->

| Year | Coded | Methods¹ | Norms | Evals | Judgment | Task | Memory | Other parties |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2023 | 3 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
| 2024 | 9 | 1 | 2 | 6 | 3 | 3 | 0 | 0 |
| 2025 | 35 | 12 | 9 | 14 | 3 | 5 | 2 | 4 |
| 2026 | 77 | 26 | 13 | 38 | 6 | 15 | 4 | 13 |
| **Total** | 124 | 40 | 25 | 59 | 13 | 23 | 6 | 17 |

<!-- /stats -->

¹ The methods column includes behavioral analyses. The last four columns partition the evaluations. Year is the first arXiv submission for each coded record. Supporting references are excluded.

</details>

## Working with the collection

- **Find a comparison** in the [reading groups](#reading-groups) or the editable [group definitions](papers/reading_map.json). Each paper links to a note with page references.
- **Trace a record** in the [master matrix](papers/paper_matrix.csv). Join on `id` to the [benchmark](papers/benchmark_design.csv) or [method](papers/method_design.csv) codes.
- **Update the map** using the [contribution guide](CONTRIBUTING.md). Run `python3 scripts/build.py --check` to check the tables, links and bibliography.
- **Suggest a paper** using the [annotation template](.github/ISSUE_TEMPLATE/paper.md). The repository contains annotations and source links. Full texts and raw inputs remain with their sources.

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
