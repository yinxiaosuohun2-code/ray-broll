from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
ADAPTERS = ROOT / "references" / "video-prompt-adapters.md"


def test_sd2_doubao_has_a_standalone_baseline_adapter():
    text = "\n".join(path.read_text(encoding="utf-8") for path in (SKILL, ADAPTERS))

    assert "基础模式" in text
    assert "aicg-video-director 不可发现" in text
    assert "仍生成 `video-prompts/sd2-doubao.md`" in text


def test_aicg_video_director_is_optional_enhancement_only():
    text = "\n".join(path.read_text(encoding="utf-8") for path in (SKILL, ADAPTERS))

    assert "增强模式" in text
    assert "可选增强" in text
    assert "不得覆盖 approved still" in text
    assert "不得调用任何视频模型" in text


def test_sd2_doubao_handoff_labels_baseline_and_enhanced_modes():
    text = ADAPTERS.read_text(encoding="utf-8")

    assert "enhancement: unavailable; baseline adapter used" in text
    assert "enhancement: aicg-video-director applied" in text
    assert "不路由请求、不调用视频模型" in text
