---
name: research-problem-formulation
description: Formulate and pressure-test a systems research problem when the user explicitly invokes this Skill.
---

# Research Problem Formulation

Turn a phenomenon or research idea into a defensible declarative problem, or conclude that the proposed problem is not established.

Read this entrypoint in full. If output is truncated, retrieve missing lines in bounded sections, including the relevant sections of routed references. Keyword matches alone can omit decision rules.

## Before writing the first three answers

Explain why the ordinary path exists, what the next step needs and when the two diverge. Use the narrowest conditions that support the claim. A reader unfamiliar with the project should be able to predict both a costly case and a case where the current method suffices.

Test the three answers together. Give the strongest existing alternative its intended configuration. If it removes the stated difficulty, revise the proposed problem and motivation around any consequential remaining constraint. If no research gap survives, report the useful engineering adaptation. If a gap survives, name the unmet condition and the evidence that distinguishes it from a configuration choice. Preserve approved wording and flag a conflict for review. Keep this reasoning within the requested answers.

## First full answer

For a full formulation, deliver these three answers in order, starting with the first synthesis you share for discussion. An explicit request for one part narrows the response to that part. Select relevant methods broadly, then keep only those that change the judgment, supply a serious alternative or establish a necessary principle. Never pad the table to reach three rows.

1. **What the problem is.** Render two separately labeled paragraphs under Question 1, each with one abstract-opening sentence by default. Split a sentence if needed to explain the ordinary path without stacked jargon. In Chinese, put **背景：** before the sentence introducing the setting, actors and relevant operating conditions. After a blank line put **问题：** before the declarative sentence stating the unresolved difficulty and its consequence in that setting. Use equivalent labels for the requested language. For a detailed guide explicitly requested by the user, expand within those same two paragraphs. Place illustrations and evidence in the later answers.
2. **Why it matters.** Explain who bears the cost, how it arises and which decision or outcome changes. Ground importance in evidence, a concrete case or a credible causal argument. When proposing a motivating experiment, describe the comparison and target outcome in everyday language, including what would weaken the motivation. If the claim is that a factor changes which action works, compare the same viable actions across the relevant conditions and measure the cost of ignoring that factor. Label proposed tests as such. The best action in hindsight gives an upper bound. To claim that recognizing a feature actually helps, choose using only information available before the decision and evaluate on fresh cases.
3. **Why existing work still fails.** Use one Chinese table: 类别 | 相关工作文章 | 已解决的问题与优势 | 为什么仍不足以解决本文问题. Use direct, adjacent and foundational work as three internal groups in that order. Name each displayed category by its technique or a short description of what it does. Never use relevance labels as category names or prefixes. Cite primary sources in column two and identify simple controls as such. Attribute each capability and condition to its source. In the last column explain what remains when the method is correctly configured. Credit sufficient solutions.

Compare the scope of guarantees as well as the number of items supported. When moving from one type to a heterogeneous combination, identify the new interactions, assumptions or decisions and what existing methods can reuse. A responsibility explicitly delegated to another layer can establish demand. Check whether that layer already supplies it before claiming a gap. Neither a specialized solution nor broader coverage alone settles novelty or superiority.

When working one question at a time, present the current answer and the substantive choice behind it. Carry forward approved wording separately from proposed edits. For Question 1, remove local names, the proposed architecture and the most dramatic failure. Restore only details necessary to explain the operating condition. Trace who does what, why the current mechanism is reasonable in general, and which requirement it misses here.

Build Question 2 from each consequential clause of Question 1. Search existing traces, including unfavorable runs, before proposing measurements. Establish actual exposure with a denominator, isolate the cause under current practice, and connect it to the affected outcome. A selected sample can illustrate a cost without estimating its prevalence. For each missing link, design the smallest motivating comparison: what varies, what stays fixed, how to observe the outcome independently and what would weaken the premise. Check for hidden work, overlap and changed demand. Retain useful context. Reserve the proposed method's speedup, implementation variants and ablations for evaluation. Let the claims determine the number of studies.

Build Question 3 from primary sources beyond the motivating examples. Within each family preserve differences that change applicability: which version supports which operation, under which assumptions, and whether it was proposed, implemented or deployed. Split a row when merging would transfer one system’s capability or limitation to another. Distinguish a demonstrated limitation from an unmeasured comparison. Use prior results or a targeted experiment when they change this judgment. End with the strongest remaining question, if one survives. End the table with a short introduction-ready synthesis of what is solved, what remains and why it matters.

When scale or manual effort motivates a study, distinguish available options, actual joint use, and changes people must handle. Establish each with its own denominator. Test how a competent practitioner using reusable tools fares on real changes, including routine cases where that approach suffices. Trace remaining errors through existing decisions to user impact. A large catalog alone cannot establish burden. Keep a fair head-to-head evaluation if the paper later claims an advantage over that practice.

## Core workflow

Recover the user’s actual objective and constraints before inheriting a framing. Keep requested output formats, motivating examples and borrowed methods distinct from the underlying difficulty. Separate observed facts, desired outcomes, causal hypotheses and proposed solutions. Keep unresolved claims provisional.

When asked to reconsider an existing paper's problem, derive the common difficulty from the decisions in its main results before accepting the title or opening. Set aside the lead example. Does the proposed problem still explain why the other results matter? If it leaves a central result unexplained, compare the two plausible readings in the answer. Say what comparison each would require and why one fits better. Keep a narrow reading when the rest only illustrates or validates it. Preserve settled choices and distinguish the intended problem from what the experiments establish.

Derive search terms and counterqueries from each decisive claim. Test the strongest simple alternative and distinguish a missing capability from missing evidence. “It lacks our complete system” cannot establish a gap. Return a judgment about reality, importance and whether any substantive challenge remains.

## Collaboration contract

When the user corrects the meaning of a phrase, follow that correction through the motivation, nearest-work comparison and any agreed idea that depends on it. Keep the other confirmed choices. Recover meaning from the surrounding passages in the discussion, project material and applicable references.

Lead with evidence, an expert candidate formulation, and the strongest counterexample rather than a questionnaire. When a user-owned boundary or interpretation can change the problem, ask one focused question that elicits their reasoning, correction, or evidence; yes/no approval alone is not convergence. Do not finish a consequential formulation as an agent-only monologue, but do not manufacture an extra turn when the user's supplied reasoning already resolves the boundary.

## Load on demand

- Read [deep formulation workflow](references/deep-workflow.md) for a broad new problem, a contested prior-work boundary, or revision of a frozen problem/RQ package.
- Read `../shared/expert-skill-references/research_evidence_acquisition.md` for every new-problem judgment and before revising any claim about importance, novelty, or unresolved status; use its problem-boundary route only.
- Read `../shared/expert-skill-references/llm_inference_three_layer_framework.md` only when an LLM inference/serving problem spans model, workload, and runtime layers.
- Use `topic-paper-finder` only as a bounded academic-discovery backend when the current evidence search needs it.
- If the user explicitly appoints an expert peer to answer or challenge this work, read [authorized expert-peer collaboration](../shared/expert-skill-references/expert_peer_collaboration.md); otherwise keep the ordinary human collaboration above.

## Boundaries

- A problem remains meaningful after removing the proposed solution. “How to optimize X”, “build X”, and “we lack our X” are objectives or solution requests, not problem statements.
- Do not invent a failure, cause, metric, or literature gap to make a candidate look academic.
- Keep problem, challenge, mechanism, and experimental RQ distinct.
- Treat snippets and broad literature volume as discovery signals, not proof.
- Preserve confirmed wording and evidence roles during revision unless the user reopens them.

## Completion

If the user also asks for an agreed core idea, connect it after these answers. Defer team assignments until the requested stage.

Before delivering a completed formulation, follow up on each missing line of work that could change the gap. Put unresolved access limits or genuinely untested comparisons beside the affected rows. A discussion draft can surface an open question while the investigation continues.

Finish only when the user can defend an abstract-level, paper-ready account of: **what the problem is**, **why it matters**, and **why existing work still fails**. The problem itself must be a declarative condition or limitation, not a how-to question or solution objective. Include the evidence boundary and a condition that would narrow or invalidate the framing. If the user asks to move into method design, writing, experiments, or implementation, hand off the confirmed state and continue as normal execution or another explicitly requested Skill.

Put supporting evidence and open tests alongside the relevant motivation or comparison. Preserve scientific qualifiers in the two-sentence opening so a proposed counterexample stays provisional.

For a converged project research task or an explicit file-output request, use [the seven-question output format](../shared/expert-skill-references/seven_question_research_outputs.md) after the first three answers stabilize. Create or update the project's single `写作指南` with Questions 1–3, the supported chapter and figure guidance, and clearly unresolved Questions 4–7. This file output does not replace the evidence search or user collaboration above; early exploratory and conversation-only turns remain live-first.
