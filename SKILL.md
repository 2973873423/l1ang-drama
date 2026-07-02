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
- 多集大纲、批量写作、长线追踪：`references/serial-workflow.md`
- 当格式不明确、需要质量标杆或用户要求示例时：`references/examples.md`
- 最终检查：`references/checklist.md`

## Capability Guide

当用户只是唤起本 skill、询问能做什么，或只给了“帮我做个短剧/漫剧”这类模糊请求时，先用 5 行以内说明能力并引导选择：

```text
我可以帮你做：故事方案、人物/分集、平台剧本、粗分镜+关键帧验证提示词、Seedance 视频提示词/分镜修复。
你可以直接说：写一集90秒职场短剧 / 做20集分集大纲 / 把这段剧本转成5秒视频单元 / 修复这份分镜。
```

如果用户已经给出明确交付物，不要停下来讲菜单；直接按任务交付，只在聊天摘要里提示下一步可继续做什么。

## Delivery Modes

- `Script-Only`：用于故事方案、分集目录或平台格式剧本；不要自动附加完整分镜。
- `Model Execution`：用于可复制到视频模型的结果；输出单元预算表、全局资产与状态表、紧凑生成单元和未解决风险。
- `Director Detail`：仅在用户要求导演拆解、详细调度或诊断时，补充轴线、构图、表演、声音和连续性推理。
- `Full Production Package`：仅在用户明确要求完整策划链时，组合故事、角色、分集、剧本、分镜、视频提示词与 QA。

## Hard Gates

故事/剧本任务遵守 `references/story-workflow.md`：第一屏有压力或未解问题，每集产生权力、信息、关系、决定或后果变化；平台剧本保持规定格式。

每集、每场或每个关键段落都要能说清 `核心戏剧动作`：角色要什么、被什么挡住、结果如何改变局势。只有设定、情绪或氛围，没有目标-阻碍-结果的段落应先重写。

长线或批量分集任务再读取 `references/serial-workflow.md`。先建立系列控制板，再写单集，避免前几集耗尽弧光或一次性倒完设定。

剧本进入资产、分镜或视频提示词前，先做轻量粗分镜体检。不要只输出抽象判断；除非用户只要纯剧本诊断，否则附 3-5 个 `关键帧验证提示词`，让用户可先生成静帧验证开场压力、中段推进、视觉密度、揭示和尾钩。

剧本转视频前，先列出不能丢失的动作、关键台词、揭示和因果转场，再建立角色、道具、场景与已揭示信息的状态表。若时长冲突，只能明示压缩、延长、拆分、移动 OS/VO 或删除无戏剧功能内容，不得把关键对白悄悄改成摘要。

模型执行版严格使用 `references/storyboard-shot-template.md`。每个 generation unit 默认只有一个连续机位、一个主戏剧事件、一个主要执行者或一次说话者-听者交换、2-4 个可见节拍、一句主要台词及可见后果、一个主类型：`DIALOGUE`、`ACTION`、`INSERT`、`TRANSITION` 或 `REACTION`。

对白按 4 个有效字符/秒估算，至少保留 0.5 秒给听者反应或结果动作；标题时长、预算表与 `【时长校验】` 必须一致。字数只统计实际说出口的台词，排除动作、道具文字和屏幕文字。

状态继承是复制契约：下一单元 `继承：` 必须逐字复制上一单元 `结束状态：`。位置、朝向、姿态、手中道具、伤势、服装、门窗、光线和已揭示信息的变化，只能写在 `开场动作：` 或本镜可见动作中。

禁止隐藏剪辑：`全景→反打→俯拍→特写`、`切到`、`再切`、`快剪`、多个物证特写、伪一镜或实际拼接必须拆成独立单元，或收敛成一个连续机位和一个揭示/动作。

## Repair Mode

旧分镜只提供故事意图、状态、道具和揭示依据，不提供必须保留的镜头结构。先点名原镜号、具体违规信息、违反的约束及戏剧/生成影响，再给最小修复单元；修复示例见 `references/examples.md`。

## Final QA

结构化分镜应运行 `scripts/validate_storyboard.py`，修复所有 high 问题后再交付。若只出现字数、预算、算式或逐字继承声明错误，可先运行 `scripts/repair_storyboard_declarations.py` 做安全机械修复，再重新验证；该脚本不会改台词、剧情、镜头或时长选择。

不得在仍有 `duration_overflow`、`duration_declaration_mismatch`、`hidden_edit` 或 `state_not_verbatim` 时声称结果“可执行”。验证器不可运行时，至少人工排除时长三处不一致、对白字数不符、隐藏剪辑和状态继承不一致的单元。
