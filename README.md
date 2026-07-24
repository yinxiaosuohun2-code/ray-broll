# Ray B-roll

面向科普口播的静帧动画设计 Skill。输入一句话主题后，它协助选择视觉模板、生成关键帧、分镜、图像提示词、首尾帧规格和可复制的视频提示词。

它只负责素材与提示词设计：**不调用视频模型，不做配音、剪辑、导出或发布成片。**

## 适合什么

- 把一句观点、科普主题或口播文案，变成可讨论的关键帧与分镜。
- 用 VOX 式视觉关系解释知识点，而不是堆砌无关素材。
- 在编辑证据、历史地图、档案调查、贴纸世界、动漫纸片舞台、机制剖面和纸艺微缩等模板中快速选择。
- 先以试验图或批准关键帧确认风格，再交付创作者可自行使用的视频提示词。

## 安装与第一次调用

将本目录复制到 Codex 的 skills 目录：

```text
$CODEX_HOME/skills/ray-broll/
```

然后用 `$ray-broll` 调用，例如：

```text
$ray-broll 把“做科普动画不用再熬夜找素材”做成 5 个竖版关键帧。
```

## 工作流

默认走轻量、结果优先的流程：先给出可讨论结果，问题以风险提示呈现，由创作者决定是否修改；不会后台反复自纠或自动重绘。

```text
一句话主题
  → 选择 2–3 个模板
  → 选择是否需要口播、画面外叠字，并确认一次图片授权
  → 生成并展示关键帧
  → 用户决定是否修改
  → 若关键帧出现独立运动区，由用户决定单条画面 / 拆分合成 / 仅静帧说明
  → 交付分镜、首尾帧、动作母版与目标视频提示词
```

只有事实、安全、版权、缺失必需参考图和图片授权可以阻塞流程。每轮最多报告 3 条非阻塞风险：素材密度、首尾锚点或运动可读性。

## Google 视频提示词配置

Ray B-roll 只维护 Google 模型提示词配置；它不会提交生成请求。

| 目标配置 | 适用方式 | 交付内容 |
| --- | --- | --- |
| Gemini Omni Flash | 单条 **10 秒**连续事件；允许 2–3 个具有因果关系的阶段，不拆成两个 5 秒片段。 | `video-prompts/gemini-omni-flash.md`，含首尾帧角色、动效演员表、时间段与稳定尾帧。 |
| Veo 图生视频 | 按 **8 秒**图生规格规划一个核心事件。 | `video-prompts/veo.md`，按实际入口能力使用首帧与尾帧。 |

提示词默认静音：无对白、无字幕、无模型生成文字。实际入口是否支持尾帧或多图参考，以其界面能力为准；尾帧始终作为视觉目标与下一镜构图锚点。

## 交付内容

| 类型 | 产物 | 说明 |
| --- | --- | --- |
| 固定 | `storyboard.md` | 主题、知识主张、视觉证明、模板与逐镜计划。 |
| 固定 | `image-prompts.md` | 逐帧图像提示词、参考图与版本。 |
| 固定 | `frames/` | 批准的首帧、尾帧与关键帧。 |
| 固定 | `motion-prompts.md` | 每镜一个主事件、动效演员表、资产状态和稳定终点。 |
| 按需 | `narration-guide.md` | 用户选择“配合口播文案”时生成。 |
| 按需 | `overlay-guide.md` | 用户选择“画面外叠字”时生成；协调口播、短叠字与画面关系。叠字不写入图像提示词，也不是字幕或时间线。 |
| 按需 | `split-composite-guide.md` | 仅在关键帧有独立运动区且用户选择拆分合成时生成；说明半画幅留白、分界锚点与合成顺序。 |
| 按需 | `video-prompts/<target>.md` | 用户选择的 Google 模型配置提示词。 |

## 两项可选工作流能力

### 画面外叠字

快速简报提供 `画面外叠字：需要 / 跳过`。选择“需要”后，Skill 交付 [`overlay-guide.md`](references/overlay-guide.md)，把口播、短叠字和画面可见关系拆开协调：口播解释关系，短叠字钉住关键词，画面证明对象与变化。

叠字由创作者在后续工具中自行放置；不会写进图像提示词，不要求模型生成文字，也不生成字幕、配音或时间线。

### 独立运动区与拆分合成

当批准关键帧出现上下、左右等彼此独立的运动系统时，Skill 只报告 `motion-risk`，不擅自做成本或技术决定。创作者自行选择：

1. 保持一条完整画面；
2. 生成带半画幅纯色／干净留白的独立素材，再后期合成；
3. 仅交付静帧与动作说明。

只有选择第 2 项，才交付 [`split-composite-guide.md`](references/split-composite-guide.md)。Skill 不会自动拆分、增加视频生成次数或执行后期合成。

## 模板图库 v3

下列图像是调用时展示的固定风格锚点。10 个模板默认可选；“孔版印刷试验台”仅保留为内部实验参考，不向用户推荐。每张图都规定了构图拓扑、材料、空间深度和运动语法，而不只是换一种配色。

### 1. 编辑证据定格 · editorial-evidence-hold

![编辑证据定格](assets/style-gallery/editorial-minimal.png?v=3)

适合定义、结论、引用与 CTA：一个主物、少量证据卡、稳定落点。避免用于复杂流程或时间流逝。

### 2. 历史路径地图 · historical-route-atlas

![历史路径地图](assets/style-gallery/encyclopedia-history.png?v=3)

适合历史、迁移、起源和时间线：羊皮纸地图、路线节点与年代物件沿路径汇入。

### 3. 档案新闻拼贴 · archive-newsroom-collage

![档案新闻拼贴](assets/style-gallery/archive-newsprint.png?v=3)

适合新闻、调查、媒体史和证据链：剪报、照片、证据卡和胶带向一个核心锚点收束。

### 4. 贴纸路径世界 · sticker-route-world

![贴纸路径世界](assets/style-gallery/sticker-scrapbook.png?v=3)

适合生活方式、消费故事、轻松科普和群像增长：分组贴纸沿路线逐步形成场景。

### 5. 数据形成拼贴 · data-formation-collage

![数据形成拼贴](assets/style-gallery/diagram-poster.png?v=3)

适合数量、比例、趋势和系统关系：代表单位、节点与连线形成可读结构，而不是仪表盘。

### 6. 水墨纸上旅程 · ink-paper-journey

![水墨纸上旅程](assets/style-gallery/ink-collage.png?v=3)

适合文化、哲思、诗意叙事和传统主题：宣纸、折页山水、木刻颗粒与克制留白。

### 7. 构成主义冲击 · constructivist-impact

![构成主义冲击](assets/style-gallery/bold-constructive.png?v=3)

适合钩子、强观点和段落转场：强对角纸片、粗网点和单方向冲击。

### 8. 动漫纸片舞台 · anime-paper-stage

![动漫纸片舞台](assets/style-gallery/anime-paper-stage.png?v=3)

适合角色主持、角色科普和情绪隐喻：远、中、近三层纸偶舞台，角色负责桥接，道具负责解释。

### 9. 机制剖面纸拼贴 · mechanism-cutaway

![机制剖面纸拼贴](assets/style-gallery/cyanotype-blueprint.png?v=3)

适合技术、产品、流程和系统拆解：偏侧剖面、透明纸层与单一方向流动。

### 10. 纸艺工程微缩舞台 · paper-engineering-diorama

![纸艺工程微缩舞台](assets/style-gallery/paper-engineering-diorama.png?v=3)

适合空间关系、规模和 2.5D 重点镜头：插槽、瓦楞边、纸桥、前后遮挡和明确投影。

### 11. 孔版印刷试验台 · risograph-proof-lab（停用）

![孔版印刷试验台](assets/style-gallery/risograph-proof-lab.png?v=3)

仅保留为内部风格样张比较，不作为最终故事镜头的默认视觉语言。

## 验证

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python -m pytest tests -q -p no:cacheprovider
```

## 来源与许可

本项目基于 [imraywang/rayskills](https://github.com/imraywang/rayskills) 的 `ray-broll` 改造而来。改动包括：结果优先的工作流、Google-only 视频提示词配置、首尾帧与资产状态契约、11 张固定模板图库、轻量 QA、按需口播、画面外叠字与用户决策的拆分合成辅助。

遵循 CC BY-NC 4.0：须署名、标注改动，且不得用于商业用途。详见 [LICENSE](LICENSE)。
