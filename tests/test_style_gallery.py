import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "assets" / "style-gallery" / "index.json"

EXPECTED_BASELINE = {
    "editorial-minimal",
    "encyclopedia-history",
    "archive-newsprint",
    "sticker-scrapbook",
    "diagram-poster",
    "ink-collage",
    "bold-constructive",
    "anime-paper-stage",
    "cyanotype-blueprint",
    "risograph-proof-lab",
    "paper-engineering-diorama",
}


def records():
    return json.loads(INDEX.read_text(encoding="utf-8"))["templates"]


def test_gallery_has_extensible_11_template_baseline():
    items = records()
    assert {item["slug"] for item in items} == EXPECTED_BASELINE
    assert len(items) == 11
    assert all(item["enabled"] is True for item in items)


def test_each_template_has_unique_existing_reference_image():
    items = records()
    images = [item["image"] for item in items]
    assert len(images) == len(set(images))
    for image in images:
        assert (ROOT / image).is_file(), image


def test_index_records_visual_routing_dimensions():
    required = {
        "slug",
        "name_zh",
        "use",
        "image",
        "topology",
        "palette",
        "material",
        "depth",
        "enabled",
    }
    for item in records():
        assert required <= item.keys()


def test_skill_recommends_two_or_three_images_and_has_no_template_cap():
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    assert "2–3 张参考图" in text
    assert "模板数量不设上限" in text
