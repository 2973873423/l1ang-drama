# Seedance 2.0 Execution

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
- target specs: aspect ratio, duration, realism/style, language, and whether native audio/dialogue is expected.

Before writing copy-ready prompts, run a quick asset gap check. Missing repeated character, costume, location, prop, exact-text, or previous-last-frame references should be named in a `缺失资产回查` note instead of silently hidden inside text prompts. Continue without extra assets only when the missing reference is local to one simple unit and does not control identity, continuity, exact text, or a planned reveal.

Label references consistently, for example:

```text
@角色-调查员-v1
@服装-调查员-深色外套
@场景-档案院落-夜
@道具-巡检牌-背面未揭示
@上一镜尾帧-镜6
```

## Seedance 2.0 Prompt Contract

Seedance 2.0 style prompts should be written as a finished video instruction, not as a director's note. 客户可直接复制 the final prompt into the video tool without reading the surrounding analysis.

Every copy-ready prompt must include:

1. `参考资产`: character, costume, location, prop, and previous-last-frame IDs.
2. `画幅与时长`: vertical/horizontal, seconds, and realism/style.
3. `首帧`: exact opening composition and inherited physical state.
4. `主体动作`: who acts, in what order, with visible body/prop changes.
5. `镜头运动`: fixed/push/pull/pan/tilt/follow/orbit/rack focus, with speed and target.
6. `音频与对白`: exact dialogue, speaker, delivery, listener reaction, and optional ambient sound.
7. `尾帧`: reusable final physical state, screen direction, hand/prop ownership, and gaze.
8. `负面约束`: only the likely failure modes for this unit.

Keep analysis, budgets, and rationale outside the copy block. The copy block should read like one executable prompt.

## Copy-Ready Prompt Template

```text
【Seedance 2.0 可复制提示词｜镜N｜X秒｜类型】
参考资产：引用@角色-...、@服装-...、@场景-...、@道具-...、@上一镜尾帧-镜N-1。
画幅与时长：竖屏9:16，X秒，写实短剧质感，[风格/光线/色彩]。
首帧：完全继承上一镜尾帧：[人物位置、朝向、手中道具、表情、环境状态]。
主体动作：[按时间顺序写2-4个可见动作；每个动作都能被拍到，不写心理抽象。]
镜头运动：[一个连续机位；写景别、角度/高度、移动方式、速度、跟随对象、焦点变化。]
音频与对白：[环境声/动作声]；[人物（语气/音量）：“准确台词”]；[听者可见反应]。
尾帧：[可被下一镜复制的结束状态，包括位置、朝向、视线、手中道具、已揭示信息。]
负面约束：不要字幕水印；不要额外人物；不要切镜/反打/快剪；不要改变服装道具；不要提前看清[需保护信息]。
```

## Independent Clip Prompt

Write one continuous clip:

1. Start from an explicit inherited state.
2. Identify the one dramatic event.
3. Give exact dialogue when speech matters.
4. Describe the listener's reaction.
5. Use one continuous camera setup.
6. End on an exact reusable state.

For camera language, keep the instruction direct and physical:

- 主体动作: who moves, in which direction, doing what;
- 镜头运动: fixed, push-in, pull-back, pan, tilt, track/follow, small arc, or rack focus;
- framing progression: what changes from first frame to last frame;
- dramatic reason: pressure, reveal, concealment, pursuit, isolation, power shift, or intimacy.

Do not ask for a decorative move. If the move does not change pressure, information, or relationship, use a stable frame and let performance carry the beat.

Example:

```text
【Seedance 2.0 可复制提示词｜镜6｜6秒｜DIALOGUE】
参考资产：引用@角色-调查员-v1、@角色-审查官-v1、@场景-档案院落-夜、@上一镜尾帧-镜5。
画幅与时长：竖屏9:16，6秒，都市悬疑写实质感，冷白走廊灯。
首帧：完全继承上一镜尾帧：审查官背对调查员站在走廊中央，调查员位于他身后三步，右手藏在外套口袋中。
主体动作：审查官不回头，肩膀微微停住；调查员先停半拍，瞳孔轻微收紧，但身体不后退；她回答后，审查官才缓慢转身。
镜头运动：固定中近景，小幅横移半米保持两人同框，焦点从审查官肩线缓慢转到调查员眼神，机位不切换。
音频与对白：走廊低频空调声；审查官低声说：“昨晚，你进过库房吗？”调查员平静回答：“我整晚都在档案室。”审查官听完后眼神压低。
尾帧：两人相距三步正面对视，审查官在画面左侧，调查员在右侧，调查员右手仍藏在外套口袋中。
负面约束：不要字幕水印；不要反打切镜；不要新增第三人；不要改变调查员外套和手部位置；不要让两人距离突然变化。
```

## Dialogue

- Put the exact line in quotation marks.
- Keep one unit to one short exchange when accurate speech is important.
- Default to one spoken line per independent unit; carry the listener's reply into the next unit.
- State who speaks first and when the listener reacts.
- 音频与对白 must include exact speech, delivery, listener reaction, and any needed ambient or action sound.
- Do not overlap dialogue unless overlap is dramatically necessary.
- If a long argument is essential, split it into alternating speaker/reaction units.
- Calculate the exact line at four Chinese characters per second and reserve at least 0.5 seconds for the listener reaction. Split whenever it does not fit.
- Do not replace speech with “人物交谈” or thematic summaries.

## Continuity Handoff

首尾帧 must be explicit: the first frame gives the inherited state and composition, while the last frame becomes the next prompt's reusable physical state.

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
