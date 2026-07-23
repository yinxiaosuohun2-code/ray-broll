from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
GRAMMAR = ROOT / "references" / "knowledge-visual-grammar.md"
MANIFEST = ROOT / "references" / "storyboard-manifest.md"


def test_fast_storyboard_keeps_claim_and_visual_proof_together():
    skill = SKILL.read_text(encoding="utf-8")
    manifest = MANIFEST.read_text(encoding="utf-8")
    assert "每镜只证明一个紧密主张" in skill
    assert "画面关系必须补强口播" in skill
    for term in ("`claim`", "`visual_proof`", "`template`", "`approved_still`"):
        assert term in manifest


def test_external_research_is_conditional_not_a_default_wait_point():
    content = SKILL.read_text(encoding="utf-8")
    assert "只有在画面主张依赖未确认外部事实时才研究" in content
    assert "用户自有流程和宣传创意直接标记为用户提供" in content
    assert "没有可信来源时停止事实性画面扩展" in content


def test_visual_grammar_covers_ten_claim_types_and_asset_budget():
    content = GRAMMAR.read_text(encoding="utf-8")
    for claim_type, proof in (
        ("定义", "主物聚焦"), ("因果", "连锁反应"), ("过程", "流水线"),
        ("比较", "分屏"), ("规模", "单位聚集"), ("地理", "地图区域"),
        ("时间线", "轨道"), ("机制", "剖面"), ("冲突", "棋盘"),
        ("情绪钩子", "角色反应"),
    ):
        assert f"| {claim_type} | {proof}" in content
    for rule in ("1 个主物", "1–3 个证据物", "0–4 个装饰物", "1 条主要阅读路径", "1 个主视觉事件"):
        assert rule in content


def test_full_mode_can_route_visual_reference_research_when_needed():
    skill = SKILL.read_text(encoding="utf-8")
    assert "完整模式（按需）" in skill
    assert "visual-reference-notes.md" in skill
    assert "references/knowledge-visual-grammar.md" in skill


def test_visual_grammar_defines_reference_research_contract():
    content = GRAMMAR.read_text(encoding="utf-8")
    for term in ("3–5 条参考", "来自不同来源", "至少两种视觉机制", "visual-reference-notes.md", "source link", "transferable mechanism", "不得只检索“VOX 风格”"):
        assert term in content
