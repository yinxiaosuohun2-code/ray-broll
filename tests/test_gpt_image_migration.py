from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
MANIFEST = ROOT / "references" / "storyboard-manifest.md"
METADATA = ROOT / "agents" / "openai.yaml"


def test_active_skill_uses_builtin_imagegen_without_legacy_runtime():
    content = SKILL.read_text(encoding="utf-8").lower()
    assert "built-in `imagegen`" in content
    assert "不需要 api key 或额外环境配置" in content
    for forbidden in ("gemini_api_key", "google-genai", "check_setup.py", "generate_image.py"):
        assert forbidden not in content


def test_one_scoped_authorization_covers_declared_image_count():
    content = SKILL.read_text(encoding="utf-8")
    section = content.split("## 快速流程", 1)[1].split("## 默认固定产物", 1)[0]
    assert "一次图片授权" in section
    assert "最大生成数量" in section
    assert "超过数量或改变用途必须重新询问" in section
    assert "不再分别设置试验授权和最终授权" in section


def test_trial_policy_is_risk_based_not_a_second_paid_gate():
    content = SKILL.read_text(encoding="utf-8")
    assert "已有模板使用其默认参考图并跳过试验图" in content
    assert "新模板、混合风格或高身份连续性风险默认只生成 1 张试验图" in content


def test_project_frames_persist_selected_imagegen_output():
    content = "\n".join(path.read_text(encoding="utf-8") for path in (SKILL, MANIFEST))
    assert "$CODEX_HOME/generated_images/" in content
    assert "复制到项目" in content or "复制到 `frames/final/" in content
    assert "frames/style-tests/" in content
    assert "frames/final/" in content


def test_agent_metadata_states_single_approval_and_finished_video_boundary():
    content = METADATA.read_text(encoding="utf-8").lower()
    assert "built-in imagegen" in content
    assert "one scoped approval" in content
    assert "never create the finished video" in content


def test_legacy_runtime_artifacts_are_removed_from_scripts():
    scripts = ROOT / "scripts"
    assert {path.name for path in scripts.iterdir() if path.is_file()} == {"render_headline.py"}
