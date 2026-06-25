# Visual Workflow

Use this reference for script-to-storyboard conversion, independent AI-video clips, continuity, and repair.

## 1. Source-Faithfulness Map

Before shot design, list:

| Source beat | Required action | Exact key line | Reveal constraint | Causal dependency | Planned unit |
|---|---|---|---|---|---|

Do not omit an action if later dialogue or plot assumes it happened.

Mark key lines as:

- `LOCK`: preserve exact or nearly exact wording;
- `SHARPEN`: may shorten without changing dramatic function;
- `CUTTABLE`: remove only if runtime requires it and no state changes.

## 2. Runtime Budget

Estimate spoken duration at roughly four Chinese characters per second.

Add:

- 0.3-0.8 seconds for a meaningful reaction;
- time for entrances, exits, prop handling, and physical action;
- room for hook emphasis.

If the scene cannot fit, report the conflict before designing shots. Provide a revised dialogue pass and show what was changed.

At unit level:

```text
minimum unit duration = spoken characters / 4 + at least 0.5 seconds reaction + required physical action
```

If this exceeds the planned duration, split or sharpen before writing the prompt.

Create a unit budget table before detailed prompts:

| Unit | Exact spoken text | Characters | Speech seconds | Reaction/action seconds | Required | Planned | Result |
|---|---|---:|---:|---:|---:|---:|---|

Every row must pass. Overall scene feasibility does not excuse a failing row.

Keep detailed arithmetic in this table. In compact units, repeat only a one-line result.

## 3. Global Continuity Ledger

Create one ledger per scene or sequence:

| Asset | Stable state at start | Changes | Final state |
|---|---|---|---|
| Character | position, costume, injury, prop | visible changes | state carried forward |
| Location | doors, windows, furniture, light | opened/moved/damaged | next-scene state |
| Prop | owner, hand, orientation, visibility | transfer/reveal/damage | final location |

Also define the spatial axis and screen directions.

## 4. Break Into Generation Units

A generation unit should be independently renderable.

Use these types:

- `DIALOGUE`: one speaker-listener exchange and reaction;
- `ACTION`: one continuous physical action and result;
- `INSERT`: one clue, prop, screen, or reveal;
- `TRANSITION`: movement, time, location, or audio bridge;
- `REACTION`: a dramatically necessary response that changes interpretation.

Do not combine multiple types when doing so creates hidden edits or state jumps.

## 5. Start And End State

In compact units, use labeled lines:

```text
【继承起始状态】
继承：[逐字复制上一镜“结束状态”]
开场动作：[继承后才发生的变化]

【结束状态/交接】
结束状态：[可被下一镜复制的物理状态]
交接锚点：[下一镜接入动作/声音/目光/道具]
```

In director-detail units, the next unit's `上一镜末帧状态` must be a verbatim copy of the prior unit's `本镜结束状态`.

This prevents attractive paraphrases from silently changing hand, position, facing, or prop state.

Treat this as copy/paste, not rewriting. Even harmless-looking edits such as adding “仍”, removing a hand detail, or changing punctuation fail the inheritance contract.

Continuity passes only when:

- positions match;
- movement direction matches;
- hand/prop ownership matches;
- door/window/object states match;
- costume/injury/environment states match;
- any difference is shown inside the unit.

## 6. Character Exchange

For dialogue-driven short drama, design around:

`pressure -> reception -> response or refusal -> visible consequence`

Keep both people alive in the scene. Even when only one speaks, show what the listener does with the line.

For independent clips, prefer one speaker per unit. The response becomes the next unit and starts from the previous listener reaction. This produces both better speech control and stronger shot-to-shot causality.

Use silence only as:

- refusal;
- concealment;
- intimidation;
- emotional rupture;
- delayed answer.

## 7. Camera

Use one continuous setup per independent unit by default.

Allowed:

- fixed camera;
- continuous push/pull;
- pan/tilt;
- dolly/track/follow;
- restrained orbit;
- rack focus within the same setup.

Camera wording should look like:

```text
固定双人中景，摄影机沿桌边缓慢横移半米，始终保持两人同框。
```

Do not encode edits as:

```text
全景→中景
切反打
先特写再切双人
```

Split when the description requires:

- shot/reverse-shot edits;
- unrelated insert cutaways;
- overhead plus eye-level;
- wide plus macro without a motivated continuous move;
- several different times or locations.

## 8. Handoff Anchors

Connect units through one or more anchors:

- continuing action;
- continuing gaze;
- prop match;
- sound bridge;
- repeated composition;
- door/footstep/message cue;
- actual previous last-frame reference.

The handoff must state what the next unit starts from.

## 9. Reveal Control

Track what the audience already knows.

Before the planned reveal:

- show only the reverse side;
- keep text soft or occluded;
- crop identifying details;
- use partial reveal.

After the reveal, do not present the same information as new unless the dramatic meaning changes.

## 10. Delivery

Provide:

1. runtime/dialogue budget;
2. source-faithfulness map only for complex conversions or repairs;
3. global asset and state cards;
4. either compact model prompts or director-detail units, not both by default;
5. first/last-frame handoff;
6. unresolved QA findings only.
