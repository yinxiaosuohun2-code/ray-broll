---
name: ray-broll
description: Use when 用户需要设计纸拼贴科普关键帧、VOX式视觉分镜、地图式时间流逝、动漫纸片舞台，或从批准静帧交付 Google 图生视频的首尾帧与动作提示词。
---

# Ray Storyboard Director

结果优先：先交付可讨论的图片和视觉状态，再让用户决定是否修改；不把审美判断变成内部自我修正循环。

## 边界

- 只做视觉设计、关键帧、分镜、图像提示、可选口播辅助、首尾帧规格与 Google 视频提示词交接。
- 不得生成、渲染、拼接、剪辑视频或音频；不得配音、配乐、导出或发布成片；不得调用任何视频模型。
- 不得输出非 Google 的视频适配器、模型依赖或降级路径。
- 用户需要精确可编辑图层、遮罩或时间线时，转交分层工具。
- 项目图片必须从 `$CODEX_HOME/generated_images/...` 复制到项目目录；不得只引用默认生成目录。

## 运行模式

### 快速模式（默认）

适用于宣传口播、一般科普、创意观点、已有模板，以及用户提供的产品或流程说明。执行一次简报、一次有数量上限的图片授权、一次结果展示；图片确认后再做轻量交接。

### 完整模式（按需）

仅在用户明确要求严谨审计、外部事实尚未确认、团队需要可追溯交接，或项目存在复杂连续性风险时启用。可额外交付 `facts.md`、`style-bible.md`、`visual-reference-notes.md`、`overlay-guide.md`、`qa-semantic.md`、`qa-style.md`、`qa-final.md`；仍不得自动重画或越界执行视频。

## 快速流程

1. **快速简报：** 一条消息说明主题主张、推荐镜头数量、画幅/时长、Google 模型配置、是否需要口播（`配合口播文案：需要 / 跳过`）、`画面外叠字：需要 / 跳过`、推荐模板和最大图片生成数量。已有项目值可直接沿用并标为假设；未指定模型时不得混用模型时长规则：需要单条 10 秒连续图生视频时推荐 `Gemini Omni Flash`，用户选 `Veo` 时按其 8 秒图生规格规划。只有事实、安全、版权、缺失必需参考图和授权问题可以阻塞。
2. **参考图选风格：** 读取 `assets/style-gallery/index.json`，从启用项中推荐并展示 2–3 张参考图。模板数量不设上限。已有模板使用其默认参考图并跳过试验图；新模板、混合风格或高身份连续性风险默认只生成 1 张试验图。
3. **一次图片授权：** 生成前披露 built-in `imagegen`、当前模型、用途和最大生成数量。内置工具不需要 API key 或额外环境配置。授权覆盖本次声明范围；超过数量或改变用途必须重新询问。不再分别设置试验授权和最终授权。
4. **生成并立即展示：** 默认使用 built-in `imagegen`；参考图必须说明是风格/身份锚点还是编辑目标。将结果复制到项目并立即展示，只附不超过 3 条观察。可见结果即使不理想也不得自动重画、扩写规格或开启内部复核循环。
5. **轻量交接：** 用户确认图片后，先写首帧 / 尾帧与资产状态，再生成模型无关动作母版；只生成用户选择的 Google 视频提示词。交付后停止，不调用模型试跑。

## 默认固定产物

- `storyboard.md`：合并简报、事实边界、知识关系、风格与逐镜字段。
- `image-prompts.md`：逐帧提示词、参考图和生成状态索引。
- `frames/final/`：批准静帧；只有实际生成试验图时才创建 `frames/style-tests/`。
- `motion-prompts.md`：图片确认后创建，逐镜记录核心变化、动效演员表、首尾状态和稳定终点。

## 条件产物

- 简报提供 `配合口播文案：需要 / 跳过`；用户选择需要时创建 `narration-guide.md`，否则不主动编写口播。
- 简报提供 `画面外叠字：需要 / 跳过`；用户选择需要时创建 `overlay-guide.md`，协调口播、短叠字和可见关系。叠字不写入图像提示词，不要求模型生成文字；它是由创作者在后续工具中叠加的可编辑说明。
- 在 Google 入口范围内，只生成用户选择的 `video-prompts/<target>.md`，并按 `references/video-prompt-adapters.md` 输出。若入口不支持尾帧，仍交付尾帧作为视觉目标与下一镜构图锚点；不得伪造参数。
- 需要动态镜头时创建 `frames/start/`、`frames/end/` 与 `animation-asset-plan.md`；它们是交接素材，不代表技能执行视频。
- 完整模式才默认创建独立事实、视觉研究、风格圣经、叠字与 QA 文件。

## 内容与动作规则

- 每镜只证明一个紧密主张；画面关系必须补强口播，而不是堆砌相关素材。快速字段见 `references/storyboard-manifest.md`。
- 若批准关键帧显示两个或更多**独立运动区**，先报告 `motion-risk`：不同区域是否需要各自稳定的资产、首尾状态或运动节奏。只在关键帧确认后由用户选择保持单条完整画面、交付拆分合成指南，或仅交付静帧说明；不得自动拆分，不得自动生成额外视频。
- 历史、技术或数据内容只有在画面主张依赖未确认外部事实时才研究；用户自有流程和宣传创意直接标记为用户提供。
- 图像提示按 `references/prompt-recipes.md`；不要求模型生成可读文字、品牌、真实软件 UI 或水印。
- 动作按 `references/motion-patterns.md`：默认 `expressive-collage`，一个知识事件可由 3–5 个证据元素协同完成；每镜仍只保留一个主相机运动，相邻镜头不重复 motion family。
- 首尾帧共享主舞台、核心资产与视觉方向；默认使用 `expressive-bridge`，只有确有识别风险的镜头才使用 `anchor-lock`。两者都不要求像素级匹配。

## 停止与修复

- 工具未产出或文件损坏属于 operational failure，最多自动重试 1 次。
- 审美偏好、隐喻直观度、构图选择和轻微风格漂移属于建议项：立即展示并让用户决定，不得自动重画。
- 最多报告 3 条非阻塞风险：`density-risk`、`anchor-risk` 或 `motion-risk`；风险提示不触发追加研究、重画、视频试跑或内部复核。
- 用户指定修改后只改一个确认维度、失败帧或对应 Google 提示词；保留旧版并使用 `v02`、`v03`。
- 快速模式只执行 `references/qa-rubric.md` 的五项内部检查，不输出长 QA 报告。

## 按需参考

- 风格选择与模板图库：`references/style-templates.md`、`assets/style-gallery/index.json`
- 分镜字段：`references/storyboard-manifest.md`
- 图像与动作提示：`references/prompt-recipes.md`、`references/motion-patterns.md`
- 知识关系与按需视觉研究：`references/knowledge-visual-grammar.md`
- 口播辅助：`references/narration-guide.md`
- 口播—叠字—画面协同：`references/overlay-guide.md`
- 可选拆分合成：`references/split-composite-guide.md`
- Google 视频提示词适配：`references/video-prompt-adapters.md`
- 快速检查或完整审计：`references/qa-rubric.md`
- 历史事实优先使用用户确认来源；没有可信来源时停止事实性画面扩展。
