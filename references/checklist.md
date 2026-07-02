# QA Checklist

Use this before final delivery or when diagnosing a weak output.

## Short-Drama Rhythm

- [ ] The opening creates conflict, suspense, contrast, shame, desire, danger, or reversal quickly.
- [ ] The first episode makes a clear viewing promise: injustice to reverse, secret to reveal, romance to earn, revenge to complete, or status gap to cross.
- [ ] Every episode or scene has a visible `核心戏剧动作`: goal -> obstacle -> result.
- [ ] The protagonist has a clear desire, wound, and practical obstacle.
- [ ] The antagonist or pressure source has understandable motivation.
- [ ] Each episode changes power, information, emotion, or decision state.
- [ ] Batch outlines mark both `情节节奏` and `情感节奏`, with enough variation across episodes.
- [ ] Dialogue is short, playable, and not overloaded with explanation.
- [ ] Dialogue-driven scenes contain actual pressure-response exchanges rather than only gestures and atmosphere.
- [ ] Key power-shift, identity-reveal, relationship,爽点, and hook lines are preserved exactly or intentionally sharpened.
- [ ] The ending hook makes the next episode feel necessary.
- [ ] The plot avoids repeating the same beat with different wording.

## Commercial Drama Polish

- [ ] The first screen contains visible pressure, not only setup.
- [ ] The core conflict can be described as an emotional transaction the audience wants to finish watching.
- [ ] Major roles are driven by pressure such as money, KPI, family shame, survival, status loss, love, revenge, or a secret.
- [ ] The story shows system pressure through rules, contracts, meetings, messages, rankings, family rituals, debt, or authority structures.
- [ ] Dialogue has edge or subtext; flat explanation is replaced by action, silence, prop pressure, or public stakes.
- [ ] The ending adds a new cost, reveal, relationship shift, or forced choice.

## Serial Control

- [ ] Long serial or batch-writing tasks include a control board before full episode scripts.
- [ ] The control board tracks `核心戏剧动作`, `情节节奏`, `情感节奏`, arc budget, information/reveal, and hooks per episode.
- [ ] Character change is paced; early episodes pressure the character without spending the whole arc too soon.
- [ ] Seeds and callbacks are registered, not left as loose clever details.
- [ ] A `记忆快照` is updated after each completed episode or after 5-6 scenes in a long episode when continuation matters.
- [ ] New episodes start from the latest character, relationship, clue, and public-information state.

## Platform Script Format

- [ ] The script starts with the full title in book-title brackets, such as `《剧名》`, at the very top.
- [ ] The script includes `剧情简介` before the formal episode content.
- [ ] The script includes `人物小传` with major characters and brief backgrounds.
- [ ] Each episode starts with a standalone episode marker such as `第一集` or `第 1 集：标题`.
- [ ] Every scene has a unique episode-scene number such as `1-1` or `第 1-1 场`.
- [ ] Every scene heading includes location, time, and interior/exterior.
- [ ] Every scene includes a `人物：` line listing all characters in the scene.
- [ ] Visual action and performance lines use `△` where appropriate.
- [ ] Optional SFX/音效 are written as `△音效：...`, `△` action lines, or `画外音：...` when useful, without breaking the required platform fields.
- [ ] Dialogue follows `人名（情绪）：台词` or `人名：台词`; speaker name and colon are not omitted.
- [ ] `OS` is used for inner monologue and `VO` is used for voiceover when needed.
- [ ] `画外音：` or `VO` is used only for voices whose speaker is not visible in the frame.
- [ ] `【闪回】` and `【闪出】` are paired when flashbacks, dreams, or memory inserts appear.
- [ ] Montage or rapid transitions use a clear `△画面切换：` action line.

## Character And Visual Consistency

- [ ] Each major character has stable visual traits.
- [ ] Character prompts are front-facing full-body standing prompts unless the user requests otherwise.
- [ ] Important costume, hair, prop, injury, or transformation states are versioned.
- [ ] Relationship function is clear: ally, rival, pressure source, temptation, mirror, system, or love interest.

## Rough Storyboard Triage

- [ ] Rough triage is used only when a script moves into assets, storyboard conversion, or video prompts, not for ordinary script-only delivery.
- [ ] The `关键画面表` identifies opening pressure, middle progression, density risk, and ending hook.
- [ ] Visual-production triage includes 3-5 `关键帧验证提示词` that can be generated as still images.
- [ ] Each validation prompt tests one representative moment, not a full video action chain or hidden edit.
- [ ] The conclusion is one of `可继续`, `可继续但有风险`, or `建议先改剧本`.
- [ ] Risky scripts may still continue when the user requested an all-in-one output, but the risk is clearly surfaced.

## Storyboard Architecture

- [ ] Each shot has one main executor.
- [ ] Each shot has one main visual event.
- [ ] Each shot has a motivated camera intention: pressure, reveal, concealment, pursuit, isolation, power shift, or intimacy.
- [ ] Each independent generation unit uses one continuous camera setup unless multi-shot generation is explicitly justified.
- [ ] A unit does not hide edits such as wide -> reverse -> overhead -> macro.
- [ ] The unit contains no more than 2-4 visible beats by default.
- [ ] The shot count and unit durations are realistic for AI video generation.
- [ ] No shot asks the model to stage several equal actions at once.
- [ ] Each unit includes source mapping, start/end state, handoff anchor, exact dialogue when needed, and an execution prompt.

## Duration And Dialogue

- [ ] Spoken characters have been estimated against target duration.
- [ ] Dialogue alone does not consume more than 80% of runtime without an explicit fast-delivery decision.
- [ ] Every unit's line can be spoken inside its allotted seconds with reaction and action time remaining.
- [ ] Every dialogue unit reserves at least 0.5 seconds for listener reaction or consequence after speech.
- [ ] Every dialogue unit has a one-line arithmetic `时长校验`, backed by the unit-budget table.
- [ ] Every row of the unit-budget table passes; scene-level spare time is not used to hide an overloaded unit.
- [ ] One speaker per unit is the default; a two-line turn pair is used only when combined timing passes.
- [ ] No exact line is replaced by “说出台词”, “进行交谈”, or a thematic summary.
- [ ] Key dialogue identifies speaker, delivery, listener reaction, and resulting change.
- [ ] Silence functions as an answer, refusal, concealment, intimidation, or rupture.

## Source Fidelity

- [ ] Required actions, key lines, reveal moments, and causal transitions are mapped before shot design.
- [ ] Later dialogue never assumes an omitted action happened off-screen without an explicit transition.
- [ ] Any shortened or removed line is disclosed in the source map.
- [ ] The planned final reveal has not been shown clearly in an earlier unit.

## Continuity

- [ ] Every unit states the previous end state and its own start state.
- [ ] Every `上一镜末帧状态` is copied verbatim from the preceding `本镜结束状态`.
- [ ] The start state directly inherits the previous end state or visibly performs the change.
- [ ] Character position, facing, posture, gaze, and movement direction match.
- [ ] Hand occupancy and prop ownership/location match.
- [ ] Costume, hair, injury, dirt, wetness, and environment state match.
- [ ] Doors, windows, furniture, and clue orientation remain consistent.
- [ ] Adjacent shots vary one visual axis at a time: distance, height, angle, foreground layer, subject relationship, motion pattern, or focus plane.
- [ ] Adjacent shots avoid weak 景别 jumps unless motivated.
- [ ] Adjacent shots of the same subject change camera angle by 30-180 degrees.
- [ ] Screen direction is preserved or intentionally changed.
- [ ] Action matching is used at important cuts.
- [ ] Camera instructions do not conflict.
- [ ] Copy-ready prompts contain no shot-size arrows, “切到”, “反打”, or “再切” unless multi-shot generation is explicitly selected.
- [ ] A first-frame and last-frame handoff is available for independent generation.

## Physical Detail

- [ ] Mechanical subjects include before/change/after state.
- [ ] Human subjects include visible body, prop, clothing, contact, or environment detail.
- [ ] Abstract feelings are translated into visible behavior.
- [ ] Weight, resistance, impact, silence, or hesitation is visible when relevant.

## Prompt Stability

- [ ] Character locks are repeated per shot.
- [ ] Global asset references use stable IDs and versions.
- [ ] Missing repeated character, costume, location, prop, exact-text, or previous-last-frame references are surfaced as `缺失资产回查` instead of hidden in the prompt.
- [ ] Negative constraints target likely generation failures and do not repeat the full global ban list.
- [ ] No unwanted text, subtitles, title cards, logos, or watermarks.
- [ ] Style terms remain consistent across shots.
- [ ] AI video prompts are concise and executable, not copied entire script blocks.

## Machine-Checkable Declarations

- [ ] `镜N | X秒` matches the unit-budget planned duration.
- [ ] The right-hand limit in `【时长校验】` also equals `X秒`.
- [ ] Dialogue character counts exclude punctuation/spaces and match the exact spoken text.
- [ ] `【继承起始状态】` contains `继承：` and `开场动作：`.
- [ ] From 镜2 onward, `继承：` is a verbatim copy of the previous `结束状态：`.
- [ ] `【结束状态/交接】` contains `结束状态：` and `交接锚点：`.

## Image Prompt Extraction

- [ ] One still/freeze-frame prompt is extracted per requested shot.
- [ ] Rough triage prompts cover only opening, middle, density/reveal, and ending-hook validation unless per-shot QA is requested.
- [ ] Image prompts use the representative moment, not the entire video action chain.
- [ ] Character locks, costume, props, and scene state remain consistent with the storyboard.
- [ ] Each image prompt includes composition/camera, light/color, and negative constraints.

## Revision Diagnosis Labels

- `story_hook`: hook arrives too late or resolves too cleanly.
- `conflict_density`: scene has talk but little pressure.
- `character_motivation`: desire, fear, or secret is unclear.
- `opening_force`: first screen lacks pressure, shame, danger, desire, contrast, or a question.
- `viewing_promise`: audience cannot tell why this series is worth continuing.
- `role_pressure`: a major role behaves from plot convenience rather than believable pressure.
- `system_pressure`: conflict relies on a flat villain instead of visible rules, hierarchy, or survival pressure.
- `line_edge`: dialogue explains instead of changing power or revealing subtext.
- `dialogue_function`: a necessary exchange is missing, vague, or reduced to atmosphere.
- `duration_overflow`: dialogue and action cannot fit the target time.
- `source_fidelity`: an action, line, reveal, or causal transition was lost.
- `generation_atomicity`: one independent prompt contains hidden edits or too many events.
- `start_end_state`: adjacent units do not inherit the same physical state.
- `prop_continuity`: hand, owner, orientation, visibility, or damage state changes without explanation.
- `reveal_order`: information is shown before the intended payoff.
- `hook_necessity`: ending is interesting but does not force the next episode.
- `script_format`: missing title, synopsis, character bible, episode marker, scene number, scene heading, character line, or required dialogue format.
- `subject_focus`: too many subjects/actions compete.
- `performance_intent`: emotion is named but not performed.
- `physical_detail`: state change, contact, weight, or resistance is missing.
- `continuity`: 景别, angle, screen direction, or action match is unclear.
- `model_risk`: wording invites AI drift or overloaded generation.
