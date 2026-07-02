# Templates

Use these templates when the user asks for a structured output or when consistency matters.

## Markdown Document Delivery

Every delivery should be written as one complete `.md` document. Use this shell when no more specific structure is required:

```markdown
# [项目名或交付标题]

## 交付清单

- 交付范围:
- 目标用途:
- 默认假设:
- 可直接复制使用的内容:
- 需要人工确认或后续试跑的风险:

## 正文

[完整剧本、分镜、提示词、设定、诊断或制作包内容。不要只写摘要。]

## 可复制内容区

[客户要粘贴到平台、视频模型、绘图模型或拍摄执行表中的最终内容。]

## 自检

- 格式:
- 戏剧功能:
- 连续性:
- 时长:
- 视频生成稳定性:
```

## 创作设定卡

```markdown
## 创作设定卡

- 题材:
- 目标受众:
- 集数/单集时长:
- 基调:
- 结局方向:
- 核心观看承诺:
- 默认假设:
```

## 故事方案

```markdown
## 故事方案

**一句话概念**:

**核心观看承诺**:

**核心戏剧动作**:
[角色目标] -> [阻碍/代价] -> [结果变化]

**核心卖点**:

**世界观/处境**:

**主线冲突**:

**外部压力源**:

**内部伤口/欲望**:

**人物弧光**:

**商业化亮点**:

**第1集开场钩子**:
```

## 角色小传

```markdown
### 角色名

- 身份:
- 表面形象:
- 真实动机:
- 秘密/压力:
- 关系功能:
- 反差感:
- 人物弧光:
- 正面立站AI绘图提示词:
```

## 分集目录

```markdown
| 集数 | 标题 | 核心戏剧动作 | 情节节奏 | 情感节奏 | 情绪爆点/爽点 | 关键反转 | 付费钩子 |
|---|---|---|---|---|---|---|---|
```

## 长线短剧控制板

```markdown
| 集 | 一句话故事 | 核心戏剧动作 | 情节节奏 | 情感节奏 | 角色变化额度 | 信息/伏笔 | 集末钩子 |
|---|---|---|---|---|---|---|---|
```

## 记忆快照

```markdown
| Track | Current state | Changed this episode | Must carry forward |
|---|---|---|---|
| 角色状态 |  |  |  |
| 关系/权力 |  |  |  |
| 伏笔/回扣 |  |  |  |
| 已公开信息 |  |  |  |
| 下集压力 |  |  |  |
```

## 平台格式剧本

```markdown
《剧名》

剧情简介：
1-3句话概括故事核心创意、主线冲突和核心观看承诺。

人物小传：
角色名，年龄，身份/职业，性格与核心压力。可附：角色人设提示词/正面立站AI绘图提示词。
角色名，年龄，身份/职业，性格与核心压力。可附：角色人设提示词/正面立站AI绘图提示词。

第一集

1-1 地点 时间 内/外
人物：角色A、角色B
△描述视觉画面、人物动作、神态、道具状态。每个动作段落独立成行。
△音效：可写环境声、动作声或SFX，但不要作为每场必填字段。
角色A（情绪）：台词内容。
角色B：台词内容。

1-2 地点 时间 内/外
人物：角色A、角色C
△描述视觉画面、人物动作、神态、道具状态。
角色C VO：画外音内容。
画外音：也可以用这种形式写不出现在画面中的声音。
角色A OS：内心独白内容。
△画面切换：快剪蒙太奇，角色A查资料、赶路、看手机消息，节奏逐渐加快。

【闪回】
△回忆或梦境画面。
角色A：闪回中的台词。
【闪出】

本集钩子：
△用一个新成本、揭露、选择、消息、门声、电话、人物出现或未回答的问题推动下一集。

下集预告：
一句话预告下一集的新压力或新反转，可选。
```

Formatting rules:

- Put `《剧名》` at the very top of the script file.
- `剧情简介` should be concise, usually 1-3 sentences.
- `人物小传` lists major characters and brief background. When useful, attach `角色人设提示词` or `正面立站AI绘图提示词`.
- Each episode starts with a standalone episode line such as `第一集` or `第 1 集：标题`.
- Each scene uses a unique episode-scene number such as `1-1`, `1-2`, or `第 1-1 场`.
- Each scene heading must include location, time (`日/夜` or another clear time), and interior/exterior (`内/外`).
- Each scene must include `人物：` and list all visible speaking or non-speaking characters.
- Visual action lines should use `△` when describing picture, movement, expression, prop state, or transitions.
- Dialogue format is `人名（情绪）：台词内容` or `人名：台词内容`. The character name and colon are required.
- Use `OS` for inner monologue and `VO` for voiceover, such as `许轻言 OS：...` or `许轻言 VO：...`. `画外音：...` is also acceptable when the speaker does not appear on screen.
- Use `【闪回】` and `【闪出】` as a pair for memory, dream, or past-event inserts.
- Use `△画面切换：快剪蒙太奇...` for montage or rapid visual transitions.
- Add `下集预告：` only when the user asks for serial packaging or when it helps clarify the paid hook.

## 单镜静帧/首帧图提示词

```markdown
| 镜头 | 画面用途 | 静帧瞬间 | 主体锁定 | 构图/机位 | 光线色彩 | 图像提示词 | 负面约束 |
|---|---|---|---|---|---|---|---|
| 镜1 | 开场压迫 | [选择最能代表本镜的冻结瞬间] | [角色/道具稳定描述] | [景别、角度、前中后景] | [光线、色调、质感] | [可直接用于生图的提示词] | [不要字幕、水印、错服装、额外人物等] |
```

Rules:

- Extract one representative freeze-frame per shot.
- Do not paste the full AI video prompt into the image prompt.
- Keep character identity, costume, prop, and scene state consistent with the storyboard.
- Prefer the moment with the clearest 爽点, pressure, reveal, or hook.

## 逐镜分镜与AI视频提示词

使用 `storyboard-shot-template.md` 中的唯一模型执行模板，避免维护两套字段定义。

## 自检报告

```markdown
## 自检报告

### 短剧节奏
- 开头抓人度:
- 核心观看承诺:
- 核心戏剧动作:
- 冲突密度:
- 双轨节奏:
- 情绪推进:
- 爽点频率:
- 尾部钩子:

### 商业短剧打磨
- 人物压力:
- 系统压力:
- 对白锋利度:
- 权力变化:
- 伏笔/信息释放:
- 付费钩子必要性:

### 视频生成稳定性
- 单镜主事件:
- 单一连续机位:
- 时长可执行性:
- 首尾状态继承:
- 角色一致性:
- 道具/伤势连续性:
- 景别/机位连续性:
- 表演可见性:
- 对白与听者反应:
- 信息揭示顺序:
- 物理细节:
- 负面约束:

### 合规风险
- 风险点:
- 收敛建议:

### 修改建议
1.
2.
3.
```
