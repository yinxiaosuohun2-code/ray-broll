import ast
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "render_headline.py"


def font_candidates():
    tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    assignment = next(
        node for node in tree.body
        if isinstance(node, ast.Assign)
        and any(
            isinstance(target, ast.Name) and target.id == "FONT_CANDIDATES"
            for target in node.targets
        )
    )
    return ast.literal_eval(assignment.value)


def test_windows_font_candidates_precede_macos_candidates():
    candidates = font_candidates()
    paths = [path for path, _ in candidates]

    assert paths[:3] == [
        "C:/Windows/Fonts/msyh.ttc",
        "C:/Windows/Fonts/msyhbd.ttc",
        "C:/Windows/Fonts/simhei.ttf",
    ]
    assert paths[3].startswith("/System/Library/Fonts/")


def test_docstring_uses_neutral_editorial_description():
    script_text = SCRIPT.read_text(encoding="utf-8")

    assert "真·Vox" not in script_text
    assert "Vox 观感" not in script_text
    assert "编辑式科普视觉" in script_text
