#!/usr/bin/env python3
"""Lint short-drama storyboard outputs for generation readiness.

The validator checks machine-verifiable production contracts rather than
creative taste: required fields, hidden edits, dialogue timing, declaration
consistency, and exact cross-unit state inheritance.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


DETAILED_REQUIRED_SECTIONS = [
    "单元类型",
    "对应剧本",
    "剧情功能/权力变化",
    "全局资产引用",
    "上一镜末帧状态",
    "本镜起始状态",
    "准确对白/OS/VO",
    "说话与听者反应",
    "单元时长校验",
    "连续动作与表演",
    "单一机位与运镜",
    "空间与构图",
    "本镜结束状态",
    "下一镜交接锚点",
    "同期声与音乐",
    "Seedance执行提示词",
    "本镜负面约束",
]

COMPACT_REQUIRED_SECTIONS = [
    "对应剧本/权力变化",
    "继承起始状态",
    "准确对白与听者反应",
    "时长校验",
    "连续机位动作",
    "结束状态/交接",
    "首帧/尾帧参考",
    "Seedance执行提示词",
    "负面约束",
]

VAGUE_DIALOGUE = [
    "说出台词",
    "问出关键问题",
    "两人简短交谈",
    "两人交谈",
    "进行交谈",
    "拆解证据链",
    "用逻辑分析",
]

HIDDEN_EDIT_PATTERNS = [
    r"(?:远景|全景|中景|近景|特写)\s*(?:→|->|转|切|/|／)\s*(?:远景|全景|中景|近景|特写)",
    r"反打",
    r"反拍",
    r"对切",
    r"切到",
    r"切换到",
    r"剪到",
    r"转到",
    r"切[成为]",
    r"镜头切",
    r"再切",
    r"快剪",
    r"伪一镜",
    r"实际拼接",
]

SECTION_RE = re.compile(r"\*\*【([^】]+)】\*\*\s*(.*?)(?=\n\*\*【|\Z)", re.S)
SHOT_RE = re.compile(r"(?m)^#{2,3}\s+(镜[^\n|]+)\s*\|\s*([^|\n]+)\|\s*([^\n]+)\n")
SPOKEN_QUOTED_LINE_RE = re.compile(
    r"^\s*[-*]?\s*(?!△)([^：:\n]{1,50})[：:]\s*[“\"「]([^”\"」\n]+)[”\"」]"
)
UNQUOTED_VOICE_LINE_RE = re.compile(
    r"^\s*[-*]?\s*([^：:\n]*(?:OS|VO|O\.S\.|V\.O\.)[^：:\n]*)[：:]\s*(.+)$",
    re.I,
)
PLATFORM_DIALOGUE_LINE_RE = re.compile(r"^\s*[-*]?\s*(?!△)([^：:\n]{1,50})[：:]\s*(.+)$")
NO_DIALOGUE_RE = re.compile(r"^(?:无|无台词|沉默|不说话)(?:[。；;，,、\s]|$)")
NEGATED_HIDDEN_EDIT_RE = re.compile(
    r"(?:不|勿|无|别|非|未|不要|不能|禁止|避免|拒绝|严禁|不得|不可|没有|杜绝)\s*"
    r"(?:使用|出现|采用|进行|发生|包含|加入|做|有)?\s*"
    r"(?:切换到|切到|剪到|转到|切[成为]|镜头切|再切|快剪|反打|反拍|对切)"
)
TABLE_RE = re.compile(
    r"(?m)(^\|[^\n]+\|\s*\n^\|[^\n]+\|\s*\n(?:^\|[^\n]+\|\s*(?:\n|$))+)"
)
FORMULA_RE = re.compile(
    r"(?P<chars>\d+)\s*字\s*/\s*4\s*=\s*"
    r"(?P<speech>\d+(?:\.\d+)?)\s*(?:秒|s)\s*\+\s*"
    r"(?P<action>\d+(?:\.\d+)?)\s*(?:秒|s)(?P<label>[^=]*)=\s*"
    r"(?P<total>\d+(?:\.\d+)?)\s*(?:秒|s)?\s*"
    r"(?P<op><=|≤)\s*(?P<limit>\d+(?:\.\d+)?)\s*(?:秒|s)",
    re.I,
)


def parse_duration_seconds(raw: str) -> float | None:
    raw = raw.strip()
    match = re.search(r"(\d+(?:\.\d+)?)\s*(?:秒|s)", raw, re.I)
    if match:
        return float(match.group(1))
    span = re.search(r"(\d+):(\d+)\s*-\s*(\d+):(\d+)", raw)
    if span:
        start = int(span.group(1)) * 60 + int(span.group(2))
        end = int(span.group(3)) * 60 + int(span.group(4))
        return float(max(0, end - start))
    return None


def count_spoken_characters(text: str) -> int:
    """Count Chinese characters, letters, and numbers; ignore punctuation/spaces."""
    return len(re.findall(r"[\u3400-\u9fffA-Za-z0-9]", text))


def count_dialogue_characters(section: str) -> int:
    total = 0
    for line in section.splitlines():
        if line.lstrip().startswith("△"):
            continue
        line = line.strip()
        quoted = SPOKEN_QUOTED_LINE_RE.match(line)
        if quoted:
            total += count_spoken_characters(quoted.group(2))
            continue
        voice = UNQUOTED_VOICE_LINE_RE.match(line)
        if voice:
            total += count_spoken_characters(voice.group(2))
            continue
        platform = PLATFORM_DIALOGUE_LINE_RE.match(line)
        if platform:
            spoken = platform.group(2).split("△", 1)[0].strip()
            if NO_DIALOGUE_RE.match(spoken):
                continue
            total += count_spoken_characters(spoken)
    return total


def has_hidden_edit(text: str) -> str | None:
    for pattern in HIDDEN_EDIT_PATTERNS:
        for match in re.finditer(pattern, text):
            prefix = text[max(0, match.start() - 8) : match.end()]
            if NEGATED_HIDDEN_EDIT_RE.search(prefix):
                continue
            return pattern
    return None


def normalize_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip())


def split_markdown_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def is_separator_row(cells: list[str]) -> bool:
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells)


def parse_budget_tables(text: str) -> list[dict]:
    tables: list[dict] = []
    for match in TABLE_RE.finditer(text):
        lines = [line for line in match.group(1).splitlines() if line.strip()]
        if len(lines) < 3:
            continue
        headers = split_markdown_row(lines[0])
        separator = split_markdown_row(lines[1])
        if not is_separator_row(separator):
            continue

        unit_index = next(
            (i for i, header in enumerate(headers) if header in {"镜号", "镜头", "单元", "Unit"}),
            None,
        )
        duration_index = next(
            (
                i
                for i, header in enumerate(headers)
                if header in {"单元时长", "计划时长", "计划", "Planned", "时长"}
            ),
            None,
        )
        chars_index = next(
            (i for i, header in enumerate(headers) if header in {"字数", "字符数", "Characters"}),
            None,
        )
        if unit_index is None or duration_index is None:
            continue

        rows: dict[str, dict] = {}
        for line in lines[2:]:
            cells = split_markdown_row(line)
            if len(cells) <= max(unit_index, duration_index):
                continue
            unit_id = cells[unit_index].strip()
            if not unit_id.startswith("镜"):
                continue
            chars: int | None = None
            if chars_index is not None and chars_index < len(cells):
                chars_match = re.search(r"\d+", cells[chars_index])
                if chars_match:
                    chars = int(chars_match.group())
            rows[unit_id] = {
                "duration_seconds": parse_duration_seconds(cells[duration_index]),
                "dialogue_chars": chars,
            }
        if rows:
            tables.append({"start": match.start(), "end": match.end(), "rows": rows})
    return tables


def nearest_budget_row(tables: list[dict], shot_start: int, shot_id: str) -> dict | None:
    candidates = [table for table in tables if table["start"] < shot_start and shot_id in table["rows"]]
    if not candidates:
        return None
    return max(candidates, key=lambda table: table["start"])["rows"][shot_id]


def extract_labeled_line(section: str, label: str) -> str | None:
    match = re.search(rf"(?m)^\s*{re.escape(label)}\s*[：:]\s*(.+?)\s*$", section)
    return normalize_whitespace(match.group(1)) if match else None


def parse_formula(section: str) -> dict:
    formula = FORMULA_RE.search(section)
    if formula:
        return {
            "limit_seconds": float(formula.group("limit")),
            "total_seconds": float(formula.group("total")),
            "dialogue_chars": int(formula.group("chars")),
            "speech_seconds": float(formula.group("speech")),
            "action_seconds": float(formula.group("action")),
            "claims_pass": "PASS" in section.upper(),
        }

    limit_match = re.search(r"(?:<=|≤)\s*(\d+(?:\.\d+)?)\s*(?:秒|s)", section, re.I)
    total_match = re.search(
        r"=\s*(\d+(?:\.\d+)?)\s*(?:秒|s)?\s*(?:<=|≤)",
        section,
        re.I,
    )
    chars_match = re.search(r"(\d+)\s*字\s*/\s*4", section)
    return {
        "limit_seconds": float(limit_match.group(1)) if limit_match else None,
        "total_seconds": float(total_match.group(1)) if total_match else None,
        "dialogue_chars": int(chars_match.group(1)) if chars_match else None,
        "speech_seconds": None,
        "action_seconds": None,
        "claims_pass": "PASS" in section.upper(),
    }


def add_issue(issues: list[dict], severity: str, shot: str, code: str, message: str) -> None:
    issues.append(
        {
            "severity": severity,
            "shot": shot,
            "code": code,
            "message": message,
        }
    )


def audit(text: str) -> dict:
    matches = list(SHOT_RE.finditer(text))
    budget_tables = parse_budget_tables(text)
    issues: list[dict] = []
    shots: list[dict] = []

    if not matches:
        add_issue(issues, "high", "document", "no_generation_units", "未找到 `### 镜N | 时长 | 标题` 生成单元。")

    for index, match in enumerate(matches):
        start = match.start()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        block = text[start:end]
        shot_id = match.group(1).strip()
        duration_raw = match.group(2).strip()
        header_tail = match.group(3).strip()
        duration = parse_duration_seconds(duration_raw)
        sections = {name.strip(): body.strip() for name, body in SECTION_RE.findall(block)}

        compact = "继承起始状态" in sections or "对应剧本/权力变化" in sections
        required_sections = COMPACT_REQUIRED_SECTIONS if compact else DETAILED_REQUIRED_SECTIONS
        for name in [name for name in required_sections if name not in sections]:
            add_issue(issues, "high", shot_id, "missing_section", f"缺少【{name}】。")

        if "同上" in block or "same as before" in block.lower():
            add_issue(issues, "high", shot_id, "unstable_reference", "最终模型提示词不能依赖“同上/same as before”。")

        combined_camera = " ".join(
            [
                sections.get("连续机位动作", ""),
                sections.get("单一机位与运镜", ""),
                sections.get("Seedance执行提示词", ""),
            ]
        )
        hidden_edit_pattern = has_hidden_edit(combined_camera)
        if hidden_edit_pattern:
            add_issue(issues, "high", shot_id, "hidden_edit", f"单一生成单元疑似包含剪辑：`{hidden_edit_pattern}`。")

        if compact:
            unit_type = header_tail.rsplit("|", 1)[-1].strip()
        else:
            unit_type = sections.get("单元类型", "").strip()
        selected_types = re.findall(
            r"\b(?:DIALOGUE|ACTION|INSERT|TRANSITION|REACTION)\b",
            unit_type,
        )
        if len(selected_types) != 1:
            add_issue(
                issues,
                "high",
                shot_id,
                "multiple_unit_types",
                f"应只选择一个单元类型，当前识别到：{selected_types or '无'}。",
            )

        dialogue_section = sections.get("准确对白与听者反应", sections.get("准确对白/OS/VO", ""))
        execution_prompt = sections.get("Seedance执行提示词", "")
        for phrase in VAGUE_DIALOGUE:
            if phrase in dialogue_section or phrase in execution_prompt:
                add_issue(issues, "high", shot_id, "vague_dialogue", f"使用了模糊对白摘要“{phrase}”。")

        dialogue_chars = count_dialogue_characters(dialogue_section)

        timing_section = sections.get("时长校验", sections.get("单元时长校验", ""))
        formula = parse_formula(timing_section)
        budget_row = nearest_budget_row(budget_tables, start, shot_id)

        if compact and budget_row is None:
            add_issue(issues, "high", shot_id, "missing_budget_row", "单元预算表中缺少本镜，或本镜之前没有可用预算表。")
        if budget_row and duration is not None:
            budget_duration = budget_row["duration_seconds"]
            if budget_duration is None or abs(budget_duration - duration) > 0.01:
                add_issue(
                    issues,
                    "high",
                    shot_id,
                    "duration_declaration_mismatch",
                    f"标题为{duration:g}秒，但预算表单元时长为{budget_duration!r}。",
                )
            budget_chars = budget_row["dialogue_chars"]
            if budget_chars is not None and budget_chars != dialogue_chars:
                add_issue(
                    issues,
                    "high",
                    shot_id,
                    "budget_dialogue_count_mismatch",
                    f"准确对白为{dialogue_chars}个有效字符，但预算表写{budget_chars}。",
                )

        if formula["limit_seconds"] is None:
            add_issue(issues, "high", shot_id, "missing_duration_limit", "【时长校验】缺少 `<= N秒` 的数值上限。")
        elif duration is None or abs(formula["limit_seconds"] - duration) > 0.01:
            add_issue(
                issues,
                "high",
                shot_id,
                "duration_declaration_mismatch",
                f"标题时长为{duration!r}秒，但【时长校验】上限为{formula['limit_seconds']:g}秒。",
            )

        if formula["dialogue_chars"] is None:
            add_issue(issues, "high", shot_id, "missing_dialogue_count", "【时长校验】缺少 `N字/4`。")
        elif formula["dialogue_chars"] != dialogue_chars:
            add_issue(
                issues,
                "high",
                shot_id,
                "dialogue_count_mismatch",
                f"准确对白为{dialogue_chars}个有效字符，但【时长校验】写{formula['dialogue_chars']}字。",
            )

        if (
            formula["total_seconds"] is not None
            and formula["limit_seconds"] is not None
            and formula["total_seconds"] > formula["limit_seconds"] + 0.01
        ):
            add_issue(
                issues,
                "high",
                shot_id,
                "duration_formula_failure",
                f"最低所需{formula['total_seconds']:g}秒，超过声明上限{formula['limit_seconds']:g}秒。",
            )

        if (
            formula["dialogue_chars"] is not None
            and formula["speech_seconds"] is not None
            and abs(formula["speech_seconds"] - formula["dialogue_chars"] / 4.0) > 0.01
        ):
            add_issue(
                issues,
                "high",
                shot_id,
                "duration_formula_mismatch",
                f"{formula['dialogue_chars']}字/4 应为{formula['dialogue_chars'] / 4.0:g}秒，"
                f"但算式写{formula['speech_seconds']:g}秒。",
            )

        if (
            formula["speech_seconds"] is not None
            and formula["action_seconds"] is not None
            and formula["total_seconds"] is not None
            and abs(formula["total_seconds"] - (formula["speech_seconds"] + formula["action_seconds"])) > 0.01
        ):
            add_issue(
                issues,
                "high",
                shot_id,
                "duration_formula_mismatch",
                f"语音{formula['speech_seconds']:g}秒 + 动作/反应{formula['action_seconds']:g}秒 "
                f"应为{formula['speech_seconds'] + formula['action_seconds']:g}秒，"
                f"但算式写{formula['total_seconds']:g}秒。",
            )

        if duration is not None and dialogue_chars:
            speech_seconds = dialogue_chars / 4.0
            minimum_seconds = speech_seconds + 0.5
            if minimum_seconds > duration:
                add_issue(
                    issues,
                    "high",
                    shot_id,
                    "duration_overflow",
                    f"对白约{dialogue_chars}字，语音约{speech_seconds:.2f}秒，加0.5秒反应后超过{duration:g}秒。",
                )

        action_section = sections.get("连续机位动作", sections.get("连续动作与表演", ""))
        timed_beats = len(re.findall(r"(?m)^\s*\d+(?:-\d+)?秒：", action_section))
        if timed_beats > 4:
            add_issue(issues, "medium", shot_id, "too_many_beats", f"包含{timed_beats}个动作节拍，默认上限为4。")

        inherited_state = None
        end_state = None
        if compact:
            inherit_section = sections.get("继承起始状态", "")
            end_section = sections.get("结束状态/交接", "")
            inherited_state = extract_labeled_line(inherit_section, "继承")
            opening_action = extract_labeled_line(inherit_section, "开场动作")
            end_state = extract_labeled_line(end_section, "结束状态")
            handoff = extract_labeled_line(end_section, "交接锚点")
            if inherited_state is None or opening_action is None:
                add_issue(
                    issues,
                    "high",
                    shot_id,
                    "missing_state_label",
                    "【继承起始状态】必须包含 `继承：` 和 `开场动作：`。",
                )
            if end_state is None or handoff is None:
                add_issue(
                    issues,
                    "high",
                    shot_id,
                    "missing_state_label",
                    "【结束状态/交接】必须包含 `结束状态：` 和 `交接锚点：`。",
                )

        shots.append(
            {
                "id": shot_id,
                "compact": compact,
                "duration_seconds": duration,
                "dialogue_chars": dialogue_chars,
                "timed_beats": timed_beats,
                "sections": sections,
                "inherited_state": inherited_state,
                "end_state": end_state,
            }
        )

    for index in range(1, len(shots)):
        previous = shots[index - 1]
        current = shots[index]
        if previous["compact"] and current["compact"]:
            previous_raw = previous["end_state"]
            declared_raw = current["inherited_state"]
        else:
            previous_raw = previous["sections"].get("本镜结束状态", "").strip()
            declared_raw = current["sections"].get("上一镜末帧状态", "").strip()

        if previous_raw and declared_raw and normalize_whitespace(previous_raw) != normalize_whitespace(declared_raw):
            add_issue(
                issues,
                "high",
                current["id"],
                "state_not_verbatim",
                f"继承状态未逐字复制{previous['id']}的结束状态。",
            )

    severity_counts = {
        severity: sum(1 for issue in issues if issue["severity"] == severity)
        for severity in ("high", "medium", "low")
    }

    return {
        "summary": {
            "generation_units": len(shots),
            "high_severity": severity_counts["high"],
            "medium_severity": severity_counts["medium"],
            "passed": severity_counts["high"] == 0,
        },
        "issues": issues,
        "units": [
            {
                "id": shot["id"],
                "duration_seconds": shot["duration_seconds"],
                "dialogue_chars": shot["dialogue_chars"],
                "timed_beats": shot["timed_beats"],
            }
            for shot in shots
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("storyboard", type=Path)
    parser.add_argument("--json-output", type=Path)
    args = parser.parse_args()

    result = audit(args.storyboard.read_text(encoding="utf-8"))
    rendered = json.dumps(result, ensure_ascii=False, indent=2)
    if args.json_output:
        args.json_output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0 if result["summary"]["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
