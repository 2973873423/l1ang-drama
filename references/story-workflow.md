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

### 3. 角色设计

Each major character should carry plot pressure:

- 主角: desire, wound, shame, secret, practical obstacle.
- 对手: understandable pressure, not pure evil; they may be passing down KPI, family shame, debt, status anxiety, survival fear, or a hidden bargain.
- ally: gives tools, warmth, temptation, or contrast.
- love interest: creates emotional reward or contradiction.
- system character: boss, family elder, CEO, school authority, underworld leader, sect master, algorithm, or institution.

角色提示词 must support visual consistency. Include stable costume, hair, face temperament, key props, and background style.

For realistic genres, show system pressure through visible objects or rituals: contracts, group chats, meeting rooms, rankings, medical bills, family tables, marriage documents, tournament rules, household rules, or public announcements.

### 4. 分集目录

Each episode needs:

- one core event
- one emotional beat
- one decision, reveal, reversal, or consequence
- one hook

Avoid episodes that only explain background. If exposition is necessary, attach it to pressure: confrontation, deadline, accusation, mistake, temptation, or public embarrassment.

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
- For a long series, draft the first 1-3 episodes（前3集）one by one to lock tone and format before batch-writing（批量/分批写作）later episodes.
- If the user asks for SFX or 音效 in platform scripts, encode it as a `△` action/sound line or `画外音：...` when the speaker is not visible, rather than adding a mandatory extra field that breaks the platform format.

## Confirmation Policy

From-zero creation should pause after major stages:

1. setting card
2. story proposal
3. character design
4. episode outline
5. sample episode script
6. video storyboard package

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
