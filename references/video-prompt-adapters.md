# Video prompt adapters

本规范只把已批准的模型无关 motion intent 转写为创作者可复制的提示词文件。它不路由请求、不调用视频模型，也不保证不同产品入口提供相同能力。

## 模型无关输入契约

### 从 motion-prompts.md 与 approved still 派生

每个镜头从 `motion-prompts.md` 与 approved still 派生以下视觉和动作输入：

- `frame role`：该帧在叙事中的职责。
- `knowledge claim`：本镜保持不变的知识主张。
- `visual proof`：运动需要保全或强化的视觉证据。
- `reference-image role`：参考图作为首帧、尾帧、身份锚点或构图锚点的职责。
- `hero event`：唯一的核心视觉事件。
- `layer duties`：前景、中景、背景分别承担的动作和证据职责。
- `camera`：机位、景别、方向、幅度及是否静止。
- `start/development/end state`：起始、发展和稳定结尾的可见状态。
- `identity/layout/material/text locks`：身份、比例、版面、材质、已有文字与品牌锁。

### 从 Gate0/brief 读取 creator choices

`duration` 与 `aspect` 共用三级语义：用户明确选择时标记 `explicit user choice`；未明确但 `brief.md` 已有 canvas、beat duration 等项目值时沿用并标记 `assumed project default`；两者都没有时标记 `unspecified—creator must choose in target entry`。不得发明通用平台默认。

- `duration`：按上述三级语义读取每镜或期望时长。
- `aspect`：按上述三级语义读取目标画幅。
- `audio choice`：用户明确选择声音职责时标记 `explicit responsibility`；否则标记 `silent-default`，即静音、无对白、无字幕、无模型生成文字。

这两类字段只属于 adapter 输入和输出提示词文件，不得写回 `storyboard.json`，也不得写回 `motion-prompts.md`；不得把它们解释成 production routing、provider 参数、API 调用或执行指令。

## Google / Veo adapter

采用 `Cinematography + Subject + Action + Context + Style/ambiance` 的自然语言组织方式，但以知识点和视觉证据为约束，而不是堆叠电影术语。每镜只保留一个核心叙事事件；相机、层级动作和氛围变化都必须服务于该事件。

由 `duration` 决定时间段分配，并按已选时长写成 2–3 个时间段：`hook` 建立首帧职责与可读焦点，`hero` 完成核心事件，`settled endpoint` 落到稳定尾帧。可以明确首帧/尾帧职责；没有相应入口能力时，只描述起始与结尾状态，不伪造参数。不假设各产品入口参数一致，应由创作者在实际入口中选择支持的时长、画幅和参考图方式。

输出提示词依次包含：画幅与时长、参考图职责、hero 事件、相机运动或静止、前/中/背景空间层职责、材质与配色连续性、稳定结尾和禁止项。禁止项至少锁定身份、布局、材质、既有文字与品牌，并禁止新文字、标志、水印和无关主体。

音频默认静音、无对白、无字幕、无模型生成文字；若用户明确选择声音职责则使用该选择，否则不增加语音、音乐、音效或屏幕文字。

创作者提示词骨架：

```text
[Aspect] explicit user choice: ...; else existing project value as assumed project default: ...; else unspecified—creator must choose in target entry.
[Duration] explicit user choice: ...; else existing project value as assumed project default: ...; else unspecified—creator must choose in target entry; use the value to allocate 2–3 periods.
[Audio responsibility] explicit responsibility: ...; otherwise silent-default: silent; no dialogue, no subtitles, no generated text.
[Reference-image role] ...
[Cinematography + Subject + Action + Context + Style/ambiance] ...
[Timeline: hook → hero → settled endpoint] ...
[Layer duties + material continuity] ...
[Stable ending] ...
[Do not] ...
```

## SD2/豆包共用 adapter

SD2/豆包共用一个低歧义中文交接文件；豆包不单独维护适配器，也没有独立第三套提示规范。同知识点在两份交接中保持语义一致但不逐字相同。

### 基础模式（独立可用）

当 aicg-video-director 不可发现时，仍生成 `video-prompts/sd2-doubao.md`。文件首行写：`enhancement: unavailable; baseline adapter used`。使用本文件的共用骨架，保持一个主动作单元、参考图职责、时间顺序动作、单一相机、材质配色、禁止项与稳定结尾。

### 增强模式（可选）

仅当 `aicg-video-director` 可发现时，才读取并应用其中的 `prompt-architecture.md`、适用的模型 adapter、`prompt-output-contract.md` 与 `continuity-checklist.md`。它只增强资产锁定、动作时序和连续性检查，不复制详细规范；文件首行写：`enhancement: aicg-video-director applied`。

职责优先级固定为：`approved still 的真实状态 → ray-broll 的知识与分镜约束 → 可选增强规则`。增强不得覆盖 approved still、知识主张、visual proof、已确认风格、画幅、时长或音频职责，也不得引入静帧中不存在的新事实。两种模式都不路由请求、不调用视频模型。

共用输出保持可移植：

- 每镜只写一个主动作单元，最多一个弱于主动作的环境事件；按已选时长决定是否使用起始、发展、结尾分段。
- 明确参考图负责首帧、身份、构图、材质或场景中的哪些项目，并先写主物与场景锁定。
- 以低歧义中文写时间顺序动作、单一相机运动或明确静止、材质与配色、禁止项和稳定结尾。
- 不强制使用 `@Image`、`@Video`、API 参数或平台专用命令；默认以自然语言表达参考职责。用户明确要求 Seedance 专用引用标记时，先确认目标入口，不写入默认共用文件。
- 音频建议不得覆盖 Gate0 creator choice；未明确时仍使用 silent-default。

如果 `aicg-video-director` 不可发现或无法读取，保留 approved still、`motion-prompts.md` 与 Google/Veo 交付，明确标记 `sd2-doubao.md` 因依赖缺失而未生成；不得静默退回本技能旧有的自制 SD2 规则。

在计划指定的七段核心结构前加三行输出条件 metadata，显式传递画幅、时长与音频职责。音频使用用户明确选择；没有选择时默认静音、无对白、无字幕、无模型生成文字。

创作者提示词骨架：

```text
[Enhancement] unavailable; baseline adapter used / aicg-video-director applied.
[Aspect] explicit user choice: ...; else existing project value as assumed project default: ...; else unspecified—creator must choose in target entry.
[Duration] explicit user choice: ...; else existing project value as assumed project default: ...; else unspecified—creator must choose in target entry.
[Audio responsibility] explicit responsibility: ...; otherwise silent-default: silent; no dialogue, no subtitles, no generated text.
[参考图职责] ...
[主物与场景锁定] ...
[时间顺序动作] 起始：...；发展：...；结尾：...
[相机] ...
[材质与配色] ...
[禁止项] ...
[稳定结尾] ...
```

## 拒绝处理

若创作者试验时产品拒绝请求，先原样记录完整 prompt、全部输入媒体、具体产品入口与完整拒绝信息。不规避安全规则，不提供改写暗号、拆词、入口切换或其他绕过方法。

仅可在知识点不变的前提下，提供一版更中性或动作单一的候选提示词；明确说明删减了哪些表现层动作，由用户决定重试。技能本身仍不得提交重试或调用任何视频模型。
