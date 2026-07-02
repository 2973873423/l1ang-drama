from __future__ import annotations

import sys
import unittest
from pathlib import Path


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

from validate_storyboard import audit, count_dialogue_characters  # noqa: E402


def compact_document(
    *,
    duration: int = 5,
    budget_duration: int | None = None,
    budget_chars: int = 0,
    formula_chars: int = 0,
    formula_limit: int | None = None,
    formula_speech: float = 0,
    formula_total: float = 4,
    unit_type: str = "REACTION",
    dialogue: str = "无。",
    camera: str = "固定中景，缓慢向前推进。",
    inherited: str = "开场，无上镜",
    end_state: str = "人物仍站在桌边。",
    include_budget: bool = True,
) -> str:
    budget_duration = duration if budget_duration is None else budget_duration
    formula_limit = duration if formula_limit is None else formula_limit
    budget = ""
    if include_budget:
        budget = f"""## 单元预算

| 镜号 | 准确台词 | 字数 | 语音 | 反应/动作 | 最低所需 | 单元时长 | 结果 |
|---|---|---:|---:|---:|---:|---:|---|
| 镜1 | 测试 | {budget_chars} | 0s | 4s | 4s | {budget_duration}s | PASS |

"""
    return f"""{budget}### 镜1 | {duration}秒 | 测试单元 | {unit_type}

**【对应剧本/权力变化】**
测试。

**【继承起始状态】**
继承：{inherited}
开场动作：无。

**【准确对白与听者反应】**
{dialogue}

**【时长校验】**
{formula_chars}字/4={formula_speech:g}s + {formula_total - formula_speech:g}s动作 = {formula_total:g}s <= {formula_limit}s PASS

**【连续机位动作】**
{camera}

**【结束状态/交接】**
结束状态：{end_state}
交接锚点：下一镜从人物抬手接入。

**【首帧/尾帧参考】**
首尾状态一致。

**【Seedance执行提示词】**
{camera}

**【负面约束】**
不要字幕水印。
"""


class ValidateStoryboardTests(unittest.TestCase):
    def test_compact_chinese_storyboard_smoke_passes(self) -> None:
        result = audit(
            compact_document(
                duration=5,
                budget_chars=7,
                formula_chars=7,
                formula_speech=1.75,
                formula_total=2.75,
                unit_type="DIALOGUE",
                dialogue="主管：“你别动那份文件。”",
            )
        )
        self.assertTrue(result["summary"]["passed"], result["issues"])
        self.assertEqual(result["summary"]["generation_units"], 1)
        self.assertEqual(result["units"][0]["dialogue_chars"], 7)

    def test_reaction_does_not_also_match_action(self) -> None:
        result = audit(compact_document(unit_type="REACTION"))
        self.assertNotIn("multiple_unit_types", {issue["code"] for issue in result["issues"]})

    def test_listener_reaction_is_not_counted_as_dialogue(self) -> None:
        dialogue = (
            '部门主管（平静）：“这个方案我带团队打磨了两周，今天主要汇报一下核心思路。”\n'
            "项目专员：无台词。低头看文件，手指按住署名栏。"
        )
        result = audit(
            compact_document(
                duration=7,
                budget_chars=25,
                formula_chars=25,
                formula_total=7,
                unit_type="DIALOGUE",
                dialogue=dialogue,
            )
        )
        self.assertEqual(result["units"][0]["dialogue_chars"], 25)
        self.assertNotIn("duration_overflow", {issue["code"] for issue in result["issues"]})

    def test_unquoted_os_still_gets_duration_checked(self) -> None:
        dialogue = (
            "调查员 OS：有人来销毁档案，说明这不是普通疏漏——是封口。"
            "但封口的对象不是一只档案箱，是一个——知情者。"
        )
        result = audit(
            compact_document(
                duration=6,
                budget_chars=38,
                formula_chars=38,
                formula_total=10,
                dialogue=dialogue,
            )
        )
        self.assertEqual(result["units"][0]["dialogue_chars"], 38)
        self.assertIn("duration_overflow", {issue["code"] for issue in result["issues"]})

    def test_dialogue_with_action_tail_counts_only_spoken_text(self) -> None:
        dialogue = '主管：“新人多学点，别太计较署名。”△文件封面写着“署名：主管”。'
        self.assertEqual(count_dialogue_characters(dialogue), 11)

        result = audit(
            compact_document(
                duration=2,
                budget_chars=11,
                formula_chars=11,
                formula_total=3.25,
                unit_type="DIALOGUE",
                dialogue=dialogue,
            )
        )
        self.assertIn("duration_overflow", {issue["code"] for issue in result["issues"]})

    def test_platform_dialogue_format_counts_without_quotes(self) -> None:
        self.assertEqual(count_dialogue_characters("主管（平静）：新人多学点，别太计较署名。"), 11)
        self.assertEqual(count_dialogue_characters("项目专员：无台词；她抬眼看向主管。"), 0)

    def test_hidden_shot_size_chain_is_rejected(self) -> None:
        result = audit(compact_document(camera="中景→特写，人物翻转巡检牌。"))
        self.assertIn("hidden_edit", {issue["code"] for issue in result["issues"]})

    def test_hidden_edit_synonyms_are_rejected_without_negated_constraints(self) -> None:
        for camera in ["切换到特写", "剪到特写", "反拍主管"]:
            with self.subTest(camera=camera):
                result = audit(compact_document(camera=camera))
                self.assertIn("hidden_edit", {issue["code"] for issue in result["issues"]})

        for camera in ["不要切换到特写", "不反打", "禁止快剪", "避免切到主管特写"]:
            with self.subTest(camera=camera):
                result = audit(compact_document(camera=camera))
                self.assertNotIn("hidden_edit", {issue["code"] for issue in result["issues"]})

        for camera in ["不要使用反打", "避免出现快剪", "禁止采用对切"]:
            with self.subTest(camera=camera):
                result = audit(compact_document(camera=camera))
                self.assertNotIn("hidden_edit", {issue["code"] for issue in result["issues"]})

    def test_missing_budget_row_is_rejected(self) -> None:
        result = audit(compact_document(include_budget=False))
        self.assertIn("missing_budget_row", {issue["code"] for issue in result["issues"]})

    def test_header_budget_formula_duration_must_match(self) -> None:
        result = audit(
            compact_document(
                duration=6,
                budget_duration=7,
                formula_limit=8,
            )
        )
        codes = [issue["code"] for issue in result["issues"]]
        self.assertGreaterEqual(codes.count("duration_declaration_mismatch"), 2)

    def test_dialogue_count_must_match_budget_and_formula(self) -> None:
        dialogue = '项目专员：“版本记录我都留着。”'
        result = audit(
            compact_document(
                budget_chars=99,
                formula_chars=98,
                formula_total=4,
                unit_type="DIALOGUE",
                dialogue=dialogue,
            )
        )
        codes = {issue["code"] for issue in result["issues"]}
        self.assertIn("budget_dialogue_count_mismatch", codes)
        self.assertIn("dialogue_count_mismatch", codes)

    def test_false_pass_formula_is_rejected(self) -> None:
        result = audit(compact_document(duration=5, formula_total=6))
        self.assertIn("duration_formula_failure", {issue["code"] for issue in result["issues"]})

    def test_formula_arithmetic_must_be_recomputed(self) -> None:
        result = audit(
            compact_document(
                duration=5,
                budget_chars=11,
                formula_chars=11,
                unit_type="DIALOGUE",
                dialogue='A:"abcdefghijk"',
            ).replace(
                "11字/4=0s + 4s动作 = 4s <= 5s PASS",
                "11字/4=2s + 0.5s反应 = 2.5s <= 5s PASS",
            )
        )
        self.assertIn("duration_formula_mismatch", {issue["code"] for issue in result["issues"]})

    def test_compact_state_inheritance_must_be_verbatim(self) -> None:
        first = compact_document(end_state="人物站在桌边，右手握着文件。")
        second = compact_document(inherited="人物站在桌边，右手空着。").replace(
            "| 镜1 |", "| 镜2 |"
        ).replace("### 镜1 |", "### 镜2 |")
        result = audit(first + "\n" + second)
        self.assertIn("state_not_verbatim", {issue["code"] for issue in result["issues"]})

    def test_compact_state_inheritance_passes_when_exact(self) -> None:
        state = "人物站在桌边，右手握着文件。"
        first = compact_document(end_state=state)
        second = compact_document(inherited=state).replace(
            "| 镜1 |", "| 镜2 |"
        ).replace("### 镜1 |", "### 镜2 |")
        result = audit(first + "\n" + second)
        self.assertNotIn("state_not_verbatim", {issue["code"] for issue in result["issues"]})

    def test_current_workplace_example_passes(self) -> None:
        examples = (
            Path(__file__).resolve().parents[1] / "references" / "examples.md"
        ).read_text(encoding="utf-8")
        section = examples.split("## Example 2:", 1)[1].split("\n---\n", 1)[0]
        result = audit(section)
        self.assertTrue(result["summary"]["passed"], result["issues"])

    def test_current_repair_example_passes(self) -> None:
        examples = (
            Path(__file__).resolve().parents[1] / "references" / "examples.md"
        ).read_text(encoding="utf-8")
        section = examples.split("## Example 3:", 1)[1]
        result = audit(section)
        self.assertTrue(result["summary"]["passed"], result["issues"])

    def test_validator_edge_fixture_catches_only_hidden_edit_synonym(self) -> None:
        fixture = (
            Path(__file__).resolve().parents[1]
            / "evals"
            / "files"
            / "synthetic_validator_edge_storyboard.md"
        ).read_text(encoding="utf-8")
        result = audit(fixture)
        self.assertEqual([unit["dialogue_chars"] for unit in result["units"]], [11, 10, 0])
        self.assertEqual(result["summary"]["high_severity"], 1)
        self.assertEqual(result["issues"][0]["shot"], "镜3")
        self.assertEqual(result["issues"][0]["code"], "hidden_edit")

    def test_camera_guidance_keeps_movement_motivated(self) -> None:
        root = Path(__file__).resolve().parents[1]
        template = (root / "references" / "storyboard-shot-template.md").read_text(encoding="utf-8")
        workflow = (root / "references" / "visual-workflow.md").read_text(encoding="utf-8")
        self.assertIn("机位动机", template)
        self.assertIn("镜间变化策略", workflow)

    def test_skill_requires_complete_markdown_document_delivery(self) -> None:
        root = Path(__file__).resolve().parents[1]
        skill = (root / "SKILL.md").read_text(encoding="utf-8")
        templates = (root / "references" / "templates.md").read_text(encoding="utf-8")
        self.assertIn("Markdown Document Delivery", skill)
        self.assertIn("完整 `.md` 文档", skill)
        self.assertIn("交付清单", templates)

    def test_seedance_prompt_template_is_copy_ready(self) -> None:
        root = Path(__file__).resolve().parents[1]
        seedance = (root / "references" / "seedance-2.md").read_text(encoding="utf-8")
        template = (root / "references" / "storyboard-shot-template.md").read_text(encoding="utf-8")
        for phrase in ["客户可直接复制", "主体动作", "镜头运动", "音频与对白", "首尾帧"]:
            self.assertIn(phrase, seedance)
        self.assertIn("Seedance 2.0 可复制提示词", template)

    def test_rough_visual_triage_has_image_validation_prompts(self) -> None:
        root = Path(__file__).resolve().parents[1]
        skill = (root / "SKILL.md").read_text(encoding="utf-8")
        workflow = (root / "references" / "story-workflow.md").read_text(encoding="utf-8")
        checklist = (root / "references" / "checklist.md").read_text(encoding="utf-8")
        readme = (root / "README.md").read_text(encoding="utf-8")

        for text in [skill, workflow, checklist]:
            self.assertIn("关键帧验证提示词", text)
        self.assertIn("3-5", workflow)
        self.assertIn("still-image prompts", workflow)
        self.assertIn("Use still frames only", workflow)
        self.assertIn("Rough visual triage", readme)
        self.assertIn("synthetic_validator_edge_storyboard.md", readme)

    def test_series_story_controls_are_documented(self) -> None:
        root = Path(__file__).resolve().parents[1]
        skill = (root / "SKILL.md").read_text(encoding="utf-8")
        workflow = (root / "references" / "story-workflow.md").read_text(encoding="utf-8")
        serial = (root / "references" / "serial-workflow.md").read_text(encoding="utf-8")
        templates = (root / "references" / "templates.md").read_text(encoding="utf-8")
        checklist = (root / "references" / "checklist.md").read_text(encoding="utf-8")
        readme = (root / "README.md").read_text(encoding="utf-8")

        self.assertIn("references/serial-workflow.md", skill)
        self.assertIn("references/serial-workflow.md", workflow)
        self.assertNotIn("### 4A. 长线短剧控制板", workflow)
        self.assertNotIn("记忆快照", workflow)
        for text in [skill, serial, templates, checklist]:
            self.assertIn("核心戏剧动作", text)
        for text in [serial, templates, checklist]:
            self.assertIn("情节节奏", text)
            self.assertIn("情感节奏", text)
        self.assertIn("记忆快照", serial)
        self.assertIn("记忆快照", templates)
        self.assertIn("serial-workflow.md", readme)
        self.assertIn("arc budget", readme)

    def test_skill_has_concise_capability_guide(self) -> None:
        root = Path(__file__).resolve().parents[1]
        skill = (root / "SKILL.md").read_text(encoding="utf-8")

        self.assertIn("## Capability Guide", skill)
        for phrase in ["故事方案", "平台剧本", "关键帧验证提示词", "Seedance 视频提示词", "如果用户已经给出明确交付物"]:
            self.assertIn(phrase, skill)


if __name__ == "__main__":
    unittest.main()
