---
name: hpc-paper-writing
description: Write or revise an HPC paper for venues such as SC, PPoPP, ICS, or HPDC when the user explicitly invokes this Skill.
---

# HPC 论文写作

将论文组织为一条可验证的性能证据链：应用或算法的重要性 → 可量化的硬件/算法瓶颈 → 由该瓶颈导出的优化 → 公平、可复现的性能证据。不要把工程实现量或单一 speedup 当作贡献。

保留用户已有的术语、实测数据和结论；没有实测证据时，明确标为待验证，不要补造数字或性能归因。需要完整论文结构、venue 细则或投稿前检查时，再读取 [参考指南](references/hpc-paper-writing-guide.md)。

## 工作流

继承当前项目《写作指南》的七问、用户确认的原文和实测证据。先界定允许修改的部分，合并已批准方案与后续补充，按范围交付并检查差异。已定研究主线直接沿用，遇到会改变结论的冲突再讨论。只加载任务所需的指南。

- 重组、续写、学习范文或核对章节关系时用[全文论证](../shared/writing/manuscript-argument.md)。引言按摘要的逻辑展开，各段补足下一步需要的信息。
- 润色或双语对照时用[学术表达](../shared/writing/academic-expression.md)。
- 选图、绘制、重绘或检查版面时用[论文图表设计](../shared/writing/paper-figure-design.md)。
- 盘点实验或决定补测时用[实验证据设计](../shared/expert-skill-references/experiment_evidence_design.md)。投稿前审查用[独立评审](../shared/writing/manuscript-review.md)。

按任务加载[共用写作与修订流程](../shared/writing/paper-writing-workflow.md)：贡献/结构修改先梳理论证，引用疑问查原文支撑，单纯润色只做表达检查，审稿修订维护意见到修改和验证的对应关系。硬件、精度、测量范围和失败案例不得在润色时消失。

1. 明确论文对象、目标 venue、硬件/编程模型、问题规模、对比对象和当前材料（提纲、稿件、结果或 profiler trace）。参考贡献类型选叙事重心，允许跨类型和实证工作。
2. 建立 claim–evidence 表：每个贡献或性能结论必须对应问题证据、优化机制、测量指标和图/表。对越界主张提出证据支持的改写，保留用户锁定内容。
3. 构建 motivation：用 profiling breakdown、瓶颈归因、peak-efficiency gap 与 scaling bottleneck 量化优化空间。让每个优化点可追溯到一个已测瓶颈。
4. 按“问题 → insight → 方法 → 开销分析”展开每个优化，并说明其利用的算法或硬件性质；给出必要的伪代码、示意图或定量模型。
5. 从计算量、访存、通信、并行度、资源利用、重叠或工作量变化中找出实测收益来源。在同等工作与质量下比较，明确精度变化的代价。区分算子、模块、应用与端到端结果，跨层推断要有对应测量。
6. 摘要突出解决的困难、核心原理、最强发现与定量依据。根据主张选择扩展性、峰值效率、硬件对照或模型验证。优先报告可解释的绝对量和适用条件。

## 交付形式

根据用户请求输出其需要的一个或多个工件：

- 论文叙事或 section outline；
- 逐段重写/审阅意见，保留原稿可取之处；
- claim–evidence、优化–瓶颈或实验–问题映射；
- 图表与实验计划；
- 按来源指南执行的投稿前缺口清单。

## 强制检查

- 不把不同硬件、精度或编译选项的结果当作公平比较。
- 不用“efficient”“near-linear”“significant”等空泛表述替代绝对数字、peak fraction 或 parallel efficiency。
- 不让 Design 与 Motivation 脱节；每个优化都要回答“消除了哪个瓶颈、为何预计有效”。
- 节点内与跨节点扩展分别论证，按固定总工作或固定每单元工作选择 strong/weak scaling。
- 不把未执行的实验、未验证的瓶颈归因或预期 speedup 写成事实。

## 参考资料

- [高性能计算领域顶会论文写作指南](references/hpc-paper-writing-guide.md)：完整的结构、图表、术语与投稿前 checklist。
