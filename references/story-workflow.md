# Story Workflow

Use this reference when the task is about short-drama creation, rewrite, expansion, episode planning, script drafting, or story-level diagnosis.

## Stage Rhythm

### 1. 创作设定卡

Collect or infer:

- 题材: 都市情感, 霸总, 甜宠, 重生逆袭, 豪门恩怨, 萌宝, 家庭伦理, 悬疑反转, 古装情感, 武侠爽剧, 职场现实, or user-defined variant.
- 受众: gender, age, platform taste, emotional appetite.
- 集数: usually 20-100 for serial short drama.
- 单集时长: usually 45-120 seconds unless specified.
- 基调: 爽, 虐, 甜, 悬疑, 荒诞, 现实, 燃, 黑色幽默.
- 结局方向: 大团圆, 开放, 复仇完成, 事业胜利, 情感和解, 反讽, or unresolved hook.

If information is missing, create a minimum viable setting card and label assumptions.

### 2. 故事方案

Output:

- 一句话概念
- 核心戏剧动作: 角色目标 -> 阻碍 -> 结果
- 核心卖点
- 世界观 or situation setup
- 主线冲突
- external pressure source
- internal wound or desire
- 人物弧光
- commercial highlights
- first-episode opening hook

Good short-drama concepts create a clear emotional transaction: the viewer knows what injustice, desire, reversal, or secret they are watching for.

Name the `核心观看承诺` explicitly. Examples: 看她如何把被抢走的功劳拿回来, 看他如何用现代格斗打穿江湖赔率, 看重生女主如何在订婚宴反杀前世骗局, 看两个被系统压榨的人能不能保住彼此.

The `核心戏剧动作` is the smallest story proof. It must contain:

- a visible goal someone is pursuing now;
- a direct obstacle, person, rule, deadline, debt, secret, or cost pushing back;
- a result that changes power, information, relationship, choice, or consequence.

If a scene can only be summarized as mood, backstory, worldbuilding, or "they talk", it is not ready. Rewrite it until the goal, obstacle, and result can be seen or heard.

### 3. 角色设计

Each major character should carry plot pressure:

- 主角: desire, wound, shame, secret, practical obstacle.
- 对手: understandable pressure, not pure evil; they may be passing down KPI, family shame, debt, status anxiety, survival fear, or a hidden bargain.
- ally: gives tools, warmth, temptation, or contrast.
- love interest: creates emotional reward or contradiction.
- system character: boss, family elder, CEO, school authority, underworld leader, sect master, algorithm, or institution.

Scale character depth to scope:

- one scene or one episode: desire, pressure, contradiction, visible behavior lock;
- 3-10 episodes: add Want, Need, Lie, and a planned reversal point;
- long serial or batch outline: read `references/serial-workflow.md`.

角色提示词 must support visual consistency. Include stable costume, hair, face temperament, key props, and background style.

For realistic genres, show system pressure through visible objects or rituals: contracts, group chats, meeting rooms, rankings, medical bills, family tables, marriage documents, tournament rules, household rules, or public announcements.

### 4. 分集目录

Each episode needs:

- one core event
- one core dramatic action: goal -> obstacle -> result
- one emotional beat
- one decision, reveal, reversal, or consequence
- one hook

Avoid episodes that only explain background. If exposition is necessary, attach it to pressure: confrontation, deadline, accusation, mistake, temptation, or public embarrassment.

For multi-episode outlines, batch writing, or long serial tracking, read `references/serial-workflow.md` after this file.

### 5. 单集剧本

Use the platform-formatted shootable structure by default:

```markdown
《剧名》

剧情简介：
[1-3句话]

人物小传：
[角色名，年龄，身份/职业，性格与核心压力。]

第一集

1-1 地点 时间 内/外
人物：角色A、角色B
△画面动作与人物神态。
角色A（情绪）：台词。
角色B：台词。
```

Rules:

- Start with conflict, suspense, contrast, or humiliation.
- Every scene should have a micro dramatic action: goal -> obstacle -> result.
- Dialogue should be short, playable, and edged with subtext.
- Short dialogue does not mean sparse dialogue. A confrontation, romance beat, interrogation, negotiation, or family conflict needs visible exchange.
- Action descriptions should be visible and shootable.
- Every scene should change power, information, emotion, or decision state.
- End with a hook that makes the next episode necessary.
- Replace explanation with visible pressure whenever possible: a hand tightening around paper, a phone buzz, a door closing, someone leaving before the answer, a public silence, or a prop that exposes the trap.
- Preserve exact lines that change power, reveal identity, force a choice, establish a relationship, deliver a爽点, or create the hook.
- Put `《剧名》`, `剧情简介`, and `人物小传` before the formal script.
- Each episode starts with an episode line such as `第一集` or `第 1 集：标题`.
- Each scene must include a unique `集数-场次` scene number, a complete scene heading with location/time/interior-exterior, and a `人物：` line.
- Prefix visual action paragraphs with `△`.
- Dialogue must use `人名（情绪）：台词` or `人名：台词`; do not omit the speaker name or colon.
- Use `OS` for inner monologue and `VO` for voiceover.
- `画外音：...` is acceptable when the voice has no visible speaker.
- Use paired `【闪回】` and `【闪出】` for flashbacks, dreams, or memory inserts.
- Use `△画面切换：快剪蒙太奇...` for montage or rapid passage-of-time transitions.
- If the user asks for SFX or 音效 in platform scripts, encode it as a `△` action/sound line or `画外音：...` when the speaker is not visible, rather than adding a mandatory extra field that breaks the platform format.

### 6. 粗分镜体检

Use this only when a script is about to move into asset creation, storyboard conversion, or video prompts. Do not run it for a script-only delivery unless the user asks for diagnosis.

This is not a full storyboard. Output one compact `关键画面表` that compresses the script into representative visual moments:

| 序号 | 关键画面 | 人物/地点 | 戏剧功能 | 风险 |
|---|---|---|---|---|

Check only the issues that affect downstream production:

- whether the opening image already has pressure, contrast, danger, shame, or an unresolved question;
- whether the middle keeps changing action, information, power, emotion, or choice instead of only explaining setting;
- whether the number of visible roles, locations, rules, or factions may feel crowded for the target duration;
- whether the ending image leaves a next-step problem.

When the next step is assets, storyboard conversion, or video prompts, also output `关键帧验证提示词`: 3-5 still-image prompts the user can generate to test whether the opening pressure, middle progression, visual density, reveal, and ending hook are visually legible. Use still frames only, not video prompts or shot chains.

```markdown
| 图 | 对应画面 | 验证目的 | 生图提示词 | 负面约束 |
|---|---|---|---|---|
```

Each validation prompt should include character/costume locks, location, prop state, composition/camera angle, light/color, and the one dramatic pressure being tested. Do not include multiple cuts, full scene action, hidden reveals, or exact readable text unless a reference asset exists.

ponytail: limit this to 3-5 representative stills; if the user needs per-shot visual QA, upgrade later to the `单镜静帧/首帧图提示词` table in `references/templates.md`.

End with one of three conclusions:

- `可继续`: proceed to assets, storyboard, or video prompts.
- `可继续但有风险`: continue the requested delivery, but list 1-3 minimal script changes that would reduce risk.
- `建议先改剧本`: the core conflict is unclear or the opening lacks a viewing promise. If the user requested an all-in-one output, still continue, but mark the risk clearly in the QA/risk section.

## Confirmation Policy

From-zero creation should pause after major stages:

1. setting card
2. story proposal
3. character design
4. episode outline
5. sample episode script
6. rough visual triage only when moving into assets/storyboards/video prompts
7. video storyboard package

If the user asks for a direct output, do not stop for unnecessary confirmation.

## Common Short-Drama Problems

- Slow open: conflict arrives too late.
- Flat protagonist: desire and wound are unclear.
- Weak villain: no pressure source beyond "being bad".
- Weak system: conflict depends on one villain instead of visible rules, hierarchy, cost, or survival pressure.
- Repeated episodes: same emotional state, no new cost.
- Soft hook: episode ends after the tension resolves.
- Novel prose: too much internal narration, not enough playable action.
- Overexplaining dialogue: characters tell the audience what the scene already shows.
- Underwritten exchange: visuals are detailed but characters do not pressure, answer, refuse, interrupt, test, or expose one another.
- Runtime fiction: the written dialogue cannot physically fit the stated episode duration.
