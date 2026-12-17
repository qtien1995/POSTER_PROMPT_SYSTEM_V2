#!/usr/bin/env python3
"""
test_studio_integrity.py — Automated Integrity Suite for Visual DNA Studio V11.

Verifies:
1. Legacy V9/V10 files and duplicate vaults/jobs are cleanly removed.
2. Unified Visual DNA vault (`library/dna/`) has valid human-made images, cards,
   Style Lock Blocks, all 5 style families, and an up-to-date `gallery.html`.
3. Brand kits (`library/brands/`) exist with official PNG + white-bg Flow PNG + Logo Lock Phrase.
4. Life insurance industry module (`industries/life_insurance/playbook.md`) exists and is linked.
5. Zero broken `file:///` and local relative markdown links across active docs.
6. All active job prompts satisfy V11 length, clean-format, and positive-framing checks.
7. `scripts/dna_vault.py` CLI E2E works (add, list, show, fusion-args, gallery, remove).
"""

import json
import os
import re
import subprocess
import sys
import tempfile
from PIL import Image

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REQUIRED_FILES = [
    "AGENTS.md",
    "README.md",
    "CHANGELOG.md",
    "guides/styles.md",
    "guides/dna_engine.md",
    "guides/quality_gate.md",
    "guides/studio_workflow.md",
    "industries/life_insurance/playbook.md",
    "library/brands/README.md",
    "library/dna/README.md",
    "library/dna/index.json",
    "library/dna/gallery.html",
    "library/typography/MASTER_FONT_CATALOG.md",
    "scripts/dna_vault.py",
    "jobs/README.md",
    "tests/SMOKE_TESTS.md",
]
OBSOLETE_PATHS = [
    "guides/craft_styles.md",
    "guides/anti_slop.md",
    "guides/creative_playbook.md",
    "library/prompts_chat",
    "library/pinterest",
    "scripts/prompts_chat_tool.py",
    "scripts/pinterest_ref.py",
    "jobs/DAIICHI_TAI_NAN_24_7",
    "jobs/BENH_HIEM_NGHEO_HAI_TANG_LA_CHAN",
    "jobs/DAIICHI_CHAM_SOC_SUC_KHOE_24_7",
    "jobs/MANULIFE_XANH_PHU_QUY",
    "jobs/THE_SUC_KHOE_DAIICHI_AIA_GENERALI",
]
REQUIRED_BRANDS = ["manulife", "aia", "daiichi_life", "generali"]
REQUIRED_FAMILIES = {"craft", "graphic", "editorial", "still_life", "spec"}

PROMPT_POISON = [
    "masterpiece", "exquisite", "breathtaking", "stunning", "gorgeous",
    "hyper-detailed", "8k ultra-detailed", "cinematic lighting",
    "trending on artstation", "unreal engine", "octane render",
]
NEGATIVE_BLOAT = ["strictly zero humans", "no hands, and zero 3d cgi"]
CLI_FLAG_LEAKS = ["--ar ", "--v ", "--style raw", "--stylize"]


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def check_structure() -> None:
    for rel in REQUIRED_FILES:
        if not os.path.isfile(os.path.join(ROOT, rel)):
            fail(f"Missing required V11 file: {rel}")
    for rel in OBSOLETE_PATHS:
        if os.path.exists(os.path.join(ROOT, rel)):
            fail(f"Legacy/obsolete artifact still present: {rel}")
    print(f"PASS: V11 structure verified ({len(REQUIRED_FILES)} core files present, 0 legacy remnants).")


def check_dna_vault() -> None:
    idx_path = os.path.join(ROOT, "library/dna/index.json")
    entries = json.load(open(idx_path, encoding="utf-8"))
    if len(entries) < 15:
        fail(f"Expected >= 15 curated DNA entries, got {len(entries)}")

    families_seen = set()
    referenced_imgs = set()
    referenced_cards = set()
    for e in entries:
        slug = e["slug"]
        if e.get("ai_generated") is not False:
            fail(f"Vault entry '{slug}' is AI-generated; V11 vault requires human-made anchors.")
        fam = e.get("family")
        if fam not in REQUIRED_FAMILIES:
            fail(f"Vault entry '{slug}' has invalid family '{fam}'")
        families_seen.add(fam)

        img_abs = os.path.join(ROOT, e["file"])
        card_abs = os.path.join(ROOT, e["dna_file"])
        if not os.path.isfile(img_abs):
            fail(f"Missing DNA image: {e['file']}")
        if not os.path.isfile(card_abs):
            fail(f"Missing DNA card: {e['dna_file']}")
        with Image.open(img_abs) as im:
            im.verify()
        referenced_imgs.add(os.path.basename(img_abs))
        referenced_cards.add(os.path.basename(card_abs))

        card_text = open(card_abs, encoding="utf-8").read()
        m = re.search(r"##\s*Style Lock Block[^\n]*\n+.*?```text\s*(.*?)\s*```", card_text, re.DOTALL | re.I)
        if not m:
            fail(f"Missing Style Lock Block in {e['dna_file']}")
        lock = m.group(1).strip()
        wc = len(lock.split())
        if not (25 <= wc <= 80):
            fail(f"Style Lock Block in {slug} out of bounds ({wc} words)")
        if "[primary brand color]" not in lock:
            fail(f"Style Lock Block in {slug} missing [primary brand color] variable")

    missing_fams = REQUIRED_FAMILIES - families_seen
    if missing_fams:
        fail(f"Missing style families in DNA vault: {sorted(missing_fams)}")

    img_dir = os.path.join(ROOT, "library/dna/images")
    card_dir = os.path.join(ROOT, "library/dna/cards")
    orphan_imgs = set(os.listdir(img_dir)) - referenced_imgs
    orphan_cards = set(os.listdir(card_dir)) - referenced_cards
    if orphan_imgs or orphan_cards:
        fail(f"Orphan DNA files: imgs={orphan_imgs}, cards={orphan_cards}")

    gallery_html = open(os.path.join(ROOT, "library/dna/gallery.html"), encoding="utf-8").read()
    for e in entries:
        if e["slug"] not in gallery_html:
            fail(f"gallery.html out of sync: missing {e['slug']}")

    print(f"PASS: DNA vault verified ({len(entries)} human-made refs across all 5 families, 0 orphans, gallery synced).")


def check_brand_kits() -> None:
    for b in REQUIRED_BRANDS:
        d = os.path.join(ROOT, "library/brands", b)
        for fn in ("brand.md", "logo_official.png", "logo_flow_whitebg.png"):
            p = os.path.join(d, fn)
            if not os.path.isfile(p):
                fail(f"Brand '{b}' missing {fn}")
            if fn.endswith(".png"):
                with Image.open(p) as im:
                    im.verify()
        txt = open(os.path.join(d, "brand.md"), encoding="utf-8").read()
        if "## Logo Lock Phrase" not in txt or "```text" not in txt:
            fail(f"Brand '{b}' brand.md missing Logo Lock Phrase block")
    print(f"PASS: Brand kits verified ({', '.join(REQUIRED_BRANDS)} with verified white-bg Flow logos & lock phrases).")


def check_links_and_cleanliness() -> None:
    checked_files = 0
    checked_links = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in (".git", ".agents", "__pycache__", "inbox")]
        for fn in filenames:
            if not fn.endswith(".md"):
                continue
            full = os.path.join(dirpath, fn)
            checked_files += 1
            txt = open(full, encoding="utf-8").read()
            # file:/// links
            for m in re.finditer(r"file:///([^\s\)\]>\"']+)", txt):
                target = m.group(1).split("#")[0]
                if not os.path.exists(target):
                    fail(f"Broken file:/// link in {os.path.relpath(full, ROOT)} -> {target}")
                checked_links += 1
            # local markdown links
            for m in re.finditer(r"\]\((?!https?://|file:///|#)([^)]+)\)", txt):
                rel = m.group(1).split("#")[0]
                target = os.path.normpath(os.path.join(dirpath, rel))
                if not os.path.exists(target):
                    fail(f"Broken relative link in {os.path.relpath(full, ROOT)} -> {rel}")
                checked_links += 1
    print(f"PASS: Link audit clean across {checked_files} markdown files ({checked_links} links verified).")


def check_job_prompts() -> None:
    jobs_dir = os.path.join(ROOT, "jobs")
    prompt_count = 0
    for entry in os.listdir(jobs_dir):
        mp = os.path.join(jobs_dir, entry, "MASTER_PROMPTS.md")
        if not os.path.isfile(mp):
            continue
        txt = open(mp, encoding="utf-8").read()
        blocks = re.findall(r"```text\s*(.*?)\s*```", txt, flags=re.DOTALL)
        for idx, blk in enumerate(blocks, 1):
            low = blk.lower()
            # skip caption blocks clearly marked or containing Vietnamese legal disclaimer without English prompt verbs
            if "lưu ý:" in low and "logo" not in low:
                continue
            wc = len(blk.split())
            if not (100 <= wc <= 240):
                fail(f"{entry} prompt #{idx} out of V11 length bounds ({wc} words, expected 100-240)")
            for bad in PROMPT_POISON + NEGATIVE_BLOAT + CLI_FLAG_LEAKS:
                if bad in low:
                    fail(f"{entry} prompt #{idx} contains forbidden phrase '{bad}'")
            if re.search(r"\[[a-zA-Z0-9_\s/-]{3,}\]", blk):
                fail(f"{entry} prompt #{idx} has unresolved [placeholder]")
            prompt_count += 1
    if prompt_count == 0:
        fail("Expected at least 1 active V11 showcase prompt in jobs/")
    print(f"PASS: {prompt_count} V11 job prompt(s) passed length, positive-framing, and cleanliness checks.")


def check_cli_e2e() -> None:
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    cli = [sys.executable, os.path.join(ROOT, "scripts/dna_vault.py")]
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
        tmp_path = tmp.name
    Image.new("RGB", (240, 300), (24, 143, 78)).save(tmp_path)
    slug = "_smoke_v11_tmp"
    try:
        for cmd in [
            [*cli, "add", tmp_path, "--name", slug, "--title", "Smoke Test V11", "--family", "graphic",
             "--medium", "swiss_grid", "--tags", "smoke", "--axes", "layout", "--create-dna"],
            [*cli, "list", "--family", "graphic", "--real-only"],
            [*cli, "show", slug],
            [*cli, "fusion-args", slug, os.path.join(ROOT, "library/brands/manulife/logo_flow_whitebg.png")],
            [*cli, "remove", slug, "--delete-files"],
            [*cli, "gallery"],
        ]:
            r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", env=env)
            if r.returncode != 0:
                fail(f"CLI command failed ({' '.join(cmd[2:5])}): {r.stderr.strip()}")
    finally:
        if os.path.isfile(tmp_path):
            os.remove(tmp_path)
    print("PASS: scripts/dna_vault.py CLI E2E (add, list, show, fusion-args, remove, gallery) verified.")


def main() -> None:
    print("Running Visual DNA Studio V11 Integrity Suite...")
    check_structure()
    check_dna_vault()
    check_brand_kits()
    check_links_and_cleanliness()
    check_job_prompts()
    check_cli_e2e()
    print("ALL V11 INTEGRITY TESTS PASSED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
