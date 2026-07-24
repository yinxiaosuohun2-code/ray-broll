import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PATTERNS = ROOT / "references" / "motion-patterns.md"
RECIPES = ROOT / "references" / "prompt-recipes.md"
SKILL = ROOT / "SKILL.md"

ALLOWED_FAMILIES = {
    "evidence-hold",
    "collage-2.5d",
    "object-diorama-3d",
    "mechanism-cutaway",
    "map-route",
    "compare-transform",
    "data-formation",
    "impact-transition",
}

MOTION_FIELD_TITLES = [
    "知识点 / 视觉论证目标",
    "核心变化 / 动效演员表",
    "前景 / 中景 / 背景职责",
    "相机路径 / 景别变化",
    "首帧 / 过程 / 尾帧",
    "连续性等级 / 不可变锚点",
    "family / intensity",
]


def motion_family_rows(content):
    table = content.split("## Motion family library", 1)[1].split(
        "## Motion intensity modes", 1
    )[0]
    rows = {}
    data_row_count = 0
    for line in table.splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        first = cells[0]
        if first == "Family" or set(first) <= {"-", ":"}:
            continue
        data_row_count += 1
        rows[first.strip("`")] = cells
    return data_row_count, rows


def motion_fields(content):
    section = content.split("## Motion handoff", 1)[1]
    matches = re.findall(
        r"^(\d+)\.\s+\*\*(.+?)[：:]\*\*\s*(.+)$",
        section,
        flags=re.MULTILINE,
    )
    return [(int(number), title, body) for number, title, body in matches]


def test_motion_library_has_exactly_the_eight_allowed_families():
    content = PATTERNS.read_text(encoding="utf-8")
    data_row_count, rows = motion_family_rows(content)

    assert data_row_count == 8
    assert set(rows) == ALLOWED_FAMILIES

    expected_uses = {
        "evidence-hold": ("定义", "证据", "角色讲解", "聚焦", "揭示", "卡片对齐"),
        "collage-2.5d": ("档案", "地图", "百科", "视差", "遮挡", "推拉"),
        "object-diorama-3d": ("规模", "冲突", "空间", "主物凸出", "舞台建构", "低机位推进"),
        "mechanism-cutaway": ("技术", "系统", "流程", "剖面打开", "组件拆解", "咬合", "内部流动"),
        "map-route": ("地理", "迁移", "传播", "节点点亮", "区域染色", "路线延伸"),
        "compare-transform": ("前后", "优劣", "状态差异", "分屏", "形态转换", "尺度对照"),
        "data-formation": ("数量", "比例", "趋势", "单位聚集", "柱体成长", "网络形成"),
        "impact-transition": ("钩子", "段落转场", "重点", "爆散", "吸附", "折页", "穿屏", "翻转"),
    }
    for family, terms in expected_uses.items():
        cells = rows[family]
        row = " | ".join(cells)
        assert all(term in row for term in terms)
        assert len(cells) == 6
        assert cells[3].startswith("允许")
        assert cells[4] in {"low", "medium", "high"}
        assert "风险" in cells[5] and "降级" in cells[5]


def test_motion_plan_has_exactly_seven_continuously_numbered_fields():
    content = RECIPES.read_text(encoding="utf-8")
    fields = motion_fields(content)

    assert [number for number, _, _ in fields] == list(range(1, 8))
    assert [title for _, title, _ in fields] == MOTION_FIELD_TITLES


def test_motion_plan_binds_key_semantics_to_the_correct_fields():
    content = RECIPES.read_text(encoding="utf-8")
    fields = {title: body for _, title, body in motion_fields(content)}

    expected_body_terms = {
        "知识点 / 视觉论证目标": ("知识点", "证明"),
        "核心变化 / 动效演员表": ("一个知识事件", "核心变化", "证据元素", "3–5"),
        "前景 / 中景 / 背景职责": (
            "前景",
            "中景",
            "背景",
            "资产状态表",
            "证据职责",
        ),
        "相机路径 / 景别变化": (
            "一个主相机运动",
            "方向",
            "幅度",
            "景别",
        ),
        "首帧 / 过程 / 尾帧": ("首帧", "过程", "尾帧", "稳定"),
        "连续性等级 / 不可变锚点": (
            "expressive-bridge",
            "anchor-lock",
            "不要求像素级",
            "主舞台",
        ),
        "family / intensity": ("strict-explainer", "expressive-collage", "pseudo-3d-impact", "默认"),
    }
    assert set(fields) == set(expected_body_terms)
    for title, terms in expected_body_terms.items():
        assert all(term in fields[title] for term in terms), title

    motion_plan = content.split("## Motion handoff", 1)[1]
    assert "expressive-collage" in motion_plan


def test_adjacent_shots_do_not_repeat_motion_family():
    content = PATTERNS.read_text(encoding="utf-8")
    section = content.split("## Hero event 与抗疲劳节奏", 1)[1]
    rules = [line.removeprefix("- ") for line in section.splitlines() if line.startswith("- ")]
    required_concepts = (
        ("相邻镜头", "相同", "主要视效模式"),
        ("相邻镜头", "景别", "相机方向", "主物运动路径"),
        ("2–3", "最多", "1 个", "高冲击", "3D"),
        ("3D", "不是默认质量等级", "优先二维"),
        ("主持人", "钩子", "桥接", "收束", "不是每镜装饰"),
        ("默认", "expressive-collage", "3–5 个证据元素"),
    )
    for terms in required_concepts:
        assert any(all(term in rule for term in terms) for rule in rules), terms


def test_fast_handoff_routes_model_independent_motion_fields():
    content = SKILL.read_text(encoding="utf-8")
    manifest = (ROOT / "references" / "storyboard-manifest.md").read_text(encoding="utf-8")

    assert "模型无关动作母版" in content
    assert "motion-prompts.md" in content
    for field in ("motion_cast", "asset_state", "continuity", "family", "intensity", "stable_end"):
        assert f"`{field}`" in manifest
    assert "相邻镜头不重复" in manifest
    assert "`references/motion-patterns.md`" in content


def test_expressive_collage_is_the_default_rich_motion_contract():
    content = PATTERNS.read_text(encoding="utf-8")
    skill = SKILL.read_text(encoding="utf-8")

    for term in (
        "strict-explainer",
        "expressive-collage",
        "pseudo-3d-impact",
        "3–5 个证据元素",
        "前景 / 中景 / 背景",
        "首帧",
        "尾帧",
        "资产状态表",
    ):
        assert term in content

    assert "默认" in content
    assert "一个知识事件" in content
    assert "最多 1 个次要环境动作" not in content
    assert "首帧 / 尾帧" in skill
    assert "自动重画" in skill and "不得" in skill
