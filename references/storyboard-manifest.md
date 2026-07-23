# Storyboard manifest

快速模式使用一个 `storyboard.md` 承载项目选择和逐镜计划，避免把同一信息拆成多份文件。

## 快速项目结构

```text
project/
├── storyboard.md
├── image-prompts.md
├── motion-prompts.md          # 图片确认后创建
├── narration-guide.md         # 用户选择口播辅助时创建
├── video-prompts/<target>.md  # 只创建用户选择的目标
└── frames/
    ├── style-tests/           # 仅新/混合/高连续性风格实际试验时创建
    └── final/
```

## `storyboard.md` 必需内容

开头记录主题、受众、画幅/时长、口播选择、事实边界、选定模板、固定参考图和本次图片授权上限。每镜只需这些字段：

| 字段 | 含义 |
|---|---|
| `id` | 稳定镜头编号。 |
| `narration` | 可选；用户选择口播辅助时填写。 |
| `claim` | 本镜唯一主张。 |
| `visual_proof` | 画面如何直接证明主张。 |
| `template` | 使用的模板 slug。 |
| `approved_still` | 批准静帧项目路径或 `pending`。 |
| `hero_event` | 一个主视觉事件。 |
| `family` | 主动作族；相邻镜头不重复。 |
| `intensity` | `low`、`medium` 或 `high`。 |
| `stable_end` | 动作结束后应保持的可读构图。 |

`image-prompts.md` 记录逐帧提示词、参考图角色（风格、身份或编辑目标）、源路径、项目副本和版本。`motion-prompts.md` 只写模型无关动作母版。视频厂商语法只能进入用户选择的 `video-prompts/<target>.md`。

## 完整模式扩展

仅在实际风险需要时增加：来源与不确定性、`visual_question`、资产预算、图层职责、连续性锚点、相邻差异、叠字方案和逐项 QA 证据。可按需要创建 `facts.md`、`style-bible.md`、`visual-reference-notes.md`、`overlay-guide.md` 或 QA 文件；不要把它们变成快速模式必交项。

## 资产与状态

- built-in `imagegen` 的源文件位于 `$CODEX_HOME/generated_images/...`；批准前将选中图片复制到 `frames/final/<id>-vNN.png`。
- 固定模板图或角色图作为参考输入时，明确标记其角色，不把参考图当作待编辑目标。
- 可用状态：`planned`、`style-test`、`approved`、`failed-qa`、`final`。
- 不在 storyboard 中保存 provider、API、route、音频执行或视频生成字段。
