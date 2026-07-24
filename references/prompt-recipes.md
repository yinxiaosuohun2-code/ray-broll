# Prompt recipes

## Built-in imagegen workflow

Use the built-in `imagegen` tool by default. No API key or environment setup is needed, and never use a CLI/API fallback unless the user explicitly asks. Codex first saves generated sources under `$CODEX_HOME/generated_images/...`; copy the selected asset into the project package rather than treating the default source path as a deliverable.

- After an approved style trial, copy its selected source to `frames/style-tests/` and record both the source path and project path.
- Before final frames, inspect the selected style anchor with `view_image` and use it as a visible reference image for the final `imagegen` generation.
- Copy each selected final source to `frames/final/<id>-vNN.png`; retain the versioned source-to-project mapping in `qa-final.md`.
- A style anchor guides material, palette, silhouette, cut-edge treatment, and composition language. It is a reference image, not an edit target.

## Motion-ready image prompt

为需要动画的画面写成成对关键帧。首帧建立世界和可动资产；尾帧在同一世界内呈现完成状态。两张图保持画幅、主舞台、核心主体、主要材质与镜头坐标，只改变已经登记的资产状态。

每个首帧 / 尾帧图像提示按以下七块组织：

1. **Intent：** 本帧的知识主张、情绪读感和在状态转换中的职责。
2. **Core assets：** 主舞台、核心主体和 3–5 个有清楚边缘的证据元素；严格档可缩为 1–2 个。
3. **Composition：** 焦点、阅读路径、前景 / 中景 / 背景层级、遮挡、负空间与资产的进出方向。
4. **State：** 明确这是首帧或尾帧；写出哪些资产待命、进入、聚集、展开、离场或稳定落位。
5. **Style and material：** 选定模板、配色、纸张、油墨、切边、接触影与伪 3D 深度线索。
6. **Constraints：** 不生成可读文字、标志、水印、真实 UI、光亮 3D 或未登记的新主体。
7. **Output：** 画幅、清楚的 cut-out 分离、稳定标题留白，以及输入参考图的角色。

首帧示例附加：`State role: start frame; preserve open space for the listed asset entrances.`

尾帧示例附加：`State role: end frame; preserve the same stage, anchors and camera coordinate; only complete the registered asset changes.`

## Image text policy

图像提示把文字视为纹理；不要求模型生成可读词、标题、标签、日期、引文或标志。默认不叠字。确有必要时，之后在 `overlay-guide.md` 用确定性排版补充简短标题。

## Motion handoff

Motion is downstream from approved start/end frames and never changes the frame's identity. 首帧是主要构图与资产锚点；尾帧是过程目标和下一镜构图来源。不要混用无关的风格图、角色图或资产来源。

为每个镜头写一份模型无关的 motion plan，固定使用以下 7 个字段：

1. **知识点 / 视觉论证目标：** 写清本镜要解释的知识点，以及运动需要证明、澄清或强调什么。
2. **核心变化 / 动效演员表：** 一个知识事件，列出核心变化及 3–5 个证据元素的对象、动作、方向和先后；`strict-explainer` 可缩为 1–2 个。
3. **前景 / 中景 / 背景职责：** 写出前景遮挡、中景主要证据、背景空间语境，并引用资产状态表说明各层的证据职责。
4. **相机路径 / 景别变化：** 只写一个主相机运动；说明方向、幅度、景别与阅读顺序。无相机运动时明确固定机位。
5. **首帧 / 过程 / 尾帧：** 描述首帧的待命状态、过程中的变化顺序和尾帧的稳定构图；尾帧必须可承接下一镜。
6. **连续性等级 / 不可变锚点：** 选择 `expressive-bridge` 或 `anchor-lock`；锁住主舞台、核心资产、主体身份、材质与关键版面，不要求像素级匹配。
7. **family / intensity：** 选择 motion family 与 `strict-explainer`、`expressive-collage` 或 `pseudo-3d-impact`；默认 `expressive-collage`。

`expressive-collage` 允许一个知识事件由多个证据元素协同完成。不要把锅、路线、人群、卡片、节点或机制组件的各自动作误写成多个镜头事件；也不要让纸屑、光影或粒子代替视觉论证。

Never invokes video. This is a frame-to-motion handoff note only, not a model request, route, duration, or assembly command.

模型无关 motion plan 获批后，只按需读取 `video-prompt-adapters.md`：从同一份 motion intent、首帧、尾帧与资产状态表派生 Google 提示词，并从 Gate0/brief 读取 `duration`、`aspect`、`audio choice` 三项 creator choices。此处不复制 provider 规范，也不把 adapter 字段写回 motion plan 或 `storyboard.json`。
