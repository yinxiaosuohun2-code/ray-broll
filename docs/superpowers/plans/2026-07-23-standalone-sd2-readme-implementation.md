# Standalone SD2/豆包 Adapter and README Gallery Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make SD2/豆包 prompt handoff work in a standalone `ray-broll` installation and document the complete workflow with all 11 fixed template images.

**Architecture:** `ray-broll` owns the baseline SD2/豆包 prompt skeleton. `aicg-video-director` becomes an optional enhancement that may refine model expression and continuity but cannot change ray-broll's approved still, knowledge constraints, or user choices. README renders every gallery PNG from its repository-relative path.

**Tech Stack:** Markdown skill instructions, JSON style-gallery index, pytest documentation-contract tests, GitHub-flavored Markdown.

---

### Task 1: Define the new behavior with RED tests

**Files:**

- Create: `D:\静帧动画\ray-broll\tests\test_standalone_sd2_adapter.py`
- Modify: `D:\静帧动画\ray-broll\tests\test_style_gallery.py`

- [ ] **Step 1: Add this failing standalone-adapter test file**

```python
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
ADAPTERS = ROOT / "references" / "video-prompt-adapters.md"


def test_sd2_doubao_has_a_standalone_baseline_adapter():
    text = "\n".join(path.read_text(encoding="utf-8") for path in (SKILL, ADAPTERS))
    assert "基础模式" in text
    assert "aicg-video-director 不可发现" in text
    assert "仍生成 `video-prompts/sd2-doubao.md`" in text


def test_aicg_video_director_is_optional_enhancement_only():
    text = "\n".join(path.read_text(encoding="utf-8") for path in (SKILL, ADAPTERS))
    assert "增强模式" in text
    assert "可选增强" in text
    assert "不得覆盖 approved still" in text
    assert "不得调用任何视频模型" in text


def test_sd2_doubao_handoff_labels_baseline_and_enhanced_modes():
    text = ADAPTERS.read_text(encoding="utf-8")
    assert "enhancement: unavailable; baseline adapter used" in text
    assert "enhancement: aicg-video-director applied" in text
```

- [ ] **Step 2: Add this test to `test_style_gallery.py`**

```python
README = ROOT / "README.md"


def test_readme_documents_five_step_workflow_and_every_gallery_image():
    content = README.read_text(encoding="utf-8")
    for stage in ("一句话主题", "选择模板", "一次图片授权", "关键帧", "提示词交接"):
        assert stage in content
    for item in records():
        assert item["image"] in content
        assert item["name_zh"] in content
```

- [ ] **Step 3: Verify RED**

Run `python -m pytest D:\静帧动画\ray-broll\tests\test_standalone_sd2_adapter.py D:\静帧动画\ray-broll\tests\test_style_gallery.py -q`.

Expected: failure because the dependency is mandatory and README does not render all 11 images.

- [ ] **Step 4: Commit the test contract**

Run `git -C D:\静帧动画\ray-broll add tests/test_standalone_sd2_adapter.py tests/test_style_gallery.py` and `git -C D:\静帧动画\ray-broll commit -m "test: define standalone SD2 adapter contract"`.

### Task 2: Implement standalone and enhanced SD2/豆包 handoff

**Files:**

- Modify: `D:\静帧动画\ray-broll\SKILL.md`
- Modify: `D:\静帧动画\ray-broll\references\video-prompt-adapters.md`
- Modify: `D:\静帧动画\ray-broll\evals\evals.json`
- Test: `D:\静帧动画\ray-broll\tests\test_standalone_sd2_adapter.py`

- [ ] **Step 1: Replace the SD2/豆包 conditional artifact sentence in `SKILL.md`**

Use: `SD2/豆包默认使用本技能内置的基础适配器；若本机可发现 aicg-video-director，才将其作为可选增强，用于资产锁定、动作时序与连续性检查。无论模式，都不得调用视频模型。`

- [ ] **Step 2: Replace the mandatory-dependency paragraph in `video-prompt-adapters.md`**

Add a `基础模式（独立可用）` subsection requiring `video-prompts/sd2-doubao.md` when `aicg-video-director 不可发现`, with first line `enhancement: unavailable; baseline adapter used`. Add an `增强模式（可选）` subsection that reads the director skill only when installed, with first line `enhancement: aicg-video-director applied`. State the strict priority order `approved still → ray-broll knowledge/storyboard constraints → optional enhancement`; neither mode may overwrite approved choices or execute video generation.

- [ ] **Step 3: Update eval 7**

Require `sd2-doubao.md` in both modes. Replace `use_aicg_video_director_for_sd2_doubao` with `enhance_sd2_doubao_when_available`, and add `render_sd2_doubao_baseline_when_dependency_missing` to `must_do`.

- [ ] **Step 4: Verify GREEN and commit**

Run `python -m pytest D:\静帧动画\ray-broll\tests\test_standalone_sd2_adapter.py -q`; expected: 3 passed. Commit `SKILL.md`, `references/video-prompt-adapters.md`, `evals/evals.json`, and the new test with message `feat: make SD2 handoff standalone`.

### Task 3: Publish workflow and 11-image gallery in README

**Files:**

- Modify: `D:\静帧动画\ray-broll\README.md`
- Test: `D:\静帧动画\ray-broll\tests\test_style_gallery.py`

- [ ] **Step 1: Add the five visible workflow labels**

Document `一句话主题` (claim, shot count, aspect/duration and narration), `选择模板` (show 2–3 fixed references), `一次图片授权` (built-in imagegen, purpose and maximum count), `关键帧` (generate, persist, show no more than three observations), and `提示词交接` (approved frames to motion prompts and selected adapter; never video generation).

- [ ] **Step 2: Add compact deliverable and mode tables**

Fixed artifacts: `storyboard.md`, `image-prompts.md`, `frames/final/`, `motion-prompts.md`. Conditional artifacts: narration and selected `video-prompts/<target>.md`. Video rows: Google/Veo, SD2/豆包（基础）, SD2/豆包（增强）. Every row explicitly says no video model is called.

- [ ] **Step 3: Add all 11 image cards**

For every `assets/style-gallery/index.json` record, add an H3 heading with its Chinese name and slug, a repository-relative Markdown image, its `use`, and a selection guide with `topology`, `palette`, `material`, and `depth`. Example image syntax: `![极简编辑拼贴](assets/style-gallery/editorial-minimal.png)`.

- [ ] **Step 4: Verify and commit**

Run `python -m pytest D:\静帧动画\ray-broll\tests\test_style_gallery.py -q`; expected: all passed. Commit README and its test with message `docs: add workflow and template gallery`.

### Task 4: Verify and publish

**Files:** entire repository.

- [ ] **Step 1: Full verification**

Run `$env:PYTHONDONTWRITEBYTECODE='1'; python -m pytest D:\静帧动画\ray-broll\tests -q -p no:cacheprovider` and `python -X utf8 C:\Users\Mao\.codex\skills\.system\skill-creator\scripts\quick_validate.py D:\静帧动画\ray-broll`.

Expected: all tests passed and `Skill is valid!`.

- [ ] **Step 2: Push and check remote parity**

Run `git -C D:\静帧动画\ray-broll push origin main`, then `git -C D:\静帧动画\ray-broll fetch origin main`, `git -C D:\静帧动画\ray-broll rev-parse HEAD`, and `git -C D:\静帧动画\ray-broll rev-parse origin/main`.

Expected: local and remote SHAs match.
