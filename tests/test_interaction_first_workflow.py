from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
GRAMMAR = ROOT / "references" / "knowledge-visual-grammar.md"
STYLES = ROOT / "references" / "style-templates.md"
MOTION = ROOT / "references" / "motion-patterns.md"
QA = ROOT / "references" / "qa-rubric.md"


def test_skill_is_output_first_and_timeboxed():
    content = SKILL.read_text(encoding="utf-8")
    assert "结果优先" in content
    assert "一次简报、一次有数量上限的图片授权、一次结果展示" in content
    assert "只附不超过 3 条观察" in content
    assert "不得自动重画、扩写规格或开启内部复核循环" in content


def test_visible_images_return_to_user_instead_of_self_looping():
    content = SKILL.read_text(encoding="utf-8")
    for term in ("生成并立即展示", "让用户决定", "不得自动重画", "最多自动重试 1 次"):
        assert term in content


def test_visual_semantics_are_checked_once_before_generation():
    content = GRAMMAR.read_text(encoding="utf-8")
    for term in ("静帧先证实", "动作只强调", "并行关系", "串行流程", "不能只靠相关名词堆砌"):
        assert term in content


def test_template_recommendations_differ_structurally_and_keep_one_anchor():
    content = STYLES.read_text(encoding="utf-8")
    for term in ("构图拓扑", "主色比例", "材料工艺", "空间深度", "至少三个维度明显不同"):
        assert term in content
    assert "跨模板只共享一个简单几何锚点" in content


def test_motion_variety_is_about_events_not_family_names():
    content = MOTION.read_text(encoding="utf-8")
    assert "只改 family 名称不算变化" in content
    assert "路径追踪、整体漂浮或卡片滑入" in content


def test_qa_separates_operational_advisory_and_blocking_issues():
    content = QA.read_text(encoding="utf-8")
    for term in ("Operational failure", "Advisory issue", "Blocking issue", "最多自动重试 1 次", "不得自动重画"):
        assert term in content
