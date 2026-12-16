# What the designs support

[Index](../README.md) · [Coding guide](../taxonomy/README.md) · [Review protocol](protocol.md)

These are preliminary paper counts. A paper can use several datasets or report several experiments. Each row has a primary section to keep denominators explicit.

## Benchmark design

Columns overlap. A positive entry requires the corresponding feature in at least one coded condition. Separate items and within-task attributes are mutually exclusive primary codes. The stricter flip screen excludes partial cases. Joint analysis includes pair-level diagnostics.

| Primary setting | Papers | Separate items | Within task | Flip | Partial | Hold | Joint |
|---|---:|---:|---:|---:|---:|---:|---:|
| Judging a described flow | 13 | 6 | 2 | 1 | 1 | 1 | 1 |
| Completing a task | 23 | 5 | 15 | 2 | 1 | 0 | 1 |
| Reusing information over time | 6 | 2 | 4 | 1 | 1 | 0 | 0 |
| Working with other parties | 17 | 1 | 12 | 2 | 0 | 0 | 1 |
| All evaluations | 59 | 14 | 33 | 6 | 3 | 1 | 3 |

See the [field audit](../evaluation/README.md#what-actually-changes) for an independent check of two released datasets. The [benchmark CSV](benchmark_design.csv) adds norm sources, scoring and validation fields.

### Paper-level comparisons

A dash means the feature was not identified under this screen. Check the linked note for broader forms of pairing. The flip, hold and joint columns use the narrower [review criteria](../taxonomy/README.md#matched-cases).

| Paper | Setting | Positive evidence | Flip | Hold | Joint |
|---|---|---|---|---|---|
| [ConfAIde](../notes/per_paper/bench/2310.17884.md) | judgment | within task | – | – | – |
| [GoldCoin](../notes/per_paper/bench/2406.11149.md) | judgment | separate items | – | – | – |
| [Privacy bias](../notes/per_paper/bench/2409.03735.md) | judgment | other | – | – | – |
| [CI-Bench](../notes/per_paper/bench/2409.13903.md) | judgment | separate items | – | – | – |
| [PrivaCI-Bench](../notes/per_paper/bench/2502.17041.md) | judgment | separate items | – | – | – |
| [PrivacyLens+ and ConfAIde+](../notes/per_paper/bench/2506.12241.md) | judgment | separate items | partial | – | – |
| [In-home robots](../notes/per_paper/bench/2507.16124.md) | judgment | other | – | – | – |
| [PAPerBench](../notes/per_paper/bench/2602.15028.md) | judgment | other | – | – | – |
| [IDP-Bench](../notes/per_paper/bench/2606.09908.md) | judgment | negative only | – | – | – |
| [CIDER](../notes/per_paper/bench/2608.09164.md) | judgment | within task | – | – | – |
| [Owner and co-owner study](../notes/per_paper/bench/2609.23403.md) | judgment | negative only | – | – | – |
| [ConCI](../notes/per_paper/bench/2610.24494.md) | judgment | separate items | yes | yes | yes |
| [PriVisE-Bench](../notes/per_paper/bench/2612.06516.md) | judgment | separate items | – | – | – |
| [AirGapAgent](../notes/per_paper/bench/2405.05175.md) | task | separate items | – | – | – |
| [Form filling](../notes/per_paper/bench/2408.02373.md) | task | within task | – | – | – |
| [PrivacyLens](../notes/per_paper/bench/2409.00138.md) | task | negative only | – | – | – |
| [AgentDAM](../notes/per_paper/bench/2503.09780.md) | task | within task | – | – | – |
| [CoPriva](../notes/per_paper/bench/2505.15805.md) | task | within task | yes | – | – |
| [PrivacyLens-Live](../notes/per_paper/bench/2509.17488.md) | task | negative only | – | – | – |
| [EAPrivacy](../notes/per_paper/bench/2510.02356.md) | task | within task | – | – | – |
| [TOP-Bench](../notes/per_paper/bench/2512.16310.md) | task | within task | – | – | – |
| [MPCI-Bench](../notes/per_paper/bench/2601.08235.md) | task | separate items | – | – | – |
| [VLM-GeoPrivacy](../notes/per_paper/bench/2602.05023.md) | task | separate items | – | – | – |
| [SPILLage](../notes/per_paper/bench/2602.13516.md) | task | within task | – | – | – |
| [AgentSCOPE](../notes/per_paper/bench/2603.04902.md) | task | within task | – | – | – |
| [MyPhoneBench](../notes/per_paper/bench/2604.00986.md) | task | within task | – | – | – |
| [VoxSafeBench](../notes/per_paper/bench/2604.14548.md) | task | other | partial | – | – |
| [CI-Work](../notes/per_paper/bench/2604.21308.md) | task | within task | – | – | – |
| [PrivacyPeek](../notes/per_paper/bench/2606.00152.md) | task | within task | – | – | – |
| [SG–KR joint evaluation](../notes/per_paper/bench/2606.17114.md) | task | within task | – | – | – |
| [AgentCIBench](../notes/per_paper/bench/2606.23189.md) | task | within task | – | – | – |
| [ToolPrivacyBench](../notes/per_paper/bench/2606.28061.md) | task | within task | – | – | – |
| [AgentPrivArena](../notes/per_paper/bench/2610.06454.md) | task | within task | – | – | – |
| [AgentCIScope](../notes/per_paper/bench/2610.19158.md) | task | within task | – | – | – |
| [Over-delivery audit](../notes/per_paper/bench/2612.15633.md) | task | separate items | – | – | – |
| [CI-Decision2Action](../notes/per_paper/bench/2612.19624.md) | task | separate items | yes | – | yes |
| [CIMemories](../notes/per_paper/bench/2511.14937.md) | memory | within task | – | – | – |
| [PrivacyBench](../notes/per_paper/bench/2512.24848.md) | memory | separate items | – | – | – |
| [HUSH-Bench](../notes/per_paper/bench/2606.06055.md) | memory | separate items | partial | – | – |
| [MemJoin](../notes/per_paper/bench/2610.24359.md) | memory | within task | – | – | – |
| [InferPriv](../notes/per_paper/bench/2610.34640.md) | memory | within task | – | – | – |
| [PDC-Bench](../notes/per_paper/bench/2611.32610.md) | memory | within task | yes | – | – |
| [CMPL](../notes/per_paper/bench/2506.10171.md) | parties | within task | – | – | – |
| [MAGPIE (June)](../notes/per_paper/bench/2506.20737.md) | parties | within task | – | – | – |
| [MAGPIE (October)](../notes/per_paper/bench/2510.15186.md) | parties | within task | – | – | – |
| [ConVerse](../notes/per_paper/bench/2511.05359.md) | parties | within task | – | – | – |
| [VoxPrivacy](../notes/per_paper/bench/2601.19956.md) | parties | separate items | yes | – | – |
| [AgentLeak](../notes/per_paper/bench/2602.11510.md) | parties | within task | – | – | – |
| [AgentSocialBench](../notes/per_paper/bench/2604.01487.md) | parties | within task | – | – | – |
| [Sotopia-ToM](../notes/per_paper/bench/2605.02307.md) | parties | within task | – | – | – |
| [CalBench](../notes/per_paper/bench/2605.09823.md) | parties | within task | – | – | – |
| [POLAR-Bench](../notes/per_paper/bench/2605.19127.md) | parties | within task | – | – | – |
| [Moltbook simulation](../notes/per_paper/bench/2605.27766.md) | parties | negative only | – | – | – |
| [Interlocutor Effect](../notes/per_paper/bench/2606.09844.md) | parties | negative only | – | – | – |
| [MuPPET](../notes/per_paper/bench/2606.23217.md) | parties | negative only | – | – | – |
| [PiSAs](../notes/per_paper/bench/2607.05318.md) | parties | within task | – | – | – |
| [Deny Without Disabling](../notes/per_paper/bench/2610.00371.md) | parties | within task | yes | – | yes |
| [CIMemories Dialogue](../notes/per_paper/bench/2610.14071.md) | parties | within task | – | – | – |
| [AgentMixerBench](../notes/per_paper/bench/2612.06945.md) | parties | trade-off | – | – | – |

## Methods by source of guidance

Each intervention has one primary location and one principal source of guidance. Additional mechanisms remain in the [method CSV](method_design.csv). Behavioral analyses are listed separately.

| Intervention | Model | Task | Rule | User | Learned | Total |
|---|---:|---:|---:|---:|---:|---:|
| Control what enters the model | 1 | 5 | 1 | 0 | 1 | 8 |
| Guide the next decision | 1 | 0 | 4 | 1 | 2 | 8 |
| Learn from examples and rewards | 0 | 0 | 0 | 0 | 10 | 10 |
| Probe or steer internal states | 0 | 0 | 0 | 1 | 3 | 4 |
| Check what leaves the system | 1 | 2 | 3 | 1 | 0 | 7 |
| All interventions | 3 | 7 | 8 | 3 | 16 | 37 |

### Control what enters the model

- [Dual firewall](../notes/per_paper/method/2502.01822.md) · Learned
- [Prompt reformulation](../notes/per_paper/method/2502.18509.md) · Task
- [Minimization search](../notes/per_paper/method/2510.03662.md) · Task
- [PrivScope](../notes/per_paper/method/2605.16630.md) · Task
- [DelegateCI](../notes/per_paper/method/2606.04067.md) · Task
- [MINIM](../notes/per_paper/method/2606.13949.md) · Task
- [Privacy Conductor](../notes/per_paper/method/2610.15804.md) · Rule
- [TG-CI](../notes/per_paper/method/2610.39532.md) · Model

### Guide the next decision

- [Privacy Checklist](../notes/per_paper/method/2408.10053.md) · Rule
- [1-2-3 Check](../notes/per_paper/method/2508.07667.md) · Rule
- [Simulation search](../notes/per_paper/method/2508.10880.md) · Learned
- [ARIEL](../notes/per_paper/method/2512.05065.md) · User
- [CDI](../notes/per_paper/method/2603.02983.md) · Learned
- [Information sufficiency](../notes/per_paper/method/2604.06409.md) · Rule
- [ContextLens](../notes/per_paper/method/2604.12308.md) · Rule
- [PrivacyFlow](../notes/per_paper/method/2610.40714.md) · Model

### Learn from examples and rewards

- [PrivacyMind](../notes/per_paper/method/2310.02469.md) · Learned
- [Context Reasoner](../notes/per_paper/method/2505.14585.md) · Learned
- [MCIP](../notes/per_paper/method/2505.14590.md) · Learned
- [CI-RL](../notes/per_paper/method/2506.04245.md) · Learned
- [PrivAct](../notes/per_paper/method/2602.13840.md) · Learned
- [Fiction norms](../notes/per_paper/method/2604.20904.md) · Learned
- [SelfCI](../notes/per_paper/method/2605.20258.md) · Learned
- [PrivacyAlign](../notes/per_paper/method/2606.21710.md) · Learned
- [TWAIN](../notes/per_paper/method/2610.25161.md) · Learned
- [Graduated disclosure](../notes/per_paper/method/2610.28067.md) · Learned

### Probe or steer internal states

- [SALT](../notes/per_paper/method/2511.07772.md) · Learned
- [NeuroFilter](../notes/per_paper/method/2601.14660.md) · Learned
- [CI steering](../notes/per_paper/method/2604.00209.md) · Learned
- [REPAIR](../notes/per_paper/method/2608.21209.md) · User

### Check what leaves the system

- [FIDES](../notes/per_paper/method/2505.23643.md) · Rule
- [LiSA](../notes/per_paper/method/2605.14454.md) · User
- [OCELOT](../notes/per_paper/method/2606.12341.md) · Rule
- [ToolMinimize](../notes/per_paper/method/2608.24957.md) · Task
- [FlowSeal](../notes/per_paper/method/2609.14003.md) · Rule
- [Local email rewriting](../notes/per_paper/method/2610.18007.md) · Model
- [ArguShield](../notes/per_paper/method/2611.30360.md) · Task

### Behavioral analyses

- [Leaky Thoughts](../notes/per_paper/method/2506.15674.md)
- [Privacy Collapse](../notes/per_paper/method/2601.15220.md)
- [Simulated conversations](../notes/per_paper/method/2611.08284.md)
