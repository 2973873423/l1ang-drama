# l1ang-drama

**An AI agent skill for Chinese vertical short-drama production.**

From story concept to independently renderable video generation units — with commercial craft, continuity engineering, and machine-verifiable quality gates built in.

---

## What Is This?

`l1ang-drama` is a structured skill that teaches AI coding assistants (QoderWork, Cursor, Claude Code, etc.) to produce Chinese short dramas like a professional production team. It is not a SaaS platform or a standalone app — it is a methodology and decision framework packaged as a loadable skill, with deterministic validators that catch the mistakes AI models silently make.

Short drama is not just plot compression. It is a fast emotional contract with the viewer: a pressure, a desire, a reversal, and a hook — delivered in 45–120 seconds per episode. This skill encodes that contract as executable rules.

## Who Is This For?

- Short-drama creators who want AI to think like a showrunner, not a text generator
- AI video producers working with Seedance, Kling, Sora, or similar models
- Teams building serialized content pipelines and needing consistent quality at scale
- Anyone tired of AI outputs that look like outlines instead of shootable scripts

## Core Capabilities

### Story & Script

- **Commercial drama craft**: hook design, character pressure modeling, system-pressure storytelling (KPI, debt, contracts, family hierarchy), dialogue that shifts power/information/relationships
- **Platform-formatted scripts**: proper Chinese script structure — `《剧名》`, `剧情简介`, `人物小传`, scene headings, `△` action lines, `OS/VO`, paired `【闪回】/【闪出】`
- **Episode architecture**: each episode guarantees a decision, reveal, reversal, or consequence — no background-only episodes
- **Serial control**: long outlines track core dramatic action, dual rhythm, arc budget, seeds/callbacks, public information, and memory snapshots
- **Rough visual triage**: key-frame still prompts let creators image-test opening pressure, middle progression, density, reveals, and hooks before full storyboard work

### Script-to-Video Conversion

- **Generation units**: scripts are broken into independently renderable AI video clips with strict atomicity — one continuous camera, one dramatic event, one main speaker per unit
- **Duration arithmetic**: ~4 spoken characters/second + 0.5s listener reaction — every unit passes a machine-checkable timing formula
- **Continuity engineering**: verbatim state inheritance between units (`结束状态：` is copy-pasted into the next unit's `继承：`), prop ledgers, reveal-order control
- **Seedance-compatible prompts**: copy-ready execution prompts with character reference IDs, costume versions, first/last-frame handoffs, and unit-specific negative constraints
- **Markdown document delivery**: every response is packaged as a complete `.md` deliverable with a checklist, copy-ready blocks, and QA status
- **Seedance 2.0 copy blocks**: prompts include assets, aspect ratio, first frame, subject action, camera movement, audio/dialogue, last frame, and unit-specific constraints

### Quality Assurance

- **`validate_storyboard.py`** — lints storyboard outputs for 17+ violation types: hidden edits, vague dialogue summaries, duration overflow, declaration inconsistency, state inheritance drift
- **`repair_storyboard_declarations.py`** — mechanically fixes character counts, timing arithmetic, and verbatim state inheritance without touching dialogue, camera, or story choices

### Repair Mode

Diagnose and fix existing storyboards: premature reveals, spatial discontinuity, hidden multi-shot edits disguised as single units, dialogue-to-runtime conflicts.

## Production Pipeline

```
观看承诺 → 人物压力 → 对白与行动 → 权力/信息变化 → 视频单元 → 连续性验收
```

| Stage | Deliverable | Reference |
|---|---|---|
| Concept | Setting card, story proposal | `references/story-workflow.md` |
| Characters | Character bibles with pressure sources | `references/commercial-drama-polish.md` |
| Episodes | Episode outline with hooks | `references/story-workflow.md` |
| Serial | Multi-episode control board, rhythm, memory snapshots | `references/serial-workflow.md` |
| Script | Platform-formatted shootable script | `references/templates.md` |
| Storyboard | Compact generation units with timing | `references/visual-workflow.md` |
| Video Prompts | Seedance-ready execution prompts | `references/seedance-2.md` |
| QA | Validator pass + checklist | `references/checklist.md` |

The skill routes to only the references needed for the current task — it does not dump the entire knowledge base on every request.

## Quick Start

### Install

Load the skill into any AI coding assistant that supports SKILL.md-based skills:

```
# Copy the l1ang-drama/ directory into your skill path, or
# install the packaged .skill archive if your platform supports it
```

### Use

Ask your AI assistant in Chinese or English:

```
写一集90秒职场短剧。项目专员发现主管冒领方案署名，
她不能当场翻脸，但结尾要让主管知道她留了证据。
只要平台格式剧本。
```

Or for video conversion:

```
把这个片段改成4条可独立生成的视频单元，每条5秒，
要有人物交流，并且能接起来。
```

Or for repair:

```
旧分镜在搜查时已经拍清巡检牌背面的"K17"，
但这个编号应该到本集最后才揭示。请修复。
```

### Validate

```bash
# Lint a storyboard
python scripts/validate_storyboard.py path/to/storyboard.md

# Auto-fix mechanical declaration errors
python scripts/repair_storyboard_declarations.py path/to/storyboard.md --in-place

# Run unit tests
python -m unittest discover -s tests -v
```

## What the Validator Catches

| Code | Severity | Description |
|---|---|---|
| `hidden_edit` | high | A single generation unit contains implicit cuts (e.g., `全景→特写`, `切反打`) |
| `vague_dialogue` | high | Key lines replaced by summaries like "她说出台词" or "两人交谈" |
| `duration_overflow` | high | Dialogue cannot physically fit the stated unit duration |
| `duration_declaration_mismatch` | high | Header, budget table, and timing formula disagree on duration |
| `duration_formula_mismatch` | high | Timing arithmetic is internally inconsistent, such as `N字/4` or speech + action totals being wrong |
| `dialogue_count_mismatch` | high | Character count in formula doesn't match actual spoken text |
| `state_not_verbatim` | high | Inherited state is paraphrased, not copied verbatim from the previous unit |
| `missing_section` | high | Required structural section is absent |
| `multiple_unit_types` | high | Unit declares more than one primary type |
| `unstable_reference` | high | Prompt relies on "同上" / "same as before" |
| `too_many_beats` | medium | More than 4 timed action beats in one unit |

Plus 7 additional structural checks: `budget_dialogue_count_mismatch`, `duration_formula_failure`, `missing_budget_row`, `missing_dialogue_count`, `missing_duration_limit`, `missing_state_label`, and `no_generation_units`.

## Design Principles

**Methodology over generation.** This skill teaches the AI *how to judge*, not just *what to output*. When a conflict is too weak, the AI diagnoses it with labels like `opening_force`, `system_pressure`, or `line_edge` — and proposes a fix grounded in drama craft.

**Verbatim over paraphrase.** State inheritance between video units is treated as a copy-paste contract, not a rewriting exercise. Even harmless-looking edits like adding "仍" or removing a hand detail fail the inheritance check.

**One camera, one event, one speaker.** Each generation unit is independently renderable. Multi-shot sequences are explicitly split into `镜7A / 7B / 7C` sub-units with their own state chains.

**Motivated camera, not default camera.** Each unit chooses a camera intention such as pressure, reveal, concealment, pursuit, isolation, power shift, or intimacy. Adjacent units vary one visual axis at a time while preserving continuity.

**Silence is earned.** Silence only counts as a dramatic event when it constitutes refusal, concealment, intimidation, rupture, or a delayed answer. Atmosphere is not a substitute for character exchange.

**Zero external dependencies.** All scripts use only the Python standard library. No `pip install`, no supply chain risk.

## Directory Structure

```
l1ang-drama/
├── SKILL.md                              # Skill manifest and routing rules
├── README.md                             # This file
├── evals/
│   ├── evals.json                        # 5 evaluation scenarios
│   ├── trigger-evals.json                # 20 trigger boundary tests
│   └── files/
│       ├── synthetic_case_script.md      # Synthetic test fixture
│       ├── synthetic_legacy_storyboard.md
│       └── synthetic_validator_edge_storyboard.md
├── references/
│   ├── checklist.md                      # Final QA checklist
│   ├── commercial-drama-polish.md        # Hook design, pressure, dialogue craft
│   ├── examples.md                       # Synthetic worked examples
│   ├── seedance-2.md                     # Seedance model execution guide
│   ├── serial-workflow.md                # Multi-episode control and memory snapshots
│   ├── story-workflow.md                 # Story/character/episode workflow
│   ├── storyboard-shot-template.md       # Generation unit templates
│   ├── style-profiles.md                 # 6 visual style presets
│   ├── templates.md                      # Reusable deliverable templates
│   └── visual-workflow.md               # Script-to-video conversion rules
├── scripts/
│   ├── validate_storyboard.py            # Storyboard linter (~460 lines)
│   └── repair_storyboard_declarations.py # Mechanical fix script (~180 lines)
└── tests/
    ├── test_validate_storyboard.py
    └── test_repair_storyboard_declarations.py
```

## Visual Style Presets

Six built-in profiles, each specifying camera, lighting, color, performance scale, and drift prohibitions:

| Profile | Genre Fit |
|---|---|
| 都市现实压迫 | Workplace, marriage, family debt, social identity |
| 都市悬疑冷感 | Disappearance, surveillance, chat records, identity puzzles |
| 古装权谋写实 | Palace intrigue, investigation, court politics |
| 家庭伦理高压 | Favoritism, eldercare, bride price, inheritance |
| 甜宠轻喜反差 | Contract relationships, misunderstandings, romantic tension |
| 漫剧强化写实 | Realistic characters with enhanced spatial/prop rendering |

## Evaluation

- **6 broad eval scenarios** covering independent clip continuity, dialogue runtime conflict, reveal-order repair, dialogue-first production, platform script regression, and validator edge regressions
- **20 trigger boundary tests** (10 should-trigger, 10 should-not-trigger) to prevent scope creep into fiction, translation, or non-narrative tasks
- All evals use synthetic fixtures — no real client, project, or personal data

## Contributing

This skill follows a structured iteration process. Changes should be validated against the eval suite and the storyboard validator before submission.

## License

Source-available for noncommercial use under the PolyForm Noncommercial License 1.0.0.

Commercial use requires prior written permission from the copyright holder. See `LICENSE`.
