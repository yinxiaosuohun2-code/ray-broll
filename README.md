# Ray B-roll

一个面向科普口播的静帧分镜 Skill：从一句话主题出发，选择固定风格参考图，生成关键帧、分镜、图像提示词、动作母版，以及按需的视频提示词交接。

它只负责素材与提示词设计，不调用视频模型，不做配音、剪辑或成片发布。

## 当前版本

- 默认使用快速模式：快速简报 → 一次图片授权 → 出图展示 → 用户确认后轻量交接。
- 内置 11 个可扩展模板，每个模板都有固定竖版参考图；选用已有模板时跳过试验图。
- 新模板、混合风格或高身份连续性风险默认只生成 1 张试验图。
- 生成结果不自动重画；只记录不超过 3 条观察，由用户决定是否修改。
- 口播辅助与视频提示词适配均为按需产物；SD2/豆包使用同一套低歧义提示词交接规范。

## 安装

将本目录复制到 Codex 的 skills 目录：

```text
$CODEX_HOME/skills/ray-broll/
```

然后用 `$ray-broll` 调用。

## 目录

- `SKILL.md`：工作流与边界。
- `assets/style-gallery/`：11 个模板及固定参考图。
- `references/`：分镜、提示词、动作、口播与 QA 参考。
- `tests/`：快速流程、图库、运动、口播与边界测试。
- `evals/`：典型场景评测。

## 验证

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python -m pytest tests -q -p no:cacheprovider
python -X utf8 C:\Users\<user>\.codex\skills\.system\skill-creator\scripts\quick_validate.py .
```

## 来源与许可

本项目基于 [imraywang/rayskills](https://github.com/imraywang/rayskills) 的 `ray-broll` 改造而来。改动包括：输出优先的快速工作流、按需完整审计、11 模板固定参考图库、轻量 QA、按需口播和模型适配器交接。

遵循 CC BY-NC 4.0：须署名、标注改动，且不得用于商业用途。详见 [LICENSE](LICENSE)。
