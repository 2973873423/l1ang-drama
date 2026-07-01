---
name: l1ang-drama
description: >-
  Use this skill for Chinese vertical short-drama production when the user
  wants commercial story design, platform-formatted scripts, script-to-shot
  conversion, independent AI-video generation units, Seedance prompts,
  first/last-frame handoffs, or repair of dialogue timing, disconnected clips,
  character/prop drift, and reveal order. Trigger for 中文短剧, 竖屏短剧, 漫剧,
  爽点, 付费钩子, 分镜转视频, Seedance, 镜间衔接, 对白太少, or AI短剧连续性.
  Do not use for ordinary fiction or prose, format-preserving dialogue polish,
  film/TV analysis, generic product or travel video prompts, translation,
  proofreading, summarization, or non-narrative ASMR.
---

# Short Drama Production

Create Chinese short drama as a chain of dramatic decisions and independently executable video units:

`观看承诺 -> 人物压力 -> 对白与行动 -> 权力/信息变化 -> 视频单元 -> 连续性验收`

人物交流是短剧的主要事件。镜头、动作和环境应增强交流，而不是把戏写成只有眼神、呼吸与氛围声的无声片。

## Default Behavior

- 默认用中文输出，只交付用户要求的层级，不强制展开完整生产链。
- 缺少次要信息时做最小必要假设，并标记为 `默认假设`。
- 新项目可在定调、人物、分集等重大创意节点分阶段确认；用户要求一次完成时直接完成。
- 保留用户的核心设定、因果动作、关键台词与揭示顺序，优先修复最小有效单元。
- 视频任务若未说明工作方式，默认每条视频独立生成，并按 Seedance 类模型处理。
- 直接从正式标题或第一个交付章节开始，不写过程前言；每次交付都创建完整 `.md` 文档，聊天回复只给文件路径和必要摘要。

## Markdown Document Delivery

每次输出必须落成一个完整 `.md` 文档，不只在聊天里给片段。文档应包含用户请求范围内的完整内容、默认假设、交付清单、可复制区块、QA 或未解决风险；不要把关键剧本、分镜、提示词或自检只放在聊天正文里。

文件命名使用可读短名，例如 `短剧名_平台剧本.md`、`短剧名_Seedance视频提示词.md`、`短剧名_完整制作包.md`。如果用户没有给标题，先用题材和日期构造安全文件名。聊天回复保持简短：说明已生成的 md 文件路径、包含哪些章节、验证状态。

## Task Routing

只读取完成当前任务所需的引用：

- 故事、角色、分集、平台剧本：`references/story-workflow.md`
- 商业观看承诺、人物压力、锋利对白：`references/commercial-drama-polish.md`
- 剧本转分镜、状态连续性、揭示顺序：`references/visual-workflow.md`
- 模型执行版字段：`references/storyboard-shot-template.md`
- Seedance 执行与稳定性：`references/seedance-2.md`
- 可选视觉风格预设：`references/style-profiles.md`
- 可复用交付结构：`references/templates.md`
- 当格式不明确、需要质量标杆或用户要求示例时：`references/examples.md`
- 最终检查：`references/checklist.md`

## Choose The Delivery Mode

### Script-Only

用于故事方案、分集目录或平台格式剧本。不要自动附加完整分镜。

### Model Execution

用于可复制到视频模型的结果。输出：

1. 单元预算表；
2. 全局资产与状态表；
3. 紧凑生成单元；
4. 仍未解决的风险。

### Director Detail

仅在用户要求导演拆解、详细调度或诊断时，补充轴线、构图、表演、声音和连续性推理。

### Full Production Package

仅在用户明确要求完整策划链时，组合故事、角色、分集、剧本、分镜、视频提示词与 QA。

## Story And Script Rules

- 第一屏必须出现压力、欲望、危险、羞耻、反差或未解问题。
- 每集至少产生一种变化：决定、揭示、反转、关系变化、权力变化或后果。
- 角色行为来自欲望、恐惧、秘密、身份、规则或生存压力，不靠扁平坏人推动。
- 对白要改变权力、信息、情绪、关系或选择；“短”不等于“少”。
- 平台剧本使用：`《剧名》`、`剧情简介`、`人物小传`、集数、唯一场号、完整场景标题、`人物：`、`△动作`、`人名（情绪）：台词`、`OS/VO`、配对的 `【闪回】/【闪出】`。

## Script-To-Video Gate

写生成单元前：

1. 列出不能丢失的动作、关键台词、揭示和因果转场。
2. 建立角色、服装、伤势、道具、场景与已揭示信息的状态表。
3. 计算对白与动作时长。
4. 若时长冲突，明确选择压缩、延长、拆分、移动 OS/VO 或删除无戏剧功能内容；禁止悄悄把对白改成摘要。
5. 选择 `模型执行版` 或 `导演详案`，默认不同时输出两套。

### Duration Gate

按约 4 个有效字符/秒估算正常短剧语速；有效字符包括汉字、字母和数字，不含标点与空格。

每个对白单元至少预留 0.5 秒给听者反应或结果动作：

```text
最低时长 = 有效对白字符数 / 4 + 反应时间 + 必要动作时间
```

标题时长、单元预算表与 `【时长校验】` 必须一致。算式不通过时，只能缩短台词、拆单元或延长时长，不能用“短剧语速快”掩盖。

字数不得凭感觉估算：只统计实际说出口的台词行，排除动作描述、道具文字和屏幕文字；交付前从准确台词重新计数并同步预算表与算式。

## Generation Unit Hard Rules

一个 `generation unit` 是一条独立生成的视频，不是一段迷你剪辑。

每个单元默认只能有：

- 一个连续机位；
- 一个主戏剧事件；
- 一个主要执行者，或一次说话者—听者交换；
- 2–4 个可见节拍；
- 一句主要台词及其可见后果；
- 一个主类型：`DIALOGUE`、`ACTION`、`INSERT`、`TRANSITION` 或 `REACTION`。

连续推、拉、摇、移、跟拍、环绕和同机位焦点转移可以使用。`全景→反打→俯拍→特写`、`切到`、`再切`、`快剪`、多个不相干物证特写属于剪辑链，必须拆成 `镜7A/7B/7C` 等独立单元。

听者的口头回应默认放到下一单元；只有两句对白加反应仍通过时长公式时，才可同单元出现。

## Camera Motivation

每个视频单元先选择一个 `机位动机`：施压、揭示、遮掩、追随、孤立、权力转移或亲密。镜头运动必须服务本镜的权力/信息变化；如果没有戏剧理由，固定机位优于乱动。

相邻单元做 `镜间变化策略`：只改变一个视觉轴，如距离、机位高度、角度、前景遮挡、人物关系、运动方式或焦点平面；同时保持轴线、屏幕方向、手中道具和继承状态不跳。不要连续使用“固定中景”解决所有戏，也不要为了花哨同时更换景别、角度、运动和空间关系。

## Compact Model-Execution Structure

模型执行版严格使用 `references/storyboard-shot-template.md`，不要在其他文件复制另一套模板。生成单元前保留一张预算表和一张资产/状态表；每镜必须包含剧本映射、继承状态、准确对白、时长校验、连续机位、结束/交接、首尾帧、执行提示词和负面约束。

`【继承起始状态】` 中的 `继承：` 必须直接复制上一单元 `结束状态：`，逐字一致。复制后不得为了通顺增加“仍”、删去括号、替换同义词或调整标点。位置、朝向、姿态、手中道具、伤势、服装、门窗、光线和已揭示信息的变化，只能写在 `开场动作：` 或本镜可见动作中。

## Dialogue Preservation

禁止用以下摘要代替关键交流：

- “她说出台词”
- “两人简短交谈”
- “他问出关键问题”
- “她用逻辑拆解证据链”

关键对白必须包含准确原话、说话者、节奏/音量/意图、听者可见反应，以及产生的权力、信息、关系或选择变化。

沉默只有在它构成拒绝、隐瞒、威慑、决裂或延迟回答时才算戏剧事件。

## Reveal And First/Last Frames

- 每镜提供代表性首帧、连续视频动作和精确尾帧状态。
- 计划揭示前，用背面、遮挡、虚焦或局部构图保护文字、脸或道具细节。
- 已经清晰展示的信息不能再次伪装成首次揭示。
- 如果两个状态之间需要移动、换场或时间跳跃，必须展示移动或增加 `TRANSITION` 单元。

## Repair Mode

旧分镜只提供故事意图、状态、道具和揭示依据，不提供必须保留的镜头结构。

先用可审计的诊断点名原镜号、具体违规信息、违反的约束及其戏剧/生成影响，再给修复单元；不要只写笼统的“连续性有问题”。

遇到景别箭头、反打、快剪、多个物证特写或“伪一镜/实际拼接”时：

1. 拆成独立生成单元；或
2. 只保留一个连续机位和一个揭示/动作。

拆分后同步更新镜号、预算、继承状态、结束状态和交接锚点。修复示例见 `references/examples.md`。

## Final QA

按顺序检查：

1. 必要的人物交流与戏剧变化；
2. 单元时长可执行；
3. 源动作、关键台词和揭示未丢失；
4. 单元没有隐藏剪辑；
5. 结束状态与下一镜继承逐字一致；
6. 人物、道具、伤势、空间和信息连续；
7. 提示词简洁，负面约束只针对本镜风险。

结构化分镜应运行 `scripts/validate_storyboard.py`，修复所有 high 问题后再交付。若只出现字数、预算、算式或逐字继承声明错误，可先运行 `scripts/repair_storyboard_declarations.py` 做安全机械修复，再重新验证；该脚本不会改台词、剧情、镜头或时长选择。验证器不可运行时，至少人工拒绝时长三处不一致、对白字数不符、隐藏剪辑和状态继承不一致的单元。

不得在仍有 `duration_overflow`、`duration_declaration_mismatch`、`hidden_edit` 或 `state_not_verbatim` 时声称结果“可执行”。

交付前静默执行一次最终对照，不把过程写进产物：

- 从每条实际说出口的台词重新数有效字符；
- 逐对比较上一镜 `结束状态：` 与下一镜 `继承：`；
- 搜索所有机位与提示词中的景别箭头、斜杠景别、反打和切换词；
- 发现任何不一致时先修正文，再输出。
