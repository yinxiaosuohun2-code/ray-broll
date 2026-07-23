# Prompt recipes

## Built-in imagegen workflow

Use the built-in `imagegen` tool by default. No API key or environment setup is needed, and never use a CLI/API fallback unless the user explicitly asks. Codex first saves generated sources under `$CODEX_HOME/generated_images/...`; copy the selected asset into the project package rather than treating the default source path as a deliverable.

- After an approved style trial, copy its selected source to `frames/style-tests/` and record both the source path and project path.
- Before final frames, inspect the selected style anchor with `view_image` and use it as a visible reference image for the final `imagegen` generation.
- Copy each selected final source to `frames/final/<id>-vNN.png`; retain the versioned source-to-project mapping in `qa-final.md`.
- A style anchor guides material, palette, silhouette, cut-edge treatment, and composition language. It is a reference image, not an edit target.

## Six-block image prompt

Write every still-image prompt in these six blocks, in this order:

1. **Intent:** the frame's one claim and emotional read.
2. **Hero and action:** the main object, figure, or visual metaphor and its static state.
3. **Composition:** focal placement, hierarchy, negative space, and far/mid/foreground where needed.
4. **Style and material:** selected template, palette, paper/ink/cut-edge qualities, and continuity anchor.
5. **Constraints:** no readable generated text, no logos, no watermarks, no UI, and no glossy 3D drift.
6. **Output:** canvas/aspect, clean cut-out separations, and room reserved for any deterministic overlay.

For final frames add: `Input image role: approved style anchor; use as a style and continuity reference only, not as an edit target.`

Example skeleton:

```text
[Intent] ...
[Hero and action] ...
[Composition] ...
[Style and material] ...
[Constraints] ...
[Output] ...
[Input image role] approved style anchor; style and continuity reference only, not an edit target.
```

## Image text policy

The image prompt treats text as texture only; never request legible words, headlines, labels, dates, citations, or logos from the model. The **overlay default** is no overlay. When a required term cannot be communicated visually, add it later through `overlay-guide.md` as deterministic typography.

An optional **deterministic short title** may be supplied for a hook or final payoff: 2–5 words, exact spelling, rendered outside the image model, and positioned in reserved negative space.

## Motion handoff

Motion is downstream from an approved still and never changes the frame's identity. The **reference as the only base** is the approved final image; do not mix unrelated images, style references, or character sources.

为每个镜头写一份模型无关的 motion plan，固定使用以下 7 个字段：

1. **知识点 / 视觉论证目标：** 写清本镜要解释的知识点，以及运动需要证明、澄清或强调什么。
2. **主视觉事件：** 用一句话说明 hero event 如何补强知识点；每镜只设一个主要事件。
3. **前景 / 中景 / 背景职责：** 分别说明哪些层承载遮挡、主要证据与环境语境，并点名可移动 cut-outs；所有层级动作必须从属于主视觉事件，不得另设主要事件。
4. **相机路径 / 景别变化：** 允许无相机运动；此时明确写零幅度、景别不变。需要移动时说明方向、幅度、起止景别与阅读顺序；相机动作必须从属于主视觉事件，不得成为额外主事件。
5. **起始状态 / 发展状态 / 稳定结尾：** 描述运动前、运动中与落点；结尾必须回到可读且稳定的构图。
6. **不可变身份 / 构图 / 材质 / 文字 / 品牌锁：** 锁定主体身份与比例、版面层级、纸张材质、既有文字和品牌元素；禁止生成新文字或标志。
7. **family / intensity：** 从 motion family library 选择一个主要 family，并标记 low、medium 或 high intensity；最多再指定一个次要环境动作。

旧的“一相机方向 + 一场景事件”上限不再是通用模板，只保留为 `evidence-hold 稳定档`：适合定义、证据和角色讲解等需要低风险稳定性的镜头。其他 family 仍须只有一个主视觉事件，但相机、分层与状态变化应按视觉论证目标完整描述。

Never invokes video. This is a frame-to-motion handoff note only, not a model request, route, duration, or assembly command.

模型无关 motion plan 获批后，只按需读取 `video-prompt-adapters.md`：从同一份 motion intent 与 approved still 派生视觉动作输入，并从 Gate0/brief 读取 `duration`、`aspect`、`audio choice` 三项 creator choices，分别适配为 `video-prompts/google-veo.md` 与 `video-prompts/sd2-doubao.md`。此处不复制 provider 规范，也不把 adapter 字段写回 motion plan 或 `storyboard.json`。
