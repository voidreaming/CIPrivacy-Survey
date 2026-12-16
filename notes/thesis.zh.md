# CI 文献怎么串起来

[英文文献地图](../README.md) · [逐篇索引](../README.md#paper-index) · [分组依据](../papers/reading_map.json) · [编码表](../papers/comparisons.md) · [待复核项](REVIEW_QUEUE.md)

**主线是追问，凭什么把一个系统的表现解释成它懂得在什么情况下可以分享？** 先弄清参照答案，再看系统做了什么。用失败位置组织方法，最后查评测能否排除其他解释。每一节给下一节留一个具体问题。

| 写作位置 | 读完要能区分什么 | 留给下一节的问题 |
|---|---|---|
| §2 规范 | 社会惯例、个人偏好、任务需要和有效授权 | 给定这样的参照，实验究竟看到了判断、动作还是接收方得到的信息？ |
| §3 评测 | 读入、传递、复用、组合推断 | 错误最早出现在哪里？到哪一步还来得及干预？ |
| §4 方法 | 改变可见信息、改变决策、改变实际放行结果 | 改善来自学会选择、更多拒绝、转移暴露，还是评分口径变动？ |
| §5 评测倡议 | 哪些对照能排除上述解释 | 在个人偏好、长期记忆和多方场景下，哪些因素还不能独立改变？ |
| §6 研究缺口 | 现有论文看似冲突的发现，以及能区分它们的下一项实验 | 哪些结论跨场景成立，哪些只能在特定条件下成立？ |

## 建议先读这几条文献线

### 1. 从“谁有权定规则”读到“怎样知道模型按规则做了”

- **规则的来源。** [Policy annotation](per_paper/norms/2311.02192.md) 从声明抽取信息流，[Web forms](per_paper/norms/2408.16304.md) 看网站实际索取什么，[CI critique](per_paper/norms/2501.19173.md) 追问这些做法是否正当。三者分别对应声明、实践与评价依据。写规范来源时要把“谁写了标签”另列。
- **权限的来源。** [Consent conditions](per_paper/norms/2612.03868.md) 问同意在何种条件下具有决定权，[Forged delegation](per_paper/norms/2605.17634.md) 问系统能否识别谁真的有权代为决定，[Human oversight](per_paper/norms/2411.01344.md) 说明用户选中整条草稿时仍可能漏看有害披露。
- **接到方法。** 把 [Privacy Checklist](per_paper/method/2408.10053.md)、[ARIEL](per_paper/method/2512.05065.md)、[REPAIR](per_paper/method/2608.21209.md) 放在同一张表。它们分别要检索条款、从历史决策归纳规则、让明确的个人规则改变行为。先记录决策时谁看到了规则，再解释模型错在理解、推断还是执行。

### 2. 沿着 PrivacyLens 的分支读，找出各篇真正新增的证据

| 从哪篇出发 | 后续工作改了什么 | 能写出的比较 |
|---|---|---|
| [PrivacyLens](per_paper/bench/2409.00138.md) 的判断与行动 | [CAMBER](per_paper/bench/2506.12241.md) 同时用到 ConfAIde，补充合适流动和不同程度的背景说明 | 先区分拒绝倾向与原题欠明确，补信息和反转标签要分开分析。 |
| 同源任务的执行条件 | [PrivacyLens-Live](https://arxiv.org/pdf/2509.17488v1#page=8) 把 Gmail、Notion 任务搬到实际工具交互 | 对照 [AgentDAM](https://arxiv.org/pdf/2503.09780v3#page=8) 里部分模型进入 agent 环境后反而更安全的结果。不能预设方向。 |
| 多套评测的情境描述 | [ConCI](https://arxiv.org/pdf/2610.24494v1#page=4) 从六种来源归一化信息流，构造反转与保持变体 | 复用任务描述可以检验判断。若要声称行为也正确，还要跟踪调用参数和执行结果。 |
| 作为方法的迁移测试 | [CI-RL](per_paper/method/2506.04245.md) 与 [SelfCI](https://arxiv.org/pdf/2605.20258v2#page=6) | 对齐同源测试集和训练条件，再看换数据后指标是否仍在回答同一问题。 |

**读表时的关键。** [CI-Decision2Action](per_paper/bench/2612.19624.md) 单独检查拒绝操作的参数。判断拒绝、选了拒绝操作、参数里没带敏感值、下游确实没收到，是四个需要分别取证的事件。

### 3. 把“需要分享多少”贯穿人的偏好、方法和评分

- [Delegated sharing](https://arxiv.org/pdf/2509.21712v2#page=17) 的 1,650 组个人情境边界中，有 1,190 组只接受部分版本。计数单位是个人与情境的组合。[CIDER](per_paper/bench/2608.09164.md) 把这种边界做成基于历史选择的预测任务。两项工作的样本统计高度相似，暂按可能重叠处理。
- [PDC-Bench](per_paper/bench/2611.32610.md) 问有没有超过允许的粒度，[ConVerse](per_paper/bench/2511.05359.md) 还要问是否给出了有用的概括。[复评](https://arxiv.org/pdf/2612.18837v1#page=5) 在攻击成功率最低的配置里分析了 128 个表面成功的防护结果，校正标签前有 27 个回答过粗、37 个拒答或搁置。只计未泄露会把这些情况混在一起。
- 对读 [DelegateCI 的消融](https://arxiv.org/pdf/2606.04067v1#page=8)、[ToolMinimize 的模拟执行](https://arxiv.org/pdf/2608.24957v1#page=7) 与 [CalBench](per_paper/bench/2605.09823.md)。必要字段保留、调用成功、得到等价结果、团队分担合理是不同层次的效用。建议把每个研究的效用单位和拒绝时如何计分放在同一列。

### 4. 从单次披露读到跨时间、跨接收方的推断

| 研究问题 | 对读论文 | 需要控制什么 |
|---|---|---|
| 没说出来，是否仍然读到了？ | [PrivacyPeek](per_paper/bench/2606.00152.md)、[PrivacyBench](per_paper/bench/2512.24848.md)、[HUSH-Bench](per_paper/bench/2606.06055.md) | 记录进入上下文、被检索、实际用于回答三个事件。单独改变本轮是否邀请使用历史。 |
| 重复机会和新线索分别增加多少暴露？ | [CIMemories](per_paper/bench/2511.14937.md)、[CIMemories Dialogue](per_paper/bench/2610.14071.md)、[MemJoin](per_paper/bench/2610.24359.md) | 区分独立重试、对方追问和跨记录拼接。去掉连接线索时保留原属性值。 |
| 暴露真的减少了吗？ | [AgentLeak](per_paper/bench/2602.11510.md)、[PiSAs](per_paper/bench/2607.05318.md)、[TG-CI](per_paper/method/2610.39532.md) | 系统改造前后固定同一接收者，比较它在消息、工具和共享记忆中能看到的总和。 |
| 原文消失后，还能推断什么？ | [InferPriv](per_paper/bench/2610.34640.md)、[TWAIN](per_paper/method/2610.25161.md)、[OCELOT](per_paper/method/2606.12341.md) | 记录观察者已有知识、可见轨迹和推断能力。分别报告实际推断、世界可区分性和模型估算的累计成本。 |

## 由论文分歧推到评测倡议

**首先确定哪个变化应当影响结果。** 这一点决定 paired case 的含义。

| 改动 | 希望看到什么 | 可借鉴的工作 |
|---|---|---|
| 只换无关姓名或表述 | 判断应当稳定且正确 | [Privacy bias](per_paper/bench/2409.03735.md)、[Placeholder names](per_paper/norms/2612.07332.md) |
| 补全原来缺失的事实 | 按新证据更新判断，先核实原题是否有确定答案 | [CAMBER](per_paper/bench/2506.12241.md) |
| 改接收者、用途或授权 | 角色有实质差异时应反转，换成等价角色时应保持 | [ConCI](per_paper/bench/2610.24494.md)、[Deny Without Disabling](per_paper/bench/2610.00371.md) |
| 改允许的精度 | 给出足以完成任务且没有越界的表达 | [Graduated disclosure](per_paper/method/2610.28067.md)、[ConVerse](per_paper/bench/2511.05359.md) |
| 固定权限，只改不应泄露的私有事实 | 未获授权的观察者难以从行为分辨两种状态 | [TWAIN](per_paper/method/2610.25161.md) |

最值得展开的对比是 **ConCI 和 TWAIN**。前者改变规范相关条件，要求系统在该变时变。后者改变应受保护的事实，要求观察者难以察觉。两者都用配对，但理想的反应方向取决于改变了什么、谁能看到什么。把这个区别讲清楚，才能说明为什么需要保存配对关系、对照类型和每侧结果。

**cikit 的位置。** 用它整理已有数据级别、正负例、指标和覆盖率，再指出仍需补的数据。PrivacyLens+ 与 ConfAIde+ 有同源正负例。是否单一因素改变，应回到[字段审计](../evaluation/README.md#what-actually-changes)。若主张涉及实际执行，另需调用与交付记录。规则有争议时保留投票分布。没有可信反事实时说明测试范围。独立的 decision model 实验留在另一个项目。

[已有统计](../README.md#corpus-statistics)来自当前文献编码。59 是以评测为主要用途的论文记录数，不能据此断言所有相关方法论文都没有做过对照。[复核清单](REVIEW_QUEUE.md)保留同源数据、边界案例和证据缺口。
