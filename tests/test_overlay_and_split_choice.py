from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
MANIFEST = ROOT / "references" / "storyboard-manifest.md"
OVERLAY = ROOT / "references" / "overlay-guide.md"
SPLIT = ROOT / "references" / "split-composite-guide.md"


def test_fast_brief_makes_overlay_copy_an_explicit_optional_choice():
    skill = SKILL.read_text(encoding="utf-8")

    assert "画面外叠字：需要 / 跳过" in skill
    assert "`overlay-guide.md`" in skill
    assert "不写入图像提示词" in skill
    assert "不要求模型生成文字" in skill


def test_overlay_guide_coordinates_narration_copy_and_visual_without_production():
    content = OVERLAY.read_text(encoding="utf-8")

    for term in (
        "spoken_claim",
        "overlay_copy",
        "placement",
        "timing_intent",
        "visible_relation",
        "口播—叠字—画面",
    ):
        assert term in content
    assert "不是字幕轨" in content
    assert "不写入图像提示词" in content
    assert "不生成视频、音频、剪辑或时间线" in content


def test_independent_motion_regions_offer_split_compositing_only_by_creator_choice():
    skill = SKILL.read_text(encoding="utf-8")
    split = SPLIT.read_text(encoding="utf-8")

    for term in (
        "独立运动区",
        "motion-risk",
        "关键帧确认后",
        "由用户选择",
        "不得自动拆分",
        "不得自动生成额外视频",
    ):
        assert term in skill

    for term in (
        "split-composite-guide.md",
        "半画幅",
        "纯色或干净留白",
        "合成顺序",
        "不调用视频模型",
    ):
        assert term in split


def test_fast_manifest_keeps_overlay_and_split_artifacts_conditional():
    content = MANIFEST.read_text(encoding="utf-8")

    assert "overlay-guide.md" in content
    assert "split-composite-guide.md" in content
    assert "用户选择画面外叠字时创建" in content
    assert "用户选择拆分合成时创建" in content
    assert "快速模式必交项" in content
