# Seedance 2 Execution

Use this reference when prompts will be generated as separate Seedance-style clips.

## Working Assumption

Each clip is generated independently unless the user provides a previous clip, last frame, character reference, or other multimodal reference. Text alone cannot guarantee identical staging.

## Input Package

Prepare reusable references before shot prompts:

- character reference image and stable ID;
- costume/version reference;
- location establishing image or spatial card;
- important prop reference;
- previous unit's last frame or last-frame description;
- optional voice reference when dialogue/audio generation is expected.

Label references consistently, for example:

```text
@角色-调查员-v1
@服装-调查员-深色外套
@场景-档案院落-夜
@道具-巡检牌-背面未揭示
@上一镜尾帧-镜6
```

## Independent Clip Prompt

Write one continuous clip:

1. Start from an explicit inherited state.
2. Identify the one dramatic event.
3. Give exact dialogue when speech matters.
4. Describe the listener's reaction.
5. Use one continuous camera setup.
6. End on an exact reusable state.

Example:

```text
引用@角色-调查员-v1、@角色-审查官-v1、@场景-档案院落-夜、@上一镜尾帧-镜6。
开场完全继承上一镜：审查官背对调查员站在走廊中央，调查员位于他身后三步，右手藏在外套口袋中。
固定中近景，小幅横移保持两人同框。审查官不回头，低声说：“昨晚，你进过库房吗？”
调查员先停半拍，瞳孔轻微收紧，但身体不后退，平静回答：“我整晚都在档案室。”
审查官在她说完后才转身。结束时两人相距三步正面对视，审查官在画面左侧，调查员在右侧。
```

## Dialogue

- Put the exact line in quotation marks.
- Keep one unit to one short exchange when accurate speech is important.
- Default to one spoken line per independent unit; carry the listener's reply into the next unit.
- State who speaks first and when the listener reacts.
- Do not overlap dialogue unless overlap is dramatically necessary.
- If a long argument is essential, split it into alternating speaker/reaction units.
- Calculate the exact line at four Chinese characters per second and reserve at least 0.5 seconds for the listener reaction. Split whenever it does not fit.
- Do not replace speech with “人物交谈” or thematic summaries.

## Continuity Handoff

For each unit, export or record:

- final character positions;
- facing and gaze;
- hand and prop states;
- clothing/injury/environment states;
- camera side and screen direction;
- last visible action;
- last audible cue.

Use the actual last frame as the next reference when the workflow supports it. If no image/video reference is available, repeat the exact end state as the next prompt's opening state.

## Multi-Shot Use

Model-generated multi-shot sequences are optional, not the default.

Use them only when:

- the user accepts lower control;
- the sequence is short and intentionally edited;
- each segment has a clear cut point;
- identity and state references are supplied;
- no exact dialogue or precision prop reveal depends on the edit.

Avoid multi-shot generation for:

- dialogue ping-pong;
- hand-to-hand action with exact causality;
- precise text/prop reveals;
- continuity-critical entrances and exits.

## Legible Text And Props

For letters, plaques, phone screens, contracts, or tokens with exact text:

- prefer a prepared still/reference image;
- reveal only one face/side at a time;
- keep unreadable sides occluded or out of focus;
- consider post-production text when exact spelling is mandatory.

## Global vs Unit Constraints

Write global constraints once:

- realism/style;
- aspect ratio;
- no watermark/subtitles/title cards;
- character identity baseline.

Each unit should add only its unique risks, usually 3-6 constraints.
