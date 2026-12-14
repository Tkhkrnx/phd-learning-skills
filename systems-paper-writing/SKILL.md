---
name: systems-paper-writing
description: Write or revise a systems paper for venues such as OSDI, SOSP, EuroSys, ATC, or NSDI when the user explicitly invokes this Skill.
---

# 系统顶会论文写作

将论文组织为一条可审查的论证链：有依据的重要问题 → 不能由已有方法充分解决的原因 → 与实际贡献形态匹配的 insight、方法、机制、系统或实证发现 → 覆盖所有 claim 的证据与限制。不要预设每篇论文都必须提出新机制，也不要把实现规模、组件罗列或泛泛的“novel/efficient”当作论文贡献。

保留用户已经验证的术语、设计边界和实测结果；没有实现或实验支撑的内容必须标为设计假设或待验证项。需要完整论文结构、venue 细则或投稿前检查时，再读取 [参考指南](references/systems-paper-writing-guide.md)。

## 工作流

继承当前项目《写作指南》的七问、关键取舍及理由、用户确认的原文和实测证据。先界定允许修改的部分，合并已批准方案与后续补充，按范围交付并检查差异。换范文、例子或指标时，检查读者是否会据此期待一项已排除的贡献。遇到会改变结论的冲突再讨论。只加载任务所需的指南。

检查可读性时，按首次阅读顺序走到关键判断，只用此前正文和当前图表复述它。读者能从哪里知道对象是谁、数字怎么算、结果为何改变判断？找出第一处必须偷看后文或依赖项目背景才能理解的地方。在首次需要处补最短的解释，用原数据核算容易误解的比较。材料缺失时指出缺口，别替作者编出中间步骤。

- 重组、续写、学习范文或核对章节关系时用[全文论证](../shared/writing/manuscript-argument.md)。引言按摘要的逻辑展开，各段补足下一步需要的信息。
- 润色或双语对照时用[学术表达](../shared/writing/academic-expression.md)。
- 选图、绘制、重绘或检查版面时用[论文图表设计](../shared/writing/paper-figure-design.md)。
- 盘点实验或决定补测时用[实验证据设计](../shared/expert-skill-references/experiment_evidence_design.md)。投稿前审查用[独立评审](../shared/writing/manuscript-review.md)。

按任务加载[共用写作与修订流程](../shared/writing/paper-writing-workflow.md)：贡献/结构修改先梳理论证，引用疑问查原文支撑，单纯润色只做表达检查，审稿修订维护意见到修改和验证的对应关系。不要每次全套运行，也不要让风格规则改写证据强度。

1. 明确系统对象、目标 venue、核心问题、最接近工作、已有实现/数据与论文 claim。先识别论文的真实贡献形态，再把 problem statement、核心贡献和预期证据各压缩成一句可检查的话。
2. 建立 claim–evidence 表：每条 contribution 映射到 motivation 数据、关键设计决策、对应的实验问题和图/表。先暴露没有证据的 claim，再决定补实验、缩小范围或改写。
3. 构造 Introduction 的叙事弧线：场景、困难与重要性依据 → existing approaches → 缺口/失败原因 → 核心 insight 或发现 → 工作概览 → 可验证贡献 → 结果预览。避免从背景直接跳到方案。
4. 让 Motivation 用合适的测量、案例、已有研究或因果解释说明后果，先说明简单做法为何受限；方法、设计或分析部分按证据导出的挑战展开，每个关键选择都说明取舍、替代方案和依据。
5. 按实际主张组织 Evaluation，先明确要排除的解释，再给公平对照、观察和结论。围绕端到端收益的工作优先给整体比较；测量或方法论文按证据依赖安排正确性、适用性与代价。
6. 显式写出与最近相关工作的区别；检查图注、abstract 与术语是否精确，每项结果是否支撑一个引言中的 claim。

## 交付形式

根据用户请求输出其需要的一个或多个工件：

- 论文叙事、section outline 或段落重写；
- claim–evidence、challenge–design 或实验问题映射；
- reviewer-style 缺口清单与最小补证据计划；
- 图表计划、abstract 或 related-work differentiation；
- 按来源指南执行的投稿前审计。

## 强制检查

- 不把大量工程工作、已有系统的同构重实现或过小的 idea 包装为顶会创新。
- 核对每项设计所回应的困难、依据和取舍。
- 比较最强且可比的替代做法。声称某个设计带来收益时，给消融或能隔离其作用的等价证据。
- 不回避 overhead、limitation 与 degenerate case；它们是论文边界的一部分。
- 不把未运行的实验、未实现的机制或预期结果写成已经证实的事实。

## 参考资料

- [系统领域顶会论文写作指南](references/systems-paper-writing-guide.md)：完整的结构、图表、语言与投稿前 checklist。
