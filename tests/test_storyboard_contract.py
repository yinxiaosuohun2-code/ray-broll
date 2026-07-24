from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
MANIFEST = ROOT / "references" / "storyboard-manifest.md"


FAST_FIELDS = {
    "id", "narration", "claim", "visual_proof", "template",
    "approved_still", "start_frame", "end_frame", "motion_cast",
    "asset_state", "continuity", "family", "intensity", "stable_end",
}


def test_fast_package_has_four_fixed_artifacts_and_conditional_outputs():
    content = MANIFEST.read_text(encoding="utf-8")
    for path in ("storyboard.md", "image-prompts.md", "motion-prompts.md", "frames/"):
        assert path in content
    assert "narration-guide.md" in content and "用户选择口播辅助时创建" in content
    assert "video-prompts/<target>.md" in content and "只创建用户选择的 Google 目标" in content
    assert "style-tests/" in content and "仅新/混合/高连续性风格实际试验时创建" in content


def test_fast_storyboard_contract_uses_motion_ready_per_shot_fields():
    content = MANIFEST.read_text(encoding="utf-8")
    for field in FAST_FIELDS:
        assert f"`{field}`" in content
    assert "每镜使用这些字段" in content


def test_detailed_fields_are_full_mode_extensions_not_fast_requirements():
    content = MANIFEST.read_text(encoding="utf-8")
    extension = content.split("## 完整模式扩展", 1)[1].split("## 资产与状态", 1)[0]
    for term in ("来源与不确定性", "visual_question", "资产预算", "图层职责", "连续性锚点", "相邻差异", "逐项 QA"):
        assert term in extension
    assert "不要把它们变成快速模式必交项" in extension


def test_approved_images_are_persisted_with_versioned_project_paths():
    content = MANIFEST.read_text(encoding="utf-8")
    assert "$CODEX_HOME/generated_images/..." in content
    assert "frames/final/<id>-vNN.png" in content
    assert "源路径、项目副本和版本" in content


def test_storyboard_remains_model_independent():
    content = MANIFEST.read_text(encoding="utf-8")
    assert "不在 storyboard 中保存 provider、API、route、音频执行或视频生成字段" in content
    assert "视频厂商语法只能进入用户选择的 `video-prompts/<target>.md`" in content


def test_status_values_and_intensity_are_bounded():
    content = MANIFEST.read_text(encoding="utf-8")
    for status in ("planned", "style-test", "approved", "failed-qa", "final"):
        assert f"`{status}`" in content
    for intensity in ("strict-explainer", "expressive-collage", "pseudo-3d-impact"):
        assert f"`{intensity}`" in content


def test_skill_boundary_stops_before_video_or_audio_production():
    content = SKILL.read_text(encoding="utf-8")
    boundary = content.split("## 边界", 1)[1].split("## 运行模式", 1)[0]
    assert "不得生成、渲染、拼接、剪辑视频或音频" in boundary
    assert "不得调用任何视频模型" in boundary
    assert "关键帧" in boundary and "视频提示词交接" in boundary
