import json
from pathlib import Path

import pytest
import yaml


ROOT = Path(__file__).resolve().parents[1]
EVALS = ROOT / "evals" / "evals.json"
SKILL = ROOT / "SKILL.md"
METADATA = ROOT / "agents" / "openai.yaml"


def load_evals():
    return json.loads(EVALS.read_text(encoding="utf-8"))


def test_eval_registry_is_valid_and_has_unique_behavior_scenarios():
    data = load_evals()
    assert data["skill_name"] == "ray-broll"
    records = data["evals"]
    assert len(records) >= 7
    assert len({record["id"] for record in records}) == len(records)
    assert len({record["name"] for record in records}) == len(records)
    for record in records:
        assert record["prompt"].strip()
        assert record["expected_output"].strip()
        assert record["expectations"]
        assert record["must_do"]
        assert record["must_not_do"]


def test_evals_cover_fast_path_fact_ip_motion_adapter_and_video_boundary():
    text = EVALS.read_text(encoding="utf-8")
    for term in (
        "固定参考图",
        "未确认历史事实",
        "IP",
        "motion_cast",
        "Google / Veo",
        "不调用视频模型",
        "不自动重画",
    ):
        assert term in text


def test_eval_adapter_is_google_only_and_never_calls_video_models():
    adapter = next(record for record in load_evals()["evals"] if record["id"] == 7)
    combined = json.dumps(adapter, ensure_ascii=False)
    assert "Google/Veo" in combined
    assert "首帧" in combined and "尾帧" in combined
    assert "call_video_model" in adapter["must_not_do"]


def test_agent_metadata_has_valid_interface_schema_and_fast_scope():
    data = yaml.safe_load(METADATA.read_text(encoding="utf-8"))
    assert set(data) == {"interface"}
    interface = data["interface"]
    assert set(interface) == {"display_name", "short_description", "default_prompt"}
    assert interface["display_name"] == "Ray Storyboard Director"
    for term in ("知识点驱动", "静帧分镜", "视频提示词包"):
        assert term in interface["short_description"]
    prompt = interface["default_prompt"].lower()
    for term in ("output-first", "reusable style references", "built-in imagegen", "one scoped approval", "selected", "never create the finished video"):
        assert term in prompt


def test_agent_metadata_rejects_fields_at_wrong_yaml_level(tmp_path):
    path = tmp_path / "openai.yaml"
    path.write_text(
        "interface:\n  display_name: Ray Storyboard Director\n"
        "  short_description: valid\ndefault_prompt: misplaced\n",
        encoding="utf-8",
    )
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    with pytest.raises(AssertionError):
        assert set(data) == {"interface"}


def test_builtin_imagegen_replaces_environment_setup():
    content = SKILL.read_text(encoding="utf-8").lower()
    assert "built-in `imagegen`" in content
    assert "不需要 api key 或额外环境配置" in content
    for forbidden in ("gemini_api_key", "google-genai", "check_setup.py", "generate_image.py"):
        assert forbidden not in content


def test_package_has_no_obsolete_runtime_scripts():
    scripts = ROOT / "scripts"
    assert {path.name for path in scripts.iterdir() if path.is_file()} == {"render_headline.py"}
