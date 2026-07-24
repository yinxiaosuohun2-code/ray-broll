# Storyboard manifest

快速模式使用一个 `storyboard.md` 承载项目选择和逐镜计划。动态镜头不是“静帧加动效”，而是由首帧、尾帧和资产状态定义的可读状态转换。

## 快速项目结构

```text
project/
├── storyboard.md
├── image-prompts.md
├── motion-prompts.md             # 图片确认后创建
├── animation-asset-plan.md       # 需要动态镜头时创建
├── narration-guide.md            # 用户选择口播辅助时创建
├── overlay-guide.md              # 用户选择画面外叠字时创建
├── split-composite-guide.md      # 用户选择拆分合成时创建
├── video-prompts/<target>.md     # 只创建用户选择的 Google 目标
└── frames/
    ├── style-tests/              # 仅新/混合/高连续性风格实际试验时创建
    ├── start/                    # 动态镜头的批准首帧
    ├── end/                      # 动态镜头的批准尾帧
    └── final/
```

## `storyboard.md` 必需内容

开头记录主题、受众、画幅/时长、口播选择、叠字选择、事实边界、选定模板、固定参考图和本次图片授权上限。每镜使用这些字段：

| 字段 | 含义 |
|---|---|
| `id` | 稳定镜头编号。 |
| `narration` | 可选；用户选择口播辅助时填写。 |
| `claim` | 本镜唯一主张。 |
| `visual_proof` | 画面如何直接证明主张。 |
| `template` | 使用的模板 slug。 |
| `approved_still` | 批准静帧项目路径或 `pending`。 |
| `start_frame` | 首帧项目路径或 `pending`。 |
| `end_frame` | 尾帧项目路径或 `pending`。 |
| `motion_cast` | 一个核心变化及 3–5 个证据元素的职责、路径和顺序。 |
| `asset_state` | 前景 / 中景 / 背景资产的起点、终点和锁定级别。 |
| `continuity` | `expressive-bridge` 或 `anchor-lock`。 |
| `family` | 主动作族；相邻镜头不重复。 |
| `intensity` | `strict-explainer`、`expressive-collage` 或 `pseudo-3d-impact`。 |
| `stable_end` | 动作结束后应保持的可读构图。 |

`image-prompts.md` 记录逐帧提示词、参考图角色（风格、身份或编辑目标）、源路径、项目副本和版本。`animation-asset-plan.md` 记录可动资产、层级、起止状态、路径与锚点。`motion-prompts.md` 只写模型无关动作母版。视频厂商语法只能进入用户选择的 `video-prompts/<target>.md`。

## 完整模式扩展

仅在实际风险需要时增加：来源与不确定性、`visual_question`、资产预算、图层职责、连续性锚点、相邻差异和逐项 QA 证据。`overlay-guide.md` 已在用户选择画面外叠字时作为快速模式条件产物；完整模式可追加更细的叠字方案。`split-composite-guide.md` 只在批准关键帧存在独立运动区、且用户选择拆分合成时创建；不要把它们变成快速模式必交项。

## 资产与状态

- built-in `imagegen` 的源文件位于 `$CODEX_HOME/generated_images/...`；批准前将选中图片复制到 `frames/final/<id>-vNN.png`。
- 动态镜头将同一项目中的批准版本分别登记到 `frames/start/` 与 `frames/end/`；首尾帧共享主舞台、核心资产、画幅和主要材质。
- 固定模板图或角色图作为参考输入时，明确标记其角色，不把参考图当作待编辑目标。
- 可用状态：`planned`、`style-test`、`approved`、`failed-qa`、`final`。
- 不在 storyboard 中保存 provider、API、route、音频执行或视频生成字段。
