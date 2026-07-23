from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"


def skill_text() -> str:
    return SKILL.read_text(encoding="utf-8")


def test_fast_mode_is_default_and_full_audit_is_opt_in():
    text = skill_text()
    assert "快速模式（默认）" in text
    assert "完整模式（按需）" in text
    assert "用户明确要求" in text


def test_known_template_skips_trial_and_new_style_uses_one_trial():
    text = skill_text()
    assert "已有模板" in text and "跳过试验图" in text
    assert "新模板" in text and "1 张试验图" in text


def test_one_scoped_authorization_replaces_trial_and_final_authorizations():
    text = skill_text()
    assert "一次图片授权" in text
    assert "最大生成数量" in text
    assert "不再分别设置试验授权和最终授权" in text


def test_visible_results_return_to_user_without_self_revision_loop():
    text = skill_text()
    for phrase in ("立即展示", "不超过 3 条观察", "不得自动重画"):
        assert phrase in text


def test_default_deliverables_are_lightweight_and_target_adapters_are_on_demand():
    text = skill_text()
    assert "默认固定产物" in text
    assert "storyboard.md" in text
    assert "image-prompts.md" in text
    assert "motion-prompts.md" in text
    assert "只生成用户选择" in text
    assert "完整模式" in text and "qa-final.md" in text


def test_video_boundary_remains_locked():
    text = skill_text()
    assert "不得调用任何视频模型" in text
    assert "不得生成、渲染、拼接、剪辑" in text
