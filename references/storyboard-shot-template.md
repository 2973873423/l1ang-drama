# Storyboard Generation-Unit Templates

## Compact Model Execution Template

Use this by default when the user wants prompts to copy into a video model.

```markdown
## 单元预算

| 镜号 | 准确台词 | 字数 | 语音 | 反应/动作 | 最低所需 | 单元时长 | 结果 |
|---|---|---:|---:|---:|---:|---:|---|

## 全局资产与状态

| ID | 稳定描述 | 开始状态 | 本段变化 | 结束状态 |
|---|---|---|---|---|

### 镜N | 6秒 | 标题 | DIALOGUE

**【对应剧本/权力变化】**
[Source beat and the one change produced by this unit.]

**【继承起始状态】**
继承：[镜1写“开场，无上镜”；镜2起逐字复制上一镜的“结束状态”]
开场动作：[只写继承状态之后发生的可见变化；无则写“无”]

**【准确对白与听者反应】**
[One exact speaker line by default; delivery plus listener's visible response. Use 无 when silent.]

**【时长校验】**
[Example: 17字/4=4.25s + 1.25s反应 = 5.5s <= 6s PASS.]

**【连续机位动作】**
机位动机：[pressure / reveal / conceal / pursuit / isolation / power-shift / intimacy; pick one and tie it to the dramatic change.]
运动设计：[One continuous setup and 2-4 beats. Specify shot size, angle/height, screen direction, subject blocking, camera move, and focus shift. No cuts, reverse shots, or shot-size arrows.]

**【结束状态/交接】**
结束状态：[Exact reusable physical state.]
交接锚点：[The next action/sound/gaze/prop anchor.]

**【首帧/尾帧参考】**
[Two short sentences, not two full duplicate prompts.]

**【Seedance执行提示词】**
Seedance 2.0 可复制提示词：
```text
【Seedance 2.0 可复制提示词｜镜N｜6秒｜DIALOGUE】
参考资产：[角色、服装、场景、道具、上一镜尾帧 ID]
画幅与时长：[竖屏9:16 / 横屏16:9，6秒，写实/风格]
首帧：[继承状态与开场构图]
主体动作：[2-4个可见动作，按发生顺序]
镜头运动：[一个连续机位，写景别、角度/高度、移动方式、速度、跟随对象、焦点变化]
音频与对白：[环境声/动作声；准确台词；说话方式；听者反应]
尾帧：[可被下一镜复制的结束状态]
负面约束：[3-6个本镜风险]
```

**【负面约束】**
[3-6 unit-specific risks.]
```

## Director Detail Template

Use only when the user asks for a director breakdown, detailed blocking, or diagnosis. It may additionally include:

- source-faithfulness map;
- separate previous-end and start-state fields;
- spatial composition and axis;
- detailed performance intention;
- diegetic sound and music;
- separate first-frame and last-frame prompts;
- detailed QA.

Do not output both compact and detailed templates unless the user asks for both.

## Atomicity Limits

Split when:

- more than one edit is implied;
- more than one equally important event occurs;
- the line plus reaction does not fit;
- a speaker reply would overload the unit;
- the final state is ambiguous.

For long dialogue:

```text
镜3A：甲说一句，乙可见反应
镜3B：乙回应一句，甲可见反应
镜3C：物证或动作改变局势
```

More units do not make the drama slower when every unit moves power or information.

## Camera Interest

Avoid defaulting every unit to “固定中景”. Choose a motivated camera relation:

- pressure: slow push-in, low shoulder-level angle, foreground obstruction, or narrowing two-shot;
- reveal: lateral move, tilt, rack focus, or hand/prop-led follow that exposes exactly one new fact;
- conceal: over-shoulder, partial crop, shallow focus, back side of prop, or blocked line of sight;
- pursuit: handheld or restrained follow, keeping screen direction consistent;
- isolation: wider negative space, high angle, or pull-back after a line lands;
- power-shift: start favoring the dominant person, then drift/reframe toward the person gaining control;
- intimacy: close two-shot, small arc, or locked camera that lets micro-reactions carry the beat.

Adjacent units should vary at least one of distance, height, angle, foreground layer, subject relationship, or motion pattern, while preserving axis, screen direction, and inherited state.

## Declaration Consistency

The following values must agree:

- unit duration in the header;
- planned duration in the unit-budget table;
- right-hand duration limit in `【时长校验】`;
- dialogue character count in the budget and formula.

Count Chinese characters, letters, and numbers; ignore punctuation and spaces.

Count only spoken lines. Do not count quoted prop labels, screen text, or action descriptions.

Copy `结束状态：` into the next `继承：` mechanically. Do not add “仍”, remove parenthetical details, replace synonyms, or normalize punctuation.
