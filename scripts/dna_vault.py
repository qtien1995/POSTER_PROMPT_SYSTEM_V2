#!/usr/bin/env python3
"""
dna_vault.py — Unified Visual DNA Vault & Multi-Reference Fusion CLI
for Tactile Craft & Visual DNA Studio V10.0.

Single source of truth for library/dna/ (images/, cards/, index.json).
Supports human-made material anchors (ai_generated=false, dna_role="material")
and layout-only references (ai_generated=true, dna_role="layout"),
automatic Style Lock Block extraction, and 1-14 image fusion packs for
Google Flow and Nano Banana 3 (gemini-nano-banana-3 / image-generator).
"""

import argparse
from datetime import datetime, timezone
import html
import io
import json
import os
import re
import shutil
import sys
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import urlparse

from PIL import Image, UnidentifiedImageError
import requests

# Ensure UTF-8 output on Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DNA_VAULT_DIR = os.path.join(BASE_DIR, "library", "dna")
INDEX_FILE = os.path.join(DNA_VAULT_DIR, "index.json")
IMAGES_DIR = os.path.join(DNA_VAULT_DIR, "images")
CARDS_DIR = os.path.join(DNA_VAULT_DIR, "cards")

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp"}
FORMAT_TO_EXT = {
    "JPEG": ".jpg",
    "PNG": ".png",
    "WEBP": ".webp",
    "GIF": ".gif",
    "BMP": ".bmp",
}
VALID_ROLES = ("material", "layout", "hybrid")


def ensure_vault_dirs() -> None:
    """Ensure library/dna/ directories and index.json exist."""
    os.makedirs(IMAGES_DIR, exist_ok=True)
    os.makedirs(CARDS_DIR, exist_ok=True)
    if not os.path.exists(INDEX_FILE):
        with open(INDEX_FILE, "w", encoding="utf-8") as f:
            json.dump([], f, indent=2, ensure_ascii=False)
            f.write("\n")


def load_index() -> List[Dict[str, Any]]:
    """Load Visual DNA index entries."""
    ensure_vault_dirs()
    with open(INDEX_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError(f"Expected list in {INDEX_FILE}, got {type(data).__name__}")
    return data


def save_index(entries: List[Dict[str, Any]]) -> None:
    """Persist Visual DNA index entries as formatted UTF-8 JSON."""
    ensure_vault_dirs()
    with open(INDEX_FILE, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2, ensure_ascii=False)
        f.write("\n")


def sanitize_slug(raw: str, strip_edges: bool = True) -> str:
    """Convert arbitrary text into a clean filesystem-safe slug."""
    cleaned = re.sub(r"[^a-zA-Z0-9_-]+", "_", raw.strip().lower())
    if strip_edges:
        cleaned = cleaned.strip("_-")
    return cleaned[:80] if cleaned else ""


def parse_csv_items(raw: Optional[str]) -> List[str]:
    """Split comma-separated values into trimmed, deduplicated strings."""
    if not raw:
        return []
    seen = set()
    items = []
    for part in raw.split(","):
        val = part.strip()
        if val and val.lower() not in seen:
            seen.add(val.lower())
            items.append(val)
    return items


def to_file_uri(abs_path: str) -> str:
    """Format an absolute path as a clickable file:/// URI with forward slashes."""
    normalized = os.path.abspath(abs_path).replace("\\", "/")
    if not normalized.startswith("/"):
        return f"file:///{normalized}"
    return f"file://{normalized}"


def to_rel_posix(abs_path: str) -> str:
    """Return path relative to workspace root using forward slashes."""
    return os.path.relpath(abs_path, BASE_DIR).replace("\\", "/")


def is_url(value: str) -> bool:
    """Return True if value looks like an HTTP(S) URL."""
    parsed = urlparse(value.strip())
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def looks_like_direct_image_url(url: str) -> bool:
    """Heuristic check for direct image CDN/asset URLs."""
    parsed = urlparse(url)
    host = parsed.netloc.lower()
    path = parsed.path.lower()
    if "pinimg.com" in host:
        return True
    return any(path.endswith(ext) for ext in IMAGE_EXTENSIONS)


def inspect_image_bytes(raw_bytes: bytes) -> Tuple[int, int, str]:
    """Validate raw image bytes with Pillow and return (width, height, format)."""
    with Image.open(io.BytesIO(raw_bytes)) as img:
        img.verify()
    with Image.open(io.BytesIO(raw_bytes)) as img:
        return img.width, img.height, (img.format or "PNG").upper()


def inspect_image_file(file_path: str) -> Tuple[int, int, str]:
    """Validate an image file on disk with Pillow and return (width, height, format)."""
    with Image.open(file_path) as img:
        img.verify()
    with Image.open(file_path) as img:
        return img.width, img.height, (img.format or "PNG").upper()


def extract_meta_tag(page_html: str, key: str) -> Optional[str]:
    """Extract content of an OpenGraph/Twitter meta tag regardless of attribute order."""
    patterns = [
        rf'<meta[^>]+(?:property|name)=["\']{re.escape(key)}["\'][^>]+content=["\']([^"\']+)["\']',
        rf'<meta[^>]+content=["\']([^"\']+)["\'][^>]+(?:property|name)=["\']{re.escape(key)}["\']',
    ]
    for pattern in patterns:
        match = re.search(pattern, page_html, flags=re.IGNORECASE)
        if match:
            return html.unescape(match.group(1)).strip()
    return None


def build_pinimg_candidates(image_url: str) -> List[str]:
    """Return candidate URLs, trying /originals/ first for i.pinimg.com if resized."""
    candidates = []
    if "i.pinimg.com/" in image_url:
        upgraded = re.sub(r"i\.pinimg\.com/\d+x(?:_\w+)?/", "i.pinimg.com/originals/", image_url)
        if upgraded != image_url:
            candidates.append(upgraded)
    candidates.append(image_url)
    return candidates


def download_image_bytes(url: str) -> Tuple[bytes, int, int, str, str]:
    """Download and verify image bytes from URL using a single standard request per candidate."""
    headers = {"User-Agent": USER_AGENT, "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8"}
    last_err = ""
    for candidate in build_pinimg_candidates(url):
        try:
            resp = requests.get(candidate, headers=headers, timeout=20)
            if resp.status_code != 200:
                last_err = f"HTTP {resp.status_code} for {candidate}"
                continue
            width, height, fmt = inspect_image_bytes(resp.content)
            return resp.content, width, height, fmt, candidate
        except (requests.RequestException, UnidentifiedImageError, OSError) as exc:
            last_err = str(exc)
    raise RuntimeError(f"Could not download a valid image: {last_err}")


def fetch_pin_opengraph(pin_url: str) -> Tuple[str, Optional[str], Optional[str]]:
    """Fetch public OpenGraph image and metadata from a Pin page without anti-bot bypass."""
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    }
    try:
        resp = requests.get(pin_url, headers=headers, timeout=20, allow_redirects=True)
    except requests.RequestException as exc:
        raise RuntimeError(f"Network error fetching Pin URL: {exc}") from exc
    if resp.status_code in {401, 403, 429}:
        raise RuntimeError(
            f"Access blocked with HTTP {resp.status_code} at {pin_url}. "
            "Save the image locally via Chrome and run: "
            f'python scripts/dna_vault.py add "<local_image_path>" --source-url "{pin_url}" --create-dna'
        )
    if resp.status_code != 200:
        raise RuntimeError(f"Failed to fetch Pin page (HTTP {resp.status_code}).")

    page_html = resp.text
    lower_html = page_html.lower()
    if "captcha" in lower_html and "og:image" not in lower_html:
        raise RuntimeError(
            "Verification/login gate returned without public OpenGraph metadata. "
            "Do not bypass it; let the user save the image manually, then run: "
            f'python scripts/dna_vault.py add "<local_image_path>" --source-url "{pin_url}" --create-dna'
        )

    og_image = extract_meta_tag(page_html, "og:image") or extract_meta_tag(page_html, "twitter:image:src")
    if not og_image:
        raise RuntimeError(
            "No public og:image found on this page (it may require login). "
            f'Save the image manually and run: python scripts/dna_vault.py add "<local_image_path>" --source-url "{pin_url}" --create-dna'
        )
    og_title = extract_meta_tag(page_html, "og:title") or extract_meta_tag(page_html, "twitter:title")
    og_desc = extract_meta_tag(page_html, "og:description")
    return og_image, og_title, og_desc


def find_entry(entries: List[Dict[str, Any]], target: str) -> Optional[Dict[str, Any]]:
    """Locate a DNA vault entry by numeric ID or slug."""
    cleaned = target.strip()
    if cleaned.isdigit():
        tid = int(cleaned)
        for item in entries:
            if item.get("id") == tid:
                return item
    for item in entries:
        if item.get("slug", "").lower() == cleaned.lower():
            return item
    return None


def make_unique_slug(base_slug: str, existing_slugs: set) -> str:
    """Append an incrementing suffix when an auto-generated slug already exists."""
    if base_slug not in existing_slugs:
        return base_slug
    idx = 2
    while f"{base_slug}_{idx}" in existing_slugs:
        idx += 1
    return f"{base_slug}_{idx}"


def extract_style_lock_block(dna_abs_path: str) -> Optional[str]:
    """Extract the first ```text block under the Style Lock Block heading."""
    if not dna_abs_path or not os.path.isfile(dna_abs_path):
        return None
    with open(dna_abs_path, "r", encoding="utf-8") as f:
        content = f.read()
    match = re.search(
        r"##\s*Style Lock Block[^\n]*\n+.*?```text\s*(.*?)\s*```",
        content,
        flags=re.IGNORECASE | re.DOTALL,
    )
    if not match:
        return None
    return match.group(1).strip()


def write_dna_scaffold(entry: Dict[str, Any], image_abs_path: str, dna_abs_path: str) -> None:
    """Create a V10.0 Visual DNA card with a top-level 50-60 word Style Lock Block."""
    img_rel = os.path.relpath(image_abs_path, os.path.dirname(dna_abs_path)).replace("\\", "/")
    tags_str = ", ".join(entry["tags"]) if entry["tags"] else "(chưa gắn thẻ)"
    axes_str = ", ".join(entry["axes"]) if entry["axes"] else "(chưa phân trục)"
    notes_str = entry["notes"] or "(Mở ảnh trực tiếp bằng read_file trước khi điền phân tích)"
    role_desc = {
        "material": "Ảnh tác phẩm thật làm neo chất liệu & xúc giác (Material Anchor)",
        "layout": "DNA bố cục — chỉ học lưới, khoảng thở & nhịp chữ (Layout Anchor, không dùng ảnh làm neo texture)",
        "hybrid": "Học cả bố cục lẫn chất liệu từ tác phẩm thật (Hybrid Anchor)",
    }.get(entry["dna_role"], entry["dna_role"])
    ai_flag = "Có (`ai_generated: true` — chỉ dùng làm DNA bố cục, kết hợp công thức vật liệu thủ công thật)" if entry["ai_generated"] else "Không (`ai_generated: false` — tác phẩm do người thật thực hiện)"
    char_flag = "Có nhân vật vẽ tay / cắt giấy tối giản 2D (0 người chụp thật, 0 3D CGI)" if entry["has_stylized_character"] else "0% hình người (thuần vật thể / không gian / đồ họa)"

    content = f"""# VISUAL DNA CARD — {entry['title']} (`{entry['slug']}`)

- **Ảnh tham chiếu:** [{os.path.basename(image_abs_path)}]({img_rel}) | [Mở ảnh trực tiếp]({to_file_uri(image_abs_path)})
- **Vai trò DNA (`dna_role`):** {role_desc}
- **Ảnh gốc tạo bởi AI?:** {ai_flag}
- **Chất liệu (`medium`):** `{entry['medium']}`
- **Quy tắc hình người:** {char_flag}
- **Trục học hỏi chính:** {axes_str}
- **Tags:** {tags_str}
- **Kích thước:** {entry['width']} × {entry['height']} ({entry['format']})
- **Nguồn:** {entry['source_url'] or 'Local image'}
- **Ghi chú:** {notes_str}

---

## Style Lock Block (50–60 từ tiếng Anh — dán thẳng vào Google Flow)

*(Thay `[primary brand color]` và `[secondary accent]` theo bảng màu của từng dự án trước khi dán vào Google Flow.)*

```text
[Viết đúng 50-60 từ tiếng Anh cô đọng: chất liệu thật + cấu trúc bố cục + 1 hướng sáng + 2 khuyết điểm thủ công + bảng màu biến đổi [primary brand color] và [secondary accent] + chất liệu chữ hòa nền, không chứa từ khóa AI-slop.]
```

---

## Phân Tích 6 Tầng Visual DNA *(Mở ảnh bằng `read_file` trước khi điền)*

### 1. Bố Cục & Lưới Không Gian (Composition & Spatial Grid)
- Cấu trúc lưới & tỷ lệ chia khung: 
- Điểm rơi thị giác & quỹ đạo ánh nhìn: 
- Tỷ lệ khoảng thở (*negative space*) & vùng chừa logo: 

### 2. Vật Lý Ánh Sáng & Không Khí (Lighting & Atmosphere)
- Nguồn sáng chính & hướng chiếu: 
- Đặc tính bóng đổ & độ ấm/lạnh: 

### 3. Bảng Màu Biến Đổi Theo Thương Hiệu (Brand-Adaptable Palette)
- Màu nền chủ đạo (Base): 
- Màu nhận diện chính (`[primary brand color]`): 
- Màu điểm nhấn (`[secondary accent]`): 

### 4. Chất Liệu Thủ Công & Khuyết Điểm Bề Mặt (Tactile Medium & Anti-Plastic Imperfections)
- Chất liệu giấy/mực/màu vẽ cụ thể: 
- 2–3 khuyết điểm thủ công bắt buộc phá cảm giác nhựa AI: 

### 5. Góc Nhìn & Kỹ Thuật Tạo Hình (Perspective & Craft Technique)
- Góc nhìn (thẳng trục, hơi nghiêng trên cao, phẳng 2D...): 

### 6. Typography Hòa Chất Liệu (Integrated Typography)
- Dáng chữ, chất liệu chữ & phân cấp tối giản (1 tiêu đề + 1 dòng phụ): 

---

## Quy Tắc Áp Dụng & Lưu Ý Nguồn
- Giữ nguyên cấu trúc tại trục `{axes_str}`, thay 100% chủ thể và thông điệp sang đề bài mới.
- Nếu làm Carousel 4 khung: giữ nguyên văn **Style Lock Block** trên cả 4 prompt và dùng ảnh Khung 1 làm reference image cho Khung 2–4 trên Google Flow.
"""
    with open(dna_abs_path, "w", encoding="utf-8") as f:
        f.write(content)


def cmd_add(args: argparse.Namespace) -> None:
    """Ingest a local image, direct image URL, or public Pin URL into library/dna/."""
    ensure_vault_dirs()
    entries = load_index()
    existing_slugs = {e.get("slug", "").lower() for e in entries}

    raw_source = args.source.strip()
    source_url = args.source_url.strip() if args.source_url else ""
    inferred_title = args.title.strip() if args.title else ""
    notes = args.notes.strip() if args.notes else ""

    raw_bytes: Optional[bytes] = None
    local_src_path: Optional[str] = None

    if is_url(raw_source):
        if not source_url:
            source_url = raw_source
        if looks_like_direct_image_url(raw_source):
            try:
                raw_bytes, width, height, fmt, _ = download_image_bytes(raw_source)
            except RuntimeError as exc:
                print(f"Error: {exc}", file=sys.stderr)
                sys.exit(1)
        else:
            try:
                og_img, og_title, og_desc = fetch_pin_opengraph(raw_source)
                if not inferred_title and og_title:
                    inferred_title = og_title
                if not notes and og_desc:
                    notes = og_desc[:240]
                raw_bytes, width, height, fmt, _ = download_image_bytes(og_img)
            except RuntimeError as exc:
                print(f"Error: {exc}", file=sys.stderr)
                sys.exit(1)
    else:
        resolved = os.path.abspath(raw_source)
        if not os.path.isfile(resolved):
            print(f"Error: File not found: {resolved}", file=sys.stderr)
            sys.exit(1)
        try:
            width, height, fmt = inspect_image_file(resolved)
        except (UnidentifiedImageError, OSError) as exc:
            print(f"Error: Invalid image file '{resolved}': {exc}", file=sys.stderr)
            sys.exit(1)
        local_src_path = resolved
        if not inferred_title:
            inferred_title = os.path.splitext(os.path.basename(resolved))[0].replace("_", " ").replace("-", " ")

    if args.name:
        slug = sanitize_slug(args.name, strip_edges=False)
        if not slug or not re.search(r"[a-z0-9]", slug):
            print("Error: --name must contain alphanumeric characters.", file=sys.stderr)
            sys.exit(1)
        if slug.lower() in existing_slugs:
            print(f"Error: Slug '{slug}' already exists in {INDEX_FILE}. Choose another --name or remove it first.", file=sys.stderr)
            sys.exit(1)
    else:
        seed = inferred_title or (os.path.basename(urlparse(raw_source).path) if is_url(raw_source) else os.path.splitext(os.path.basename(raw_source))[0])
        base_slug = sanitize_slug(seed) or f"dna_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        slug = make_unique_slug(base_slug, existing_slugs)

    ext = FORMAT_TO_EXT.get(fmt)
    if not ext and local_src_path:
        _, orig_ext = os.path.splitext(local_src_path)
        ext = orig_ext.lower() if orig_ext.lower() in IMAGE_EXTENSIONS else ".png"
    ext = ext or ".png"

    dest_image_abs = os.path.join(IMAGES_DIR, f"{slug}{ext}")
    if raw_bytes is not None:
        with open(dest_image_abs, "wb") as f:
            f.write(raw_bytes)
    elif local_src_path is not None:
        shutil.copy2(local_src_path, dest_image_abs)

    ai_generated = bool(args.ai_generated)
    dna_role = args.role or ("layout" if ai_generated else "material")
    if ai_generated and dna_role != "layout":
        print("Warning: ai_generated=true forced dna_role to 'layout' (do not use AI images as material anchors).", file=sys.stderr)
        dna_role = "layout"

    next_id = max((int(e.get("id", 0)) for e in entries), default=0) + 1
    entry: Dict[str, Any] = {
        "id": next_id,
        "slug": slug,
        "title": inferred_title or slug,
        "file": to_rel_posix(dest_image_abs),
        "dna_file": None,
        "dna_role": dna_role,
        "ai_generated": ai_generated,
        "medium": sanitize_slug(args.medium) if args.medium else "craft",
        "has_stylized_character": bool(args.stylized_character),
        "source_url": source_url or None,
        "tags": parse_csv_items(args.tags),
        "axes": parse_csv_items(args.axes),
        "notes": notes or None,
        "width": width,
        "height": height,
        "format": fmt,
        "added_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }

    if args.create_dna:
        dna_abs = os.path.join(CARDS_DIR, f"{slug}.md")
        write_dna_scaffold(entry, dest_image_abs, dna_abs)
        entry["dna_file"] = to_rel_posix(dna_abs)

    entries.append(entry)
    save_index(entries)

    print("=" * 72)
    print(f"ADDED VISUAL DNA #{entry['id']} ({entry['slug']})")
    print(f"Title      : {entry['title']}")
    print(f"Role / AI  : {entry['dna_role']} | ai_generated={entry['ai_generated']} | medium={entry['medium']}")
    print(f"Size       : {entry['width']}x{entry['height']} ({entry['format']})")
    print(f"Image Path : {dest_image_abs}")
    print(f"Image Link : {to_file_uri(dest_image_abs)}")
    if entry["dna_file"]:
        dna_abs = os.path.join(BASE_DIR, entry["dna_file"].replace("/", os.sep))
        print(f"DNA Card   : {dna_abs}")
        print(f"DNA Link   : {to_file_uri(dna_abs)}")
    print("=" * 72)


def cmd_list(args: argparse.Namespace) -> None:
    """List saved Visual DNA entries with optional filtering."""
    entries = load_index()
    role_filter = args.role.lower().strip() if args.role else None
    medium_filter = args.medium.lower().strip() if args.medium else None
    tag_filter = args.tag.lower().strip() if args.tag else None
    axis_filter = args.axis.lower().strip() if args.axis else None
    search_filter = args.search.lower().strip() if args.search else None

    filtered = []
    for item in entries:
        tags = [t.lower() for t in item.get("tags", [])]
        axes = [a.lower() for a in item.get("axes", [])]
        role = str(item.get("dna_role", "")).lower()
        medium = str(item.get("medium", "")).lower()
        haystack = " ".join([
            str(item.get("slug", "")),
            str(item.get("title", "")),
            str(item.get("notes", "") or ""),
            role,
            medium,
            " ".join(tags),
            " ".join(axes),
        ]).lower()

        if role_filter and role != role_filter:
            continue
        if medium_filter and medium != medium_filter:
            continue
        if tag_filter and tag_filter not in tags:
            continue
        if axis_filter and axis_filter not in axes:
            continue
        if args.real_only and item.get("ai_generated", False):
            continue
        if search_filter and search_filter not in haystack:
            continue
        filtered.append(item)

    print("=" * 78)
    print(f"VISUAL DNA VAULT ({len(filtered)}/{len(entries)} entries)")
    print("=" * 78)
    if not filtered:
        print("No matching Visual DNA entries found.")
        print("=" * 78)
        return

    for item in filtered:
        tags_str = ", ".join(item.get("tags", [])) or "-"
        axes_str = ", ".join(item.get("axes", [])) or "-"
        ai_badge = "AI-LAYOUT" if item.get("ai_generated") else "HUMAN-CRAFT"
        char_badge = "2D-CHAR" if item.get("has_stylized_character") else "0-HUMAN"
        print(f"[#{item.get('id')}] {item.get('slug')} [{ai_badge} | {item.get('dna_role')} | {item.get('medium')} | {char_badge}]")
        print(f"     Title: {item.get('title')} ({item.get('width')}x{item.get('height')} {item.get('format')})")
        print(f"     Axes : {axes_str} | Tags: {tags_str}")
        print(f"     Card : {item.get('dna_file') or '-'}")
        print("-" * 78)


def cmd_show(args: argparse.Namespace) -> None:
    """Display full metadata, extracted Style Lock Block, and DNA card."""
    entries = load_index()
    item = find_entry(entries, args.target)
    if not item:
        print(f"Error: Visual DNA '{args.target}' not found.", file=sys.stderr)
        sys.exit(1)

    img_abs = os.path.join(BASE_DIR, item["file"].replace("/", os.sep))
    print("=" * 78)
    print(f"VISUAL DNA #{item['id']}: {item['slug']}")
    print(f"Title      : {item.get('title')}")
    print(f"Role / AI  : {item.get('dna_role')} | ai_generated={item.get('ai_generated')} | medium={item.get('medium')}")
    print(f"Characters : {'Stylized 2D allowed' if item.get('has_stylized_character') else 'Zero humans'}")
    print(f"Dimensions : {item.get('width')}x{item.get('height')} ({item.get('format')})")
    print(f"Axes       : {', '.join(item.get('axes', [])) or '-'}")
    print(f"Tags       : {', '.join(item.get('tags', [])) or '-'}")
    print(f"Source URL : {item.get('source_url') or '-'}")
    print(f"Image Path : {img_abs}")
    print(f"Image Link : {to_file_uri(img_abs)}")

    if item.get("dna_file"):
        dna_abs = os.path.join(BASE_DIR, item["dna_file"].replace("/", os.sep))
        print(f"DNA Card   : {dna_abs}")
        lock_block = extract_style_lock_block(dna_abs)
        if lock_block:
            wc = len(lock_block.split())
            print("-" * 78)
            print(f"STYLE LOCK BLOCK ({wc} words — ready for Google Flow):")
            print(lock_block)
        if os.path.isfile(dna_abs):
            print("-" * 78)
            with open(dna_abs, "r", encoding="utf-8") as f:
                print(f.read().rstrip())
    print("=" * 78)


def cmd_fusion_args(args: argparse.Namespace) -> None:
    """Resolve 1-14 DNA entries or local files into a fusion pack with Style Lock Blocks."""
    targets = args.targets
    if not (1 <= len(targets) <= 14):
        print("Error: fusion-args accepts 1 to 14 targets (Nano Banana 3 supports up to 14 reference images).", file=sys.stderr)
        sys.exit(1)

    entries = load_index()
    resolved = []
    for target in targets:
        item = find_entry(entries, target)
        if item:
            img_abs = os.path.abspath(os.path.join(BASE_DIR, item["file"].replace("/", os.sep)))
            if not os.path.isfile(img_abs):
                print(f"Error: Image file missing for '{target}': {img_abs}", file=sys.stderr)
                sys.exit(1)
            dna_abs = os.path.abspath(os.path.join(BASE_DIR, item["dna_file"].replace("/", os.sep))) if item.get("dna_file") else ""
            lock_block = extract_style_lock_block(dna_abs) if dna_abs else None
            resolved.append({
                "label": item["slug"],
                "path": img_abs,
                "role": item.get("dna_role", "layout"),
                "ai_generated": bool(item.get("ai_generated", False)),
                "axes": item.get("axes", []),
                "tags": item.get("tags", []),
                "notes": item.get("notes") or "",
                "lock_block": lock_block,
            })
        else:
            direct_abs = os.path.abspath(target)
            if not os.path.isfile(direct_abs):
                print(f"Error: Reference '{target}' not found in vault or on disk.", file=sys.stderr)
                sys.exit(1)
            resolved.append({
                "label": os.path.basename(direct_abs),
                "path": direct_abs,
                "role": "material",
                "ai_generated": False,
                "axes": [],
                "tags": [],
                "notes": "Direct local file",
                "lock_block": None,
            })

    print("=" * 78)
    print("MULTI-REFERENCE DNA FUSION PACK (GOOGLE FLOW / NANO BANANA 3)")
    print("=" * 78)
    for idx, r in enumerate(resolved, 1):
        flag = "AI-GENERATED -> LAYOUT ONLY" if r["ai_generated"] else f"HUMAN-CRAFT -> {r['role'].upper()}"
        print(f"[Ref {idx}] {r['label']} ({flag})")
        print(f"  Path : {r['path']}")
        print(f"  Link : {to_file_uri(r['path'])}")
        if r["axes"] or r["tags"]:
            print(f"  Axes : {', '.join(r['axes']) or '-'} | Tags: {', '.join(r['tags']) or '-'}")
        if r["ai_generated"]:
            print("  WARN : Do NOT copy surface/texture from this AI image; pair with real craft keywords or a human-made material ref.")
        if r["lock_block"]:
            print(f"  Lock : {r['lock_block']}")
    print("-" * 78)
    print("Google Flow / image-generator Reference Mapping:")
    for idx, r in enumerate(resolved, 1):
        axis_hint = "layout & composition ONLY (ignore surface texture)" if r["ai_generated"] else (", ".join(r["axes"]) if r["axes"] else "materiality & craft texture")
        print(f"  - Reference {idx} ({r['label']}): {r['path']} -> adopt {axis_hint}")
    print("  - Guardrail: Zero photorealistic or 3D CGI humans. Keep all surface textures handcrafted and matte.")
    print("-" * 78)
    cli_refs = " ".join(f'-i "{r["path"]}"' for r in resolved)
    print("Nano Banana 3 CLI Snippet (gemini-api):")
    print(f'  gemini-api image -m gemini-nano-banana-3 {cli_refs} "<prompt>" --image-size 2K --out "jobs/<PROJECT_NAME>/samples/render.png"')
    print("=" * 78)


def cmd_remove(args: argparse.Namespace) -> None:
    """Remove a DNA entry from index.json and optionally delete its local files."""
    entries = load_index()
    item = find_entry(entries, args.target)
    if not item:
        print(f"Error: Visual DNA '{args.target}' not found.", file=sys.stderr)
        sys.exit(1)

    remaining = [e for e in entries if e.get("id") != item.get("id")]
    save_index(remaining)

    deleted_paths = []
    if args.delete_files:
        for rel_key in ("file", "dna_file"):
            rel_val = item.get(rel_key)
            if not rel_val:
                continue
            target_abs = os.path.abspath(os.path.join(BASE_DIR, rel_val.replace("/", os.sep)))
            if os.path.commonpath([os.path.abspath(DNA_VAULT_DIR), target_abs]) == os.path.abspath(DNA_VAULT_DIR):
                if os.path.isfile(target_abs):
                    os.remove(target_abs)
                    deleted_paths.append(target_abs)

    print(f"Removed Visual DNA #{item['id']} ({item['slug']}) from index.")
    for p in deleted_paths:
        print(f"Deleted file: {p}")


def build_parser() -> argparse.ArgumentParser:
    """Configure CLI argument parser (5 core commands)."""
    parser = argparse.ArgumentParser(
        description="Unified Visual DNA Vault & Fusion CLI for Tactile Craft Studio V10.0"
    )
    sub = parser.add_subparsers(dest="command", help="Available commands")

    p_add = sub.add_parser("add", help="Add a local image or public image/Pin URL to library/dna/")
    p_add.add_argument("source", help="Local image file path, direct image URL, or public Pin URL")
    p_add.add_argument("--name", help="Custom slug name for the saved DNA asset")
    p_add.add_argument("--title", help="Display title")
    p_add.add_argument("--role", choices=VALID_ROLES, help="DNA role: material (default for real craft), layout (forced for AI sources), or hybrid")
    p_add.add_argument("--ai-generated", action="store_true", help="Mark source image as AI-generated (restricts usage to layout-only)")
    p_add.add_argument("--medium", help="Primary craft medium (e.g. papercut, gouache, linocut, riso, editorial_comic)")
    p_add.add_argument("--stylized-character", action="store_true", help="Mark if DNA uses stylized 2D hand-drawn/cut-paper characters")
    p_add.add_argument("--tags", help="Comma-separated style/topic tags")
    p_add.add_argument("--axes", help="Comma-separated visual axes (e.g. 'layout,typography,materiality')")
    p_add.add_argument("--notes", help="Design observations or usage caveats")
    p_add.add_argument("--source-url", help="Original Pinterest/artist URL when ingesting a local file")
    p_add.add_argument("--create-dna", action="store_true", help="Create a V10.0 DNA card scaffold with Style Lock Block")

    p_list = sub.add_parser("list", help="List saved Visual DNA entries")
    p_list.add_argument("--role", choices=VALID_ROLES, help="Filter by DNA role")
    p_list.add_argument("--medium", help="Filter by medium")
    p_list.add_argument("--tag", help="Filter by tag")
    p_list.add_argument("--axis", help="Filter by visual axis")
    p_list.add_argument("--real-only", action="store_true", help="Show only human-made material anchors (ai_generated=false)")
    p_list.add_argument("--search", help="Keyword filter across slug, title, notes, medium, tags, axes")

    p_show = sub.add_parser("show", help="Show full DNA metadata, Style Lock Block, and card content")
    p_show.add_argument("target", help="DNA ID or slug")

    p_fuse = sub.add_parser("fusion-args", help="Build a 1-14 reference fusion pack with Style Lock Blocks for Google Flow / Nano Banana 3")
    p_fuse.add_argument("targets", nargs="+", help="1 to 14 DNA slugs, IDs, or local file paths")

    p_rm = sub.add_parser("remove", help="Remove a DNA entry from the vault")
    p_rm.add_argument("target", help="DNA ID or slug")
    p_rm.add_argument("--delete-files", action="store_true", help="Also delete the image and DNA card files")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(0)

    dispatch = {
        "add": cmd_add,
        "list": cmd_list,
        "show": cmd_show,
        "fusion-args": cmd_fusion_args,
        "remove": cmd_remove,
    }
    dispatch[args.command](args)


if __name__ == "__main__":
    main()
