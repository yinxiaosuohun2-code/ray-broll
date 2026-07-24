# Google video prompt adapter

本规范只把批准的首帧、尾帧和模型无关 motion intent 转写为创作者可复制的 Google 图生视频提示词。它不路由请求、不调用模型，也不保证不同 Google 入口提供相同能力。

## 模型无关输入契约

### 从 motion-prompts.md 与 approved frames 派生

每个镜头从 `motion-prompts.md`、批准首帧和尾帧派生以下视觉输入：

- `frame role`：该帧在叙事中的职责。
- `knowledge claim`：本镜保持不变的知识主张。
- `visual proof`：运动需要保全或强化的视觉证据。
- `reference-image role`：首帧作为构图 / 资产锚点，尾帧作为过程目标或下一镜锚点。
- `hero event`：唯一的核心视觉变化。
- `motion cast`：核心变化之外 3–5 个证据元素的对象、路径和时序。
- `layer duties`：前景、中景、背景分别承担的动作和证据职责。
- `camera`：机位、景别、方向、幅度及是否静止。
- `start/development/end state`：起始、发展和稳定结尾的可见状态。
- `identity/layout/material/text locks`：身份、比例、版面、材质、已有文字与品牌锁。
- `continuity`：`expressive-bridge` 或 `anchor-lock`。

### 从 Gate0/brief 读取 creator choices

`duration` 与 `aspect` 共用三级语义：用户明确选择时标记 `explicit user choice`；未明确但 `brief.md` 已有 canvas、beat duration 等项目值时沿用并标记 `assumed project default`；两者都没有时标记 `unspecified—creator must choose in target entry`。不得发明通用平台默认。

- `duration`：按上述三级语义读取每镜或期望时长。
- `aspect`：按上述三级语义读取目标画幅。
- `audio choice`：用户明确选择声音职责时标记 `explicit responsibility`；否则标记 `silent-default`，即静音、无对白、无字幕、无模型生成文字。

这些字段只属于 adapter 输入和输出提示词文件，不得写回 `storyboard.json`，也不得写回 `motion-prompts.md`；不得把它们解释成生产路由、API 调用或执行指令。

## Google model profiles

先明确目标 Google 模型配置，再写时长、时间段和首尾帧职责；不得把一个模型的时长规则套到另一个模型。若用户已指定模型，直接沿用；若未指定且项目需要单条 10 秒连续图生视频，推荐并标记 `Gemini Omni Flash`。这不是模型调用或路由指令。

### Gemini Omni Flash

`Gemini Omni Flash` 的单条视频可使用 **10 seconds**。把它设计成一个 **single continuous time-lapse event**：允许 **2-3 causal beats**，但所有阶段必须服务同一个可读的因果变化，并由首帧和稳定尾帧铆定。对这种 10 秒连续事件 **do not split** 成两个 5 秒片段，除非用户主动要求分段或叙事确实包含两个不能共用同一首尾锚点的独立事件。

建议把 10 秒写成 `0–2s hook → 2–7s transformation / conflict → 7–10s settled endpoint`；时间段是叙事节奏，不是强制 API 参数。入口若支持尾帧或多图参考，按界面能力提交；若只支持首帧，尾帧仍是生成目标与下一镜构图依据。

### Veo

`Veo` 与 Omni Flash 不是同一时长契约。当前 `Veo` 的 **image-to-video** 规格按 **8 seconds** 规划；不可因本规范中存在 Omni Flash 的 10 秒模式而假定 Veo 图生视频也支持 10 秒。若用户选择 Veo，则在 8 秒内完成同一核心事件，并据其实际入口能力使用首帧或尾帧。

### Shared prompt construction

采用 `Cinematography + Subject + Action + Context + Style/ambiance` 的自然语言组织方式，但以知识点、首尾状态和视觉证据为约束，而不是堆叠电影术语。

每镜只保留一个核心叙事事件和一个主相机运动。`Motion cast` 可以同时包含多个纸片证据元素，只要它们共同解释同一事件。默认使用 `expressive-collage`；高冲击或伪 3D 镜头必须有明确的稳定终点。

由 `duration` 决定时间段分配，并按已选时长写成 2–3 个时间段：`hook` 建立首帧职责与可读焦点，`hero` 完成核心事件，`settled endpoint` 落到尾帧状态。

**入口支持：** 若实际入口支持首尾帧或多图参考，创作者按其界面能力提交；若只支持首帧，尾帧仍是视觉目标和下一镜构图依据。不伪造参数，也不声称入口必然支持某项能力。

输出提示词依次包含：画幅与时长、参考图职责、知识主张、Motion cast、相机、分层职责、时间段、Continuity、稳定终点和禁止项。禁止项至少锁定身份、布局、材质与既有文字，并禁止新文字、标志、水印和无关主体。

音频默认静音、无对白、无字幕、无模型生成文字；若用户明确选择声音职责则使用该选择，否则不增加语音、音乐、音效或屏幕文字。

创作者提示词骨架：

```text
[Aspect] explicit user choice: ...; else existing project value as assumed project default: ...; else unspecified—creator must choose in target entry.
[Duration] explicit user choice: ...; else existing project value as assumed project default: ...; else unspecified—creator must choose in target entry; use the value to allocate 2–3 periods.
[Audio responsibility] explicit responsibility: ...; otherwise silent-default: silent; no dialogue, no subtitles, no generated text.
[Reference-image role] start frame anchors the composition and asset identity; end frame is the registered visual target when supported, otherwise the next-shot composition target.
[Knowledge claim + visual proof] ...
[Motion cast] one core change plus 3–5 evidence elements; object, path and order for each.
[Cinematography + Subject + Action + Context + Style/ambiance] one camera move only; preserve the paper-collage material language.
[Timeline: hook → hero → settled endpoint] ...
[Layer duties + material continuity] foreground, midground and background responsibilities.
[Continuity] expressive-bridge or anchor-lock; preserve the declared anchors without requiring pixel-perfect matching.
[Stable ending] ...
[Do not] add text, logos, watermarks or unrelated subjects; do not alter locked identity, layout or materials.
```

## 拒绝处理

若创作者试验时产品拒绝请求，先原样记录完整 prompt、全部输入媒体、具体产品入口与完整拒绝信息。不规避安全规则，不提供改写暗号、拆词、入口切换或其他绕过方法。

仅可在知识点不变的前提下，提供一版更中性或动作更少的候选提示词；明确说明删减了哪些表现层动作，由用户决定重试。技能本身仍不得提交重试或调用任何视频模型。
