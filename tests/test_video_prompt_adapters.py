from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
ADAPTERS = ROOT / "references" / "video-prompt-adapters.md"
RECIPES = ROOT / "references" / "prompt-recipes.md"
SKILL = ROOT / "SKILL.md"


def section(content: str, heading: str) -> str:
    marker = f"## {heading}"
    assert marker in content, f"missing section: {marker}"
    body = content.split(marker, 1)[1]
    return body.split("\n## ", 1)[0]


def subsection(content: str, heading: str) -> str:
    marker = f"### {heading}"
    assert marker in content, f"missing subsection: {marker}"
    body = content.split(marker, 1)[1]
    return body.split("\n### ", 1)[0].split("\n## ", 1)[0]


def prompt_skeleton(adapter_section: str) -> str:
    assert "```text" in adapter_section
    return adapter_section.split("```text", 1)[1].split("```", 1)[0]


def assert_output_metadata(skeleton: str) -> None:
    for field in ("[Aspect]", "[Duration]", "[Audio responsibility]"):
        assert field in skeleton


def assert_creator_choice_semantics(content: str) -> None:
    assert "explicit user choice" in content
    assert "assumed project default" in content
    assert "unspecified—creator must choose in target entry" in content
    assert "silent-default" in content
    assert "explicit responsibility" in content


def test_adapter_input_separates_derived_evidence_from_creator_choices():
    content = ADAPTERS.read_text(encoding="utf-8")
    adapter_input = section(content, "模型无关输入契约")
    derived = subsection(adapter_input, "从 motion-prompts.md 与 approved still 派生")
    choices = subsection(adapter_input, "从 Gate0/brief 读取 creator choices")

    for field in (
        "frame role",
        "knowledge claim",
        "visual proof",
        "reference-image role",
        "hero event",
        "layer duties",
        "camera",
        "start/development/end state",
        "identity/layout/material/text locks",
    ):
        assert f"`{field}`" in derived
        assert f"`{field}`" not in choices

    for field in ("duration", "aspect", "audio choice"):
        assert f"`{field}`" in choices
        assert f"`{field}`" not in derived

    assert_creator_choice_semantics(choices)
    assert "不得发明通用平台默认" in choices
    assert "不得写回 `storyboard.json`" in adapter_input
    assert "不得写回 `motion-prompts.md`" in adapter_input


def test_google_veo_adapter_allows_structured_cinematography():
    content = ADAPTERS.read_text(encoding="utf-8")
    google = section(content, "Google / Veo adapter")
    assert "Cinematography + Subject + Action + Context + Style/ambiance" in google
    assert "2–3 个时间段" in google
    assert "首帧" in google and "尾帧" in google
    assert "一个核心叙事事件" in google
    assert "hook" in google and "hero" in google and "settled endpoint" in google
    assert "duration" in google and "决定时间段" in google
    assert "不假设" in google and "入口参数" in google
    assert "豆包" not in google and "SD2" not in google


def test_google_veo_output_contains_required_prompt_parts_and_audio_default():
    content = ADAPTERS.read_text(encoding="utf-8")
    google = section(content, "Google / Veo adapter")
    for item in ("画幅", "时长", "参考图职责", "hero", "相机", "空间层", "材质", "结尾", "禁止项"):
        assert item in google
    assert "默认静音" in google
    assert "无对白" in google
    assert "无字幕" in google
    assert "无模型生成文字" in google
    assert "用户明确选择" in google


def test_sd2_and_doubao_share_one_director_backed_adapter():
    content = ADAPTERS.read_text(encoding="utf-8")
    conservative = section(content, "SD2/豆包共用 adapter")
    assert "SD2/豆包共用" in content
    assert "参考图职责" in conservative
    assert "主物与场景锁定" in conservative
    assert "时间顺序动作" in conservative
    assert "一个主动作单元" in conservative
    assert "不强制" in conservative and "`@Image`" in conservative
    assert "豆包不单独维护适配器" in conservative
    assert "起始" in conservative and "发展" in conservative and "结尾" in conservative
    assert "同知识点" in conservative and "逐字相同" in conservative


def test_sd2_doubao_uses_optional_director_enhancement_without_copying_its_library():
    skill = SKILL.read_text(encoding="utf-8")
    adapters = ADAPTERS.read_text(encoding="utf-8")
    sd2 = section(adapters, "SD2/豆包共用 adapter")

    assert "`aicg-video-director`" in skill
    assert "可选增强" in skill
    assert "增强模式（可选）" in sd2
    assert "仅当 `aicg-video-director` 可发现时" in sd2
    for reference in (
        "prompt-architecture.md",
        "prompt-output-contract.md",
        "continuity-checklist.md",
    ):
        assert reference in sd2
    assert "不复制" in sd2 and "详细规范" in sd2


def test_sd2_composition_preserves_ray_broll_authority_and_portability():
    sd2 = section(ADAPTERS.read_text(encoding="utf-8"), "SD2/豆包共用 adapter")
    assert "approved still 的真实状态" in sd2
    assert "知识与分镜约束" in sd2
    assert "可选增强规则" in sd2
    assert "不得覆盖" in sd2
    assert "不强制" in sd2 and "`@Image`" in sd2
    assert "豆包不单独维护适配器" in sd2


def test_missing_director_dependency_uses_visible_baseline_adapter():
    sd2 = section(ADAPTERS.read_text(encoding="utf-8"), "SD2/豆包共用 adapter")
    assert "基础模式（独立可用）" in sd2
    assert "aicg-video-director 不可发现" in sd2
    assert "仍生成 `video-prompts/sd2-doubao.md`" in sd2
    assert "enhancement: unavailable; baseline adapter used" in sd2
    assert "因依赖缺失而未生成" not in sd2


@pytest.mark.parametrize("heading", ["Google / Veo adapter", "SD2/豆包共用 adapter"])
def test_each_adapter_skeleton_has_output_metadata_and_choice_semantics(heading: str):
    content = ADAPTERS.read_text(encoding="utf-8")
    skeleton = prompt_skeleton(section(content, heading))
    assert_output_metadata(skeleton)
    assert_creator_choice_semantics(skeleton)
    assert "no dialogue" in skeleton
    assert "no subtitles" in skeleton
    assert "no generated text" in skeleton


@pytest.mark.parametrize("heading", ["Google / Veo adapter", "SD2/豆包共用 adapter"])
@pytest.mark.parametrize("field", ["[Aspect]", "[Duration]", "[Audio responsibility]"])
def test_deleting_any_output_metadata_field_breaks_the_contract(heading: str, field: str):
    content = ADAPTERS.read_text(encoding="utf-8")
    skeleton = prompt_skeleton(section(content, heading))
    mutated = skeleton.replace(field, "")
    with pytest.raises(AssertionError):
        assert_output_metadata(mutated)


@pytest.mark.parametrize(
    "heading",
    ["模型无关输入契约", "Google / Veo adapter", "SD2/豆包共用 adapter"],
)
@pytest.mark.parametrize("bad_fallback", ["unconditional project default", "unconditional unspecified"])
def test_unconditional_creator_choice_fallback_breaks_adapter_contract(heading: str, bad_fallback: str):
    content = section(ADAPTERS.read_text(encoding="utf-8"), heading)
    assert_creator_choice_semantics(content)
    mutated = content.replace("assumed project default", bad_fallback).replace(
        "unspecified—creator must choose in target entry", bad_fallback
    )
    with pytest.raises(AssertionError):
        assert_creator_choice_semantics(mutated)


def test_fast_brief_records_creator_choices_without_forcing_provider_defaults():
    content = SKILL.read_text(encoding="utf-8")
    fast = section(content, "快速流程")
    for term in ("画幅/时长", "是否需要口播", "推荐模板", "最大图片生成数量"):
        assert term in fast
    assert "已有项目值可直接沿用并标为假设" in fast


def test_doubao_has_no_independent_third_adapter():
    content = ADAPTERS.read_text(encoding="utf-8")
    adapter_headings = [line for line in content.splitlines() if line.startswith("## ") and "adapter" in line.lower()]
    assert adapter_headings == [
        "## Google / Veo adapter",
        "## SD2/豆包共用 adapter",
    ]
    assert "## 豆包 adapter" not in content


def test_refusal_handling_preserves_evidence_and_never_evades_safety():
    content = ADAPTERS.read_text(encoding="utf-8")
    refusal = section(content, "拒绝处理")
    for item in ("完整 prompt", "输入媒体", "产品入口", "拒绝信息"):
        assert item in refusal
    assert "不规避安全" in refusal
    assert "知识点不变" in refusal
    assert "更中性" in refusal
    assert "动作单一" in refusal
    assert "由用户决定重试" in refusal


def test_fast_brief_records_choices_and_blocks_only_required_questions():
    content = SKILL.read_text(encoding="utf-8")
    fast = section(content, "快速流程")
    assert "画幅/时长" in fast
    assert "是否需要口播" in fast
    assert "已有项目值可直接沿用并标为假设" in fast
    assert "只有事实、安全、版权、缺失必需参考图和授权问题可以阻塞" in fast
    assert "配合口播文案：需要 / 跳过" in content


def test_skill_stops_after_selected_prompt_handoff_without_video_execution():
    content = SKILL.read_text(encoding="utf-8")
    handoff = section(content, "条件产物")
    assert "只生成用户选择的 `video-prompts/<target>.md`" in handoff
    assert "Google/Veo" in handoff
    assert "SD2/豆包" in handoff
    assert "aicg-video-director" in handoff
    assert "交付后停止，不调用模型试跑" in content
    assert "不得调用任何视频模型" in content


def test_skill_and_recipes_route_to_adapter_reference_without_copying_it():
    skill = SKILL.read_text(encoding="utf-8")
    references = section(skill, "按需参考")
    assert "`references/video-prompt-adapters.md`" in references

    recipes = RECIPES.read_text(encoding="utf-8")
    motion = section(recipes, "Motion handoff")
    assert "模型无关的 motion plan" in motion
    assert "`video-prompt-adapters.md`" in motion
    assert "Gate0/brief" in motion and "creator choices" in motion
    assert "不把 adapter 字段写回 motion plan 或 `storyboard.json`" in motion
    assert "Cinematography + Subject + Action + Context + Style/ambiance" not in motion
    assert "@Image1" not in motion
