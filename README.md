# Ray B-roll

面向科普口播的静帧分镜 Skill：从一句话主题出发，选择固定风格参考图，生成关键帧、分镜、图像提示词、动作母版，以及按需的视频提示词交接。

它只负责素材与提示词设计：不调用视频模型，不做配音、剪辑、导出或发布成片。

## 适合什么

- 把一句观点、科普主题或口播文案变成可讨论的关键帧与分镜。
- 用 VOX 式视觉关系补强知识点，而不是堆砌无关素材。
- 在极简、历史百科、二次元纸片舞台、蓝晒机械图等固定模板之间快速选择。
- 图片确认后，仅交付你实际需要的 Google/Veo 或 SD2/豆包视频提示词；视频生成和剪辑由创作者自行完成。

## 安装与第一次调用

将本目录复制到 Codex 的 skills 目录：

```text
$CODEX_HOME/skills/ray-broll/
```

然后用 `$ray-broll` 调用，例如：

```text
$ray-broll 把“做科普动画不用再熬夜找素材”做成 5 个竖版关键帧。
```

## 运作流程

默认走快速模式：先交付可讨论结果，再由你决定是否修改。只有事实、安全、版权、缺失必需参考图和图片授权会阻塞流程。

1. **一句话主题**：压缩主张，确定推荐镜头数、画幅/时长、是否需要口播辅助，并标记已有项目值为假设。
2. **选择模板**：展示 2–3 张固定参考图。已有模板直接用作风格锚点并跳过试验图；新模板、混合风格或高身份连续性风险默认只生成 1 张试验图。
3. **一次图片授权**：说明 built-in `imagegen`、用途和最大生成数量；一次授权覆盖已声明范围。
4. **关键帧**：生成图片、复制到项目、立即展示，并只附不超过 3 条观察。可见结果不自动重画。
5. **提示词交接**：关键帧批准后输出动作母版，以及你选择的目标提示词文件；不会生成视频。

```text
一句话主题 → 选择模板 → 一次图片授权 → 关键帧 → 提示词交接
```

## 交付内容

| 类型 | 产物 | 何时生成 |
|---|---|---|
| 固定 | `storyboard.md` | 记录主题、主张、视觉证明、模板与逐镜计划。 |
| 固定 | `image-prompts.md` | 记录逐帧图像提示词、参考图与版本。 |
| 固定 | `frames/final/` | 保存批准的关键帧。 |
| 固定 | `motion-prompts.md` | 图片确认后生成，每镜一个主视觉事件与稳定终点。 |
| 按需 | `narration-guide.md` | 选择“配合口播文案：需要”时生成。 |
| 按需 | `video-prompts/<target>.md` | 只生成用户选择的 Google/Veo 或 SD2/豆包提示词。 |

## 视频提示词模式

所有模式都只写创作者可复制的提示词；没有任何一行会调用视频模型。

| 目标 | 输入 | 输出 | 行为 |
|---|---|---|---|
| Google / Veo | 批准静帧 + 动作母版 | `video-prompts/google-veo.md` | 使用内置自然语言适配器；不调用视频模型。 |
| SD2/豆包（基础） | 批准静帧 + 动作母版 | `video-prompts/sd2-doubao.md` | 单独安装本仓库即可使用；输出低歧义中文提示词，不调用视频模型。 |
| SD2/豆包（增强） | 基础输入 + 已安装的 `aicg-video-director` | `video-prompts/sd2-doubao.md` | 额外检查资产锁定、动作时序和连续性；不覆盖已批准画面或用户选择，也不调用视频模型。 |

SD2/豆包交接文件会标注当前模式：`enhancement: unavailable; baseline adapter used` 或 `enhancement: aicg-video-director applied`。

## 11 个固定模板

模板数量可以继续增加。下列每张图都是实际可用的固定风格锚点；调用时通常展示其中 2–3 张供你选择。

### 极简编辑拼贴 · editorial-minimal

![极简编辑拼贴](assets/style-gallery/editorial-minimal.png)

适合：观点、策略、产品思考与简洁科普。选择它：需要一个明确主物与留白时。构图：`asymmetric-single-hero`；色彩：`warm-cream_charcoal_one-accent`；材料：`matte-cardstock_crisp-cut_restrained-halftone`；空间：`flat-shallow`。

### 历史百科拼贴 · encyclopedia-history

![历史百科拼贴](assets/style-gallery/encyclopedia-history.png)

适合：时间线、起源、历史背景与事实科普。选择它：需要把多个史料、地图或物件组织成一页知识档案时。构图：`chronological-artifact-grid`；色彩：`parchment_ink_faded-indigo_oxide-red`；材料：`aged-book-paper_archival-diagram_worn-print`；空间：`flat-layered`。

### 档案剪报拼贴 · archive-newsprint

![档案剪报拼贴](assets/style-gallery/archive-newsprint.png)

适合：新闻分析、公共事件、调查与媒体史。选择它：需要强调证据碎片汇聚到一个核心问题时。构图：`clipping-cluster-to-anchor`；色彩：`paper-beige_soot-black_dark-red`；材料：`newsprint_torn-columns_tape-marks`；空间：`shallow-overlap`。

### 贴纸手账拼贴 · sticker-scrapbook

![贴纸手账拼贴](assets/style-gallery/sticker-scrapbook.png)

适合：生活方式、消费故事、轻松列表与年轻化对比。选择它：需要更亲切、轻松和可玩时。构图：`grouped-sticker-islands`；色彩：`cream_three-to-four-cheerful-colors`；材料：`die-cut-sticker_washi_marker_notebook`；空间：`shallow-stacked`。

### 图解海报 · diagram-poster

![图解海报](assets/style-gallery/diagram-poster.png)

适合：系统、比较、流程与教育概念。选择它：一个关系需要被快速读懂、少量元素需要严格分层时。构图：`single-relation-strict-hierarchy`；色彩：`pale-gray_charcoal_two-signal-colors`；材料：`uncoated-paper_geometric-cutouts_rules`；空间：`flat`。

### 水墨纸拼贴 · ink-collage

![水墨纸拼贴](assets/style-gallery/ink-collage.png)

适合：文化、哲学、诗意、传统与反思主题。选择它：画面需要呼吸感、留白和东方材料感时。构图：`breathing-space-brush-cluster`；色彩：`rice-white_ink-black_muted-stone_vermilion`；材料：`rice-paper_ink-wash_woodblock_deckled-edge`；空间：`flat-atmospheric`。

### 强构成主义拼贴 · bold-constructive

![强构成主义拼贴](assets/style-gallery/bold-constructive.png)

适合：强观点、公共议题、宣言式表达与活力列表。选择它：需要斜向力量、鲜明对比和更高视觉冲击时。构图：`forceful-diagonal-four-panel`；色彩：`black_cream_red_optional-blue-yellow`；材料：`screenprint_hard-paper-cut_coarse-halftone`；空间：`flat-graphic`。

### 动漫纸片舞台 · anime-paper-stage

![动漫纸片舞台](assets/style-gallery/anime-paper-stage.png)

适合：角色主导科普、情绪隐喻与易懂教育故事。选择它：需要原创主持人或角色引导理解时。构图：`far-mid-foreground-theatre`；色彩：`limited-story-palette_character-accents`；材料：`fibrous-paper-doll_soft-cut_contact-shadow`；空间：`three-layer-2d-stage`。

### 蓝晒机械图 · cyanotype-blueprint

![蓝晒机械图](assets/style-gallery/cyanotype-blueprint.png)

适合：技术原理、系统拆解、并行职责与机械路由。选择它：要解释内部结构、步骤或机制时。构图：`offset-technical-cutaway`；色彩：`navy_cyan_white_steel-blue`；材料：`blueprint-paper_translucent-mechanical-layers`；空间：`flat-to-shallow`。

### 孔版印刷试验台 · risograph-proof-lab

![孔版印刷试验台](assets/style-gallery/risograph-proof-lab.png)

适合：方案比较、试验图确认与视觉属性锁定。选择它：需要把多个选项并列比较、强调实验过程时。构图：`sample-comparison-desk`；色彩：`cream_coral_purple-blue_orange-accent`；材料：`risograph-grain_registration-texture_handmade-paper`；空间：`shallow-tabletop`。

### 纸艺工程微缩舞台 · paper-engineering-diorama

![纸艺工程微缩舞台](assets/style-gallery/paper-engineering-diorama.png)

适合：空间关系、动作规划、交付流程与 2.5D 重点镜头。选择它：需要明显前后层级和实体纸艺结构时。构图：`side-three-quarter-staged-depth`；色彩：`kraft_mint_mustard_ivory`；材料：`corrugated-edge_visible-slot_paper-bridge`；空间：`explicit-2.5d`。

## 验证

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python -m pytest tests -q -p no:cacheprovider
python -X utf8 C:\Users\<user>\.codex\skills\.system\skill-creator\scripts\quick_validate.py .
```

## 来源与许可

本项目基于 [imraywang/rayskills](https://github.com/imraywang/rayskills) 的 `ray-broll` 改造而来。改动包括：输出优先的快速工作流、按需完整审计、11 模板固定参考图库、轻量 QA、按需口播和可独立运行的视频提示词交接。

遵循 CC BY-NC 4.0：须署名、标注改动，且不得用于商业用途。详见 [LICENSE](LICENSE)。
