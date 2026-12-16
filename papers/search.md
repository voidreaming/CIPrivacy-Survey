# Discovery inputs

[Review protocol](protocol.md) · [Included records](paper_matrix.csv)

## arXiv queries

Each search requested up to 600 records in descending submission order. The matched counts overlap. They describe saved records rather than all possible hits.

| Saved matches | Query |
|---:|---|
| 160 | `all:"contextual integrity"` |
| 50 | `all:"contextual privacy"` |
| 7 | `all:"contextually appropriate" AND all:privacy AND all:"language model"` |
| 17 | `all:"privacy norms" AND (all:LLM OR all:"language model" OR all:agent)` |
| 6 | `all:"information flow" AND all:privacy AND (all:LLM OR all:agents) AND all:norm` |
| 10 | `all:oversharing AND (all:LLM OR all:agent)` |
| 128 | `ti:privacy AND (ti:agent OR ti:agents OR ti:agentic) AND (all:LLM OR all:"language model")` |
| 24 | `all:"data minimization" AND (all:LLM OR all:"language model" OR all:agent)` |
| 77 | `ti:privacy AND (ti:benchmark OR ti:bench OR ti:benchmarking OR ti:evaluating) AND (all:LLM OR all:"language model")` |
| 14 | `all:"privacy reasoning" AND (all:LLM OR all:"language model")` |
| 20 | `ti:memory AND ti:privacy AND (all:LLM OR all:agent)` |
| 48 | `(ti:survey OR ti:review OR ti:SoK OR ti:systematization) AND ti:privacy AND (all:LLM OR all:"language model" OR all:agent)` |
| 3 | `all:"inappropriate disclosure" OR all:"inappropriate information flow" OR all:"inappropriate information flows"` |
| 31 | `all:"privacy preferences" AND (all:LLM OR all:"language model" OR all:agent)` |
| 29 | `(all:HIPAA OR all:GDPR) AND (all:"language models" OR all:LLM) AND all:compliance AND all:privacy` |

## Forward citation search

The original Semantic Scholar citation search used the following seeds. Counts give returned rows per seed before merging. The same citing paper can appear many times.

| Seed | Identifier | Citation rows |
|---|---|---:|
| ConfAIde | [2310.17884](https://arxiv.org/abs/2310.17884) | 388 |
| PrivacyLens | [2409.00138](https://arxiv.org/abs/2409.00138) | 300 |
| CI-Bench | [2409.13903](https://arxiv.org/abs/2409.13903) | 54 |
| AirGapAgent | [2405.05175](https://arxiv.org/abs/2405.05175) | 178 |
| OperCI | [2408.02373](https://arxiv.org/abs/2408.02373) | 62 |
| GoldCoin | [2406.11149](https://arxiv.org/abs/2406.11149) | 60 |
| PrivaCI-Bench | [2502.17041](https://arxiv.org/abs/2502.17041) | 65 |
| Position-CI | [2501.19173](https://arxiv.org/abs/2501.19173) | 13 |
| CI-RL | [2506.04245](https://arxiv.org/abs/2506.04245) | 70 |
| AgentDAM | [2503.09780](https://arxiv.org/abs/2503.09780) | 141 |
| CIMemories | [2511.14937](https://arxiv.org/abs/2511.14937) | 38 |
| MAGPIE | [2506.20737](https://arxiv.org/abs/2506.20737) | 9 |
| PrivacyInAction | [2509.17488](https://arxiv.org/abs/2509.17488) | 66 |
| MPCI-Bench | [2601.08235](https://arxiv.org/abs/2601.08235) | 4 |
| PrivacyChecklist | [2408.10053](https://arxiv.org/abs/2408.10053) | 32 |
| 123check | [2508.07667](https://arxiv.org/abs/2508.07667) | 29 |
| LLM-CI | [2409.03735](https://arxiv.org/abs/2409.03735) | 8 |
| CI-Work | [2604.21308](https://arxiv.org/abs/2604.21308) | 32 |
| AgentSCOPE | [2603.04902](https://arxiv.org/abs/2603.04902) | 14 |
| PrivacyCollapse | [2601.15220](https://arxiv.org/abs/2601.15220) | 9 |
| AgentLeak | [2602.11510](https://arxiv.org/abs/2602.11510) | 54 |
| CDI | [2603.02983](https://arxiv.org/abs/2603.02983) | 10 |
| TerrariumPriv | [2508.10880](https://arxiv.org/abs/2508.10880) | 29 |
| Firewalls | [2502.01822](https://arxiv.org/abs/2502.01822) | 59 |
| ProtectThemselves | [2502.18509](https://arxiv.org/abs/2502.18509) | 47 |
| ContextReasoner | [2505.14585](https://arxiv.org/abs/2505.14585) | 14 |
| Probing | [2604.00209](https://arxiv.org/abs/2604.00209) | 5 |
| PrivAct | [2602.13840](https://arxiv.org/abs/2602.13840) | 11 |
| CMPL | [2506.10171](https://arxiv.org/abs/2506.10171) | 11 |
| ConVerse | [2511.05359](https://arxiv.org/abs/2511.05359) | 27 |
| AgentCIBench | [2606.23189](https://arxiv.org/abs/2606.23189) | 9 |
| PiSAs | [2607.05318](https://arxiv.org/abs/2607.05318) | 7 |
