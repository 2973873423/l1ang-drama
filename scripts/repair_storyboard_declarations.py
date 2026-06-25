#!/usr/bin/env python3
"""Safely repair mechanical declarations in compact storyboard Markdown.

This script changes only:
- `继承：` text, copying the previous `结束状态：` verbatim;
- dialogue character counts and arithmetic in `【时长校验】`;
- matching character/speech/minimum/result cells in the unit-budget table.

It does not rewrite dialogue, camera, action, story, or duration choices.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from validate_storyboard import count_dialogue_characters, parse_duration_seconds


SHOT_LINE_RE = re.compile(r"^#{2,3}\s+(镜[^|\n]+)\s*\|\s*([^|\n]+)\|")
SECTION_LINE_RE = re.compile(r"^\*\*【([^】]+)】\*\*")
FORMULA_RE = re.compile(
    r"(?P<count>\d+)\s*字\s*/\s*4\s*=\s*"
    r"(?P<speech>\d+(?:\.\d+)?)\s*(?:s|秒)\s*\+\s*"
    r"(?P<action>\d+(?:\.\d+)?)\s*(?:s|秒)(?P<label>[^=]*)=\s*"
    r"(?P<total>\d+(?:\.\d+)?)\s*(?:s|秒)\s*"
    r"(?P<op><=|≤)\s*(?P<limit>\d+(?:\.\d+)?)\s*(?:s|秒)"
    r"(?:\s*(?P<status>PASS|SPLIT))?",
    re.I,
)


def format_number(value: float) -> str:
    if abs(value - round(value)) < 1e-9:
        return str(int(round(value)))
    return f"{value:.2f}".rstrip("0").rstrip(".")


def section_bounds(lines: list[str], start: int, end: int) -> dict[str, tuple[int, int]]:
    headers: list[tuple[str, int]] = []
    for index in range(start + 1, end):
        match = SECTION_LINE_RE.match(lines[index])
        if match:
            headers.append((match.group(1), index))
    bounds: dict[str, tuple[int, int]] = {}
    for position, (name, header_index) in enumerate(headers):
        body_end = headers[position + 1][1] if position + 1 < len(headers) else end
        bounds[name] = (header_index + 1, body_end)
    return bounds


def first_labeled_line(
    lines: list[str],
    bounds: tuple[int, int] | None,
    label: str,
) -> tuple[int, str] | None:
    if not bounds:
        return None
    for index in range(*bounds):
        match = re.match(rf"^\s*{re.escape(label)}\s*[：:]\s*(.*?)\s*$", lines[index])
        if match:
            return index, match.group(1)
    return None


def repair_text(text: str) -> str:
    lines = text.splitlines()
    shot_starts = [index for index, line in enumerate(lines) if SHOT_LINE_RE.match(line)]
    shot_data: dict[str, dict] = {}
    previous_end: str | None = None

    for position, start in enumerate(shot_starts):
        end = shot_starts[position + 1] if position + 1 < len(shot_starts) else len(lines)
        header = SHOT_LINE_RE.match(lines[start])
        assert header is not None
        shot_id = header.group(1).strip()
        header_duration = parse_duration_seconds(header.group(2))
        bounds = section_bounds(lines, start, end)

        inherited = first_labeled_line(lines, bounds.get("继承起始状态"), "继承")
        if previous_end is not None and inherited:
            lines[inherited[0]] = f"继承：{previous_end}"

        dialogue_bounds = bounds.get("准确对白与听者反应")
        dialogue_section = (
            "\n".join(lines[dialogue_bounds[0] : dialogue_bounds[1]])
            if dialogue_bounds
            else ""
        )
        dialogue_chars = count_dialogue_characters(dialogue_section)

        action_seconds: float | None = None
        minimum_seconds: float | None = None
        limit_seconds: float | None = None
        timing_bounds = bounds.get("时长校验")
        if timing_bounds:
            for index in range(*timing_bounds):
                formula = FORMULA_RE.search(lines[index])
                if not formula:
                    continue
                action_seconds = float(formula.group("action"))
                speech_seconds = dialogue_chars / 4.0
                minimum_seconds = speech_seconds + action_seconds
                limit_seconds = float(formula.group("limit"))
                status = "PASS" if minimum_seconds <= limit_seconds + 1e-9 else "SPLIT"
                replacement = (
                    f"{dialogue_chars}字/4={format_number(speech_seconds)}s + "
                    f"{format_number(action_seconds)}s{formula.group('label').strip()} = "
                    f"{format_number(minimum_seconds)}s <= "
                    f"{format_number(limit_seconds)}s {status}"
                )
                lines[index] = FORMULA_RE.sub(replacement, lines[index], count=1)
                break

        end_state = first_labeled_line(lines, bounds.get("结束状态/交接"), "结束状态")
        previous_end = end_state[1] if end_state else None
        shot_data[shot_id] = {
            "dialogue_chars": dialogue_chars,
            "speech_seconds": dialogue_chars / 4.0,
            "minimum_seconds": minimum_seconds,
            "duration_seconds": header_duration or limit_seconds,
        }

    for index, line in enumerate(lines):
        if not line.startswith("|") or "镜号" not in line or "字数" not in line:
            continue
        headers = [cell.strip() for cell in line.strip().strip("|").split("|")]
        indexes = {header: position for position, header in enumerate(headers)}
        required = {"镜号", "字数", "语音", "最低所需", "单元时长", "结果"}
        if not required.issubset(indexes):
            continue
        row_index = index + 2
        while row_index < len(lines) and lines[row_index].startswith("|"):
            cells = [cell.strip() for cell in lines[row_index].strip().strip("|").split("|")]
            if len(cells) != len(headers):
                row_index += 1
                continue
            shot_id = cells[indexes["镜号"]]
            data = shot_data.get(shot_id)
            if data:
                cells[indexes["字数"]] = str(data["dialogue_chars"])
                cells[indexes["语音"]] = f"{format_number(data['speech_seconds'])}s"
                if data["minimum_seconds"] is not None:
                    cells[indexes["最低所需"]] = f"{format_number(data['minimum_seconds'])}s"
                    duration = data["duration_seconds"]
                    cells[indexes["结果"]] = (
                        "PASS"
                        if duration is not None and data["minimum_seconds"] <= duration + 1e-9
                        else "SPLIT"
                    )
                lines[row_index] = "| " + " | ".join(cells) + " |"
            row_index += 1
        break

    return "\n".join(lines) + ("\n" if text.endswith("\n") else "")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("storyboard", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--in-place", action="store_true")
    args = parser.parse_args()
    if args.in_place == bool(args.output):
        parser.error("choose exactly one of --in-place or --output")

    original = args.storyboard.read_text(encoding="utf-8")
    repaired = repair_text(original)
    target = args.storyboard if args.in_place else args.output
    assert target is not None
    target.write_text(repaired, encoding="utf-8")
    print(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
