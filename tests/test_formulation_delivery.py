"""Regression for labels lost during entrypoint/guide simplification.

This guards the presentation contract. The independent first-response cases
check whether the actual prose and literature comparison are useful.
"""
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class FormulationDeliveryTests(unittest.TestCase):
    def test_both_delivery_routes_specify_the_chinese_labels_in_question_one(self):
        for relative, marker in [
            ("research-problem-formulation/SKILL.md", "1. **What the problem is."),
            ("shared/expert-skill-references/seven_question_research_outputs.md", "1. **问题是什么？"),
        ]:
            with self.subTest(relative=relative):
                text = (ROOT / relative).read_text(encoding="utf-8")
                first_answer = text.split(marker, 1)[1].split("\n2. ", 1)[0]
                self.assertRegex(first_answer, r"\*\*背景：\*\*.*?\*\*问题：\*\*")

    def test_literature_table_separates_method_category_and_papers_on_each_route(self):
        header = "类别 | 相关工作文章 | 已解决的问题与优势 | 为什么仍不足以解决本文问题"
        for relative in (
            "research-problem-formulation/SKILL.md",
            "research-problem-formulation/references/deep-workflow.md",
            "shared/expert-skill-references/seven_question_research_outputs.md",
        ):
            with self.subTest(relative=relative):
                self.assertIn(header, (ROOT / relative).read_text(encoding="utf-8"))

    def test_relevance_is_internal_on_all_routes(self):
        for route in ("research-problem-formulation/SKILL.md",
                      "research-problem-formulation/references/deep-workflow.md",
                      "shared/expert-skill-references/seven_question_research_outputs.md"):
            text = (ROOT / route).read_text(encoding="utf-8")
            with self.subTest(route=route):
                self.assertIn("three internal groups", text)
                self.assertIn("technique or a short description", text)
                self.assertIn("Never use relevance labels", text)
                self.assertNotIn("one row per category", text)

    def test_accepted_example_renders_two_distinct_paragraphs(self):
        text = (ROOT / "shared/tests/research_workflow_requirements_zh.md").read_text(encoding="utf-8")
        first_answer = text.split("1. **问题是什么？**", 1)[1].split("\n2. ", 1)[0]
        self.assertRegex(first_answer, re.compile(
            r"^   \*\*背景：\*\*[^。！？\n]+。\n\n   \*\*问题：\*\*[^。！？\n]+。$", re.M
        ))

    def test_independent_review_fixture_keeps_the_counterexample(self):
        guide = (ROOT / "shared/tests/research_workflow_requirements_zh.md").read_text(encoding="utf-8")
        case = guide.split("## 独立复盘验收", 1)[1].split("## ", 1)[0]
        prompt, rubric = case.split("**判读**", 1)
        # Validate the test input, not the model's performance on it.
        changes = re.findall(r"(\d+) ms (?:增|降)至 (\d+) ms", prompt)
        total, waiting, remaining = [(int(a), int(b)) for a, b in changes]
        self.assertEqual(total, tuple(a + b for a, b in zip(waiting, remaining)))
        self.assertGreater(total[1], total[0])
        self.assertLess(remaining[1], remaining[0])
        self.assertIn("配对差", rubric)
