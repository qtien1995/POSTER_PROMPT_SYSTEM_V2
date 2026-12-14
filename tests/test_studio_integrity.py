"""
Tactile Craft & Visual DNA Studio V10.5 — Integrity & CLI Verification Suite.

Focuses strictly on substantive technical checks (avoiding brittle prose assertions):
1. Obsolete directories/scripts cleanly removed (prompts_chat, pinterest duplicate, legacy V2-V7).
2. Unified library/dna/ vault integrity: index.json matches files on disk, valid Pillow images,
   required schema fields (ai_generated, dna_role, medium), and extractable 40-75 word Style Lock Blocks.
3. Zero-leak audit (no personal info / old brand lock-in / deprecated tool refs) and live file:/// links.
4. Job prompt quality audit (3-Mode word bounds 95-275, zero Prompt Poison, structured bullets anti-wall-of-text).
5. scripts/dna_vault.py CLI E2E (add, list, show, fusion-args warnings + Style Lock Block, remove + cleanup).
"""

import json
import os
import re
import subprocess
import sys
import tempfile
from urllib.parse import unquote

from PIL import Image

# Ensure UTF-8 output on Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "scripts"))
import dna_vault  # noqa: E402

BANNED_LEAK_TOKENS = [
    "0935 074 268",
    "Dương Quang Tiến",
    "Trưởng nhóm kinh doanh",
    "defaults.yaml",
    "identity.yaml",
    "d:/POSTER_PROMPT_SYSTEM_V2",
    "muse2api",
    "client.py",
    "18 Blocks",
    "18 khối",
    "Chữ ký cố vấn",
    "Signature Lockup",
    "rules/visual_hierarchy_eyeflow.md",
    "rules/headline_copywriting_formulas.md",
    "Imagen 3",
    "ChatGPT Images 2.5",
    "library/styles/",
    "library/craft/",
    "library/references/",
    "prompts_community.json",
]

# Brand lock-in check applies strictly to core studio files (not client projects under jobs/)
BANNED_CORE_BRAND_TOKENS = [
    "Manulife",
]

PROMPT_POISON_TOKENS = [
    "masterpiece",
    "exquisite",
    "breathtaking",
    "8k ultra",
    "trending on artstation",
    "unreal engine",
    "octane render",
    "photorealistic perfection",
    "bokeh",
    "--ar",
    "--style raw",
]


def test_obsolete_removed():
    removed_paths = [
        "config",
        "rules",
        "templates",
        "POSTER_STUDIO_V3_SHOWCASE.html",
        "MANIFEST.txt",
        os.path.join("library", "styles"),
        os.path.join("library", "archive"),
        os.path.join("library", "references"),
        os.path.join("library", "craft"),
        os.path.join("library", "pinterest"),
        os.path.join("library", "prompts_chat"),
        os.path.join("scripts", "pinterest_ref.py"),
        os.path.join("scripts", "prompts_chat_tool.py"),
        os.path.join("guides", "creative_playbook.md"),
        os.path.join("tests", "test_prompts_chat_integration.py"),
        os.path.join("jobs", "DAIICHI_TAI_NAN_24_7", "concept_02_kintsugi_helmet_journey.jpg"),
        os.path.join("jobs", "DAIICHI_TAI_NAN_24_7", "concept_02_kintsugi_helmet_journey_with_logo.jpg"),
    ]
    for rel in removed_paths:
        full = os.path.join(BASE_DIR, rel)
        assert not os.path.exists(full), f"Obsolete path still exists: {full}"
    print("PASS: Obsolete prompts_chat, duplicate pinterest vault, and legacy files cleanly removed.")


def test_dna_vault_integrity():
    index_path = os.path.join(BASE_DIR, "library", "dna", "index.json")
    assert os.path.isfile(index_path), "Missing library/dna/index.json"

    with open(index_path, "r", encoding="utf-8") as f:
        entries = json.load(f)

    assert isinstance(entries, list) and len(entries) >= 6, f"Expected >= 6 DNA entries, got {len(entries)}"

    seen_slugs = set()
    indexed_files = set()
    for item in entries:
        slug = item.get("slug")
        assert slug and slug not in seen_slugs, f"Invalid or duplicate slug: {slug}"
        seen_slugs.add(slug)

        assert item.get("dna_role") in ("material", "layout", "hybrid"), f"Invalid dna_role on {slug}"
        assert isinstance(item.get("ai_generated"), bool), f"Missing boolean ai_generated on {slug}"
        assert item.get("medium"), f"Missing medium on {slug}"
        if item["ai_generated"]:
            assert item["dna_role"] == "layout", f"AI-generated DNA '{slug}' must have dna_role='layout'"

        img_rel = item.get("file")
        card_rel = item.get("dna_file")
        assert img_rel and card_rel, f"Missing file or dna_file on {slug}"

        img_abs = os.path.join(BASE_DIR, img_rel.replace("/", os.sep))
        card_abs = os.path.join(BASE_DIR, card_rel.replace("/", os.sep))
        assert os.path.isfile(img_abs), f"Missing image file for {slug}: {img_abs}"
        assert os.path.isfile(card_abs), f"Missing DNA card for {slug}: {card_abs}"
        indexed_files.add(os.path.normpath(img_abs))
        indexed_files.add(os.path.normpath(card_abs))

        with Image.open(img_abs) as im:
            im.verify()

        lock_block = dna_vault.extract_style_lock_block(card_abs)
        assert lock_block, f"DNA card '{slug}' missing Style Lock Block"
        wc = len(lock_block.split())
        assert 40 <= wc <= 75, f"Style Lock Block for '{slug}' has {wc} words (target 50-60, allowed 40-75)"
        assert "[primary brand color]" in lock_block, f"Style Lock Block for '{slug}' should keep brand color adaptable"
        lower_lock = lock_block.lower()
        for poison in PROMPT_POISON_TOKENS:
            assert poison not in lower_lock, f"Style Lock Block for '{slug}' contains Prompt Poison '{poison}'"

    # Verify no orphan files inside images/ or cards/
    for sub in ("images", "cards"):
        sub_dir = os.path.join(BASE_DIR, "library", "dna", sub)
        for fname in os.listdir(sub_dir):
            if fname.startswith("."):
                continue
            fpath = os.path.normpath(os.path.join(sub_dir, fname))
            assert fpath in indexed_files, f"Orphan unindexed file in library/dna/{sub}: {fname}"

    print(f"PASS: Unified DNA vault verified ({len(entries)} entries, valid images, Style Lock Blocks, zero orphans).")


def test_zero_leak_and_live_links():
    audit_files = []
    for root, dirs, files in os.walk(BASE_DIR):
        dirs[:] = [d for d in dirs if d not in (".git", ".agents", "__pycache__", "node_modules")]
        for fname in sorted(files):
            if fname.lower().endswith((".md", ".py")):
                rel = os.path.relpath(os.path.join(root, fname), BASE_DIR)
                if rel == os.path.join("tests", "test_studio_integrity.py"):
                    continue
                audit_files.append(rel)

    file_uri_pattern = re.compile(r"\(file:///([^)#]+)\)")
    checked_links = 0

    for rel in audit_files:
        full = os.path.join(BASE_DIR, rel)
        with open(full, "r", encoding="utf-8") as f:
            content = f.read()
        lower_content = content.lower()
        for token in BANNED_LEAK_TOKENS:
            assert token.lower() not in lower_content, f"Found banned legacy token '{token}' in {rel}"
        if not rel.startswith("jobs" + os.sep):
            for brand_token in BANNED_CORE_BRAND_TOKENS:
                assert brand_token.lower() not in lower_content, f"Found core brand lock-in '{brand_token}' in {rel}"

        if rel.endswith(".md"):
            for match in file_uri_pattern.finditer(content):
                raw_target = unquote(match.group(1))
                if "<" in raw_target or ">" in raw_target or "..." in raw_target:
                    continue
                target_path = os.path.normpath(raw_target)
                assert os.path.exists(target_path), f"Broken file:/// link in {rel}: {target_path}"
                checked_links += 1

    print(f"PASS: Zero-leak audit clean across {len(audit_files)} active files ({checked_links} file:/// links verified).")


def test_job_prompts_quality():
    jobs_root = os.path.join(BASE_DIR, "jobs")
    checked_prompts = 0
    for name in sorted(os.listdir(jobs_root)):
        job_dir = os.path.join(jobs_root, name)
        if not os.path.isdir(job_dir):
            continue
        prompts_path = os.path.join(job_dir, "MASTER_PROMPTS.md")
        brief_path = os.path.join(job_dir, "brief.md")
        assert os.path.isfile(brief_path), f"Job '{name}' missing brief.md"
        assert os.path.isfile(prompts_path), f"Job '{name}' missing MASTER_PROMPTS.md"

        with open(prompts_path, "r", encoding="utf-8") as f:
            content = f.read()
        blocks = re.findall(r"```text\s*(.*?)\s*```", content, flags=re.DOTALL)
        assert blocks, f"Job '{name}' MASTER_PROMPTS.md has no ```text prompt blocks"

        for idx, block in enumerate(blocks, 1):
            wc = len(block.split())
            assert 95 <= wc <= 275, f"Job '{name}' prompt #{idx} has {wc} words (expected 95-275 across Modes 1-3)"
            lower_b = block.lower()
            for poison in PROMPT_POISON_TOKENS:
                assert poison not in lower_b, f"Job '{name}' prompt #{idx} contains Prompt Poison '{poison}'"
            # Allow structured concise bullets/checks/stars (Modes 2-3), block unstructured bullet spam or walls of text
            marker_count = sum(block.count(m) for m in ("•", "☑", "★"))
            assert marker_count <= 9, f"Job '{name}' prompt #{idx} has too many list markers ({marker_count} > 9)"
            quoted_segments = re.findall(r'"([^"]+)"', block)
            for seg in quoted_segments:
                seg_wc = len(seg.split())
                assert seg_wc <= 35, f"Job '{name}' prompt #{idx} has a wall-of-text quoted segment ({seg_wc} words > 35)"
            checked_prompts += 1

    assert checked_prompts >= 3, "Expected at least 3 verified job prompts"
    print(f"PASS: {checked_prompts} job prompts passed length, cleanliness, and Anti-Slop checks.")


def test_dna_vault_cli_e2e():
    tool = os.path.join(BASE_DIR, "scripts", "dna_vault.py")
    index_path = os.path.join(BASE_DIR, "library", "dna", "index.json")
    with open(index_path, "r", encoding="utf-8") as f:
        initial_index = json.load(f)

    # 1. Verify show & fusion-args on existing AI layout DNA
    res_show_existing = subprocess.run(
        [sys.executable, tool, "show", "dna_002_linocut_woodblock_print"],
        capture_output=True, text=True, encoding="utf-8",
    )
    assert res_show_existing.returncode == 0, f"show failed: {res_show_existing.stderr}"
    assert "STYLE LOCK BLOCK" in res_show_existing.stdout

    res_fuse_existing = subprocess.run(
        [sys.executable, tool, "fusion-args", "dna_002_linocut_woodblock_print"],
        capture_output=True, text=True, encoding="utf-8",
    )
    assert res_fuse_existing.returncode == 0, f"fusion-args failed: {res_fuse_existing.stderr}"
    assert "AI-GENERATED -> LAYOUT ONLY" in res_fuse_existing.stdout
    assert "WARN" in res_fuse_existing.stdout
    assert "gemini-nano-banana-3" in res_fuse_existing.stdout

    # 2. Full CRUD roundtrip with a temp human-made material reference
    slug = "__test_real_craft_v10"
    subprocess.run([sys.executable, tool, "remove", slug, "--delete-files"], capture_output=True, text=True, encoding="utf-8")

    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp_img:
        tmp_img_path = tmp_img.name
    Image.new("RGB", (320, 400), color=(240, 232, 215)).save(tmp_img_path)

    try:
        res_add = subprocess.run(
            [
                sys.executable, tool, "add", tmp_img_path,
                "--name", slug,
                "--role", "material",
                "--medium", "papercut",
                "--tags", "papercut,real_craft",
                "--axes", "materiality,lighting",
                "--notes", "Automated V10 E2E test",
                "--create-dna",
            ],
            capture_output=True, text=True, encoding="utf-8",
        )
        assert res_add.returncode == 0, f"add failed: {res_add.stderr}"
        assert "ai_generated=False" in res_add.stdout

        res_list_real = subprocess.run(
            [sys.executable, tool, "list", "--real-only", "--medium", "papercut"],
            capture_output=True, text=True, encoding="utf-8",
        )
        assert res_list_real.returncode == 0, f"list --real-only failed: {res_list_real.stderr}"
        assert slug in res_list_real.stdout
        assert "dna_001_vietnam_woodcut_silk_relief" not in res_list_real.stdout

        res_fuse_pair = subprocess.run(
            [sys.executable, tool, "fusion-args", "dna_004_lunar_serenity_flat_poster", slug],
            capture_output=True, text=True, encoding="utf-8",
        )
        assert res_fuse_pair.returncode == 0, f"fusion-args pair failed: {res_fuse_pair.stderr}"
        assert "HUMAN-CRAFT -> MATERIAL" in res_fuse_pair.stdout
    finally:
        if os.path.exists(tmp_img_path):
            os.remove(tmp_img_path)
        res_rm = subprocess.run(
            [sys.executable, tool, "remove", slug, "--delete-files"],
            capture_output=True, text=True, encoding="utf-8",
        )
        assert res_rm.returncode == 0, f"remove failed: {res_rm.stderr}"

    with open(index_path, "r", encoding="utf-8") as f:
        final_index = json.load(f)
    assert final_index == initial_index, "index.json was not cleanly restored after E2E test"

    for sub in ("images", "cards"):
        sub_dir = os.path.join(BASE_DIR, "library", "dna", sub)
        leftovers = [n for n in os.listdir(sub_dir) if n.startswith(slug)]
        assert not leftovers, f"Leftover test files in {sub}: {leftovers}"

    print("PASS: scripts/dna_vault.py CLI E2E (add, list --real-only, show, fusion-args, remove + cleanup) verified.")


if __name__ == "__main__":
    print("Running Tactile Craft & Visual DNA Studio V10.5 Integrity Suite...")
    test_obsolete_removed()
    test_dna_vault_integrity()
    test_zero_leak_and_live_links()
    test_job_prompts_quality()
    test_dna_vault_cli_e2e()
    print("ALL V10.5 INTEGRITY TESTS PASSED SUCCESSFULLY!")
