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
    derived = subsection(adapter_input, "从 motion-prompts.md 与 approved frames 派生")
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


def test_google_model_profiles_distinguish_omni_flash_10_seconds_from_veo_i2v_8_seconds():
    content = ADAPTERS.read_text(encoding="utf-8")
    google = section(content, "Google model profiles")
    omni = subsection(google, "Gemini Omni Flash")
    veo = subsection(google, "Veo")

    assert "10 seconds" in omni
    assert "single continuous time-lapse event" in omni
    assert "2-3 causal beats" in omni
    assert "8 seconds" in veo
    assert "image-to-video" in veo
    assert "do not split" in omni


def test_google_model_profiles_allow_structured_cinematography():
    content = ADAPTERS.read_text(encoding="utf-8")
    google = section(content, "Google model profiles")
    assert "Cinematography + Subject + Action + Context + Style/ambiance" in google
    assert "2–3 个时间段" in google
    assert "首帧" in google and "尾帧" in google
    assert "一个核心叙事事件" in google
    assert "hook" in google and "hero" in google and "settled endpoint" in google
    assert "duration" in google and "决定时间段" in google
    assert "不伪造参数" in google and "入口支持" in google
    assert "豆包" not in google and "SD2" not in google


def test_google_veo_output_contains_required_prompt_parts_and_audio_default():
    content = ADAPTERS.read_text(encoding="utf-8")
    google = section(content, "Google model profiles")
    for item in ("画幅", "时长", "参考图职责", "hero", "相机", "分层", "材质", "终点", "禁止项"):
        assert item in google
    assert "默认静音" in google
    assert "无对白" in google
    assert "无字幕" in google
    assert "无模型生成文字" in google
    assert "用户明确选择" in google


def test_google_only_adapter_has_paired_frame_and_motion_cast_contract():
    content = ADAPTERS.read_text(encoding="utf-8")
    google = section(content, "Google model profiles")
    skeleton = prompt_skeleton(google)

    assert_output_metadata(skeleton)
    assert_creator_choice_semantics(skeleton)
    for term in (
        "首帧",
        "尾帧",
        "入口支持",
        "Motion cast",
        "Continuity",
        "不伪造参数",
    ):
        assert term in google or term in skeleton

    for unsupported in ("SD2", "豆包", "Seedance", "aicg-video-director"):
        assert unsupported not in content


def test_fast_brief_records_creator_choices_without_forcing_provider_defaults():
    content = SKILL.read_text(encoding="utf-8")
    fast = section(content, "快速流程")
    for term in ("画幅/时长", "是否需要口播", "推荐模板", "最大图片生成数量"):
        assert term in fast
    assert "已有项目值可直接沿用并标为假设" in fast


def test_only_google_adapter_remains():
    content = ADAPTERS.read_text(encoding="utf-8")
    adapter_headings = [line for line in content.splitlines() if line.startswith("## ") and "adapter" in line.lower()]
    assert adapter_headings == []
    assert "## Google model profiles" in content


def test_refusal_handling_preserves_evidence_and_never_evades_safety():
    content = ADAPTERS.read_text(encoding="utf-8")
    refusal = section(content, "拒绝处理")
    for item in ("完整 prompt", "输入媒体", "产品入口", "拒绝信息"):
        assert item in refusal
    assert "不规避安全" in refusal
    assert "知识点不变" in refusal
    assert "更中性" in refusal
    assert "动作更少" in refusal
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
    assert "Google" in handoff
    for unsupported in ("SD2", "豆包", "Seedance", "aicg-video-director"):
        assert unsupported not in content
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
