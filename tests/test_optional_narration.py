from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
NARRATION = ROOT / "references" / "narration-guide.md"
QA = ROOT / "references" / "qa-rubric.md"


def test_narration_is_an_explicit_optional_choice():
    skill = SKILL.read_text(encoding="utf-8")
    assert "配合口播文案：需要 / 跳过" in skill
    assert "用户选择需要时创建 `narration-guide.md`" in skill
    assert "否则不主动编写口播" in skill


def test_narration_guide_maps_spoken_claim_to_visible_relation():
    content = NARRATION.read_text(encoding="utf-8")
    for field in ("spoken_claim", "visible_relation", "support_type", "可编辑口播", "可选短叠字", "mismatch_fix"):
        assert field in content
    assert "动词或关系词" in content
    assert "画面如何支撑 `spoken_claim`" in content


def test_narration_support_types_are_distinct():
    content = NARRATION.read_text(encoding="utf-8")
    for support_type in ("`proof`", "`supplement`", "`simplify`", "`memory-point`"):
        assert support_type in content
    assert "每镜单选一个 primary `support_type`" in content


def test_narration_mismatch_repairs_only_one_side():
    content = NARRATION.read_text(encoding="utf-8")
    assert "修改口播" in content
    assert "修改画面" in content
    assert "二选一" in content
    assert "不能同时把责任推给两边" in content


def test_narration_never_expands_into_production():
    content = NARRATION.read_text(encoding="utf-8")
    for term in ("不生成字幕", "语音", "配音", "视频", "剪辑", "时间线", "成片"):
        assert term in content


def test_fast_qa_checks_narration_only_when_selected_and_avoids_auto_redraw():
    content = QA.read_text(encoding="utf-8")
    assert "仅在用户选择口播辅助时检查" in content
    assert "只修对应帧、文案行或目标 adapter" in content
    assert "不得自动重画" in content
