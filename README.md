# VISUAL DNA STUDIO V11

Hệ thống thiết kế hình ảnh **có gu, đa họ thẩm mỹ, nội dung "vừa đủ", gắn logo chuẩn theo từng hãng trên Google Flow (Nano Banana 3)** — kiến trúc **2 lớp**: lõi đa ngành + mô-đun chuyên sâu **Bảo hiểm Nhân thọ** (ưu tiên **Manulife** & **AIA**).

---

## Điểm Nâng Cấp Cốt Lõi V11
- **5 Họ Thẩm Mỹ + 21 Ảnh DNA Người Thật Làm ([Mở Gallery chọn bằng mắt](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/gallery.html)):** Mở rộng khỏi một gu thủ công nền kem sang **Thủ công/In ấn (`craft`) · Đồ họa Poster Hiện đại (`graphic`) · Minh họa Biên tập Đương đại (`editorial`) · Tĩnh vật Dàn dựng không người (`still_life`) · Đồ họa Thông số (`spec`)**. Xóa toàn bộ 6 ảnh DNA AI cũ.
- **Tự Động Thu Thập Phong Cách Từ Pinterest Qua Chrome Của Bạn:** Quy trình `cua-driver` + `dna_vault.py inbox-fetch / inbox-sheet / inbox-promote / inbox-reject / gallery` lọc ảnh AI trước khi nạp kho.
- **Brand Kit Một Nguồn Sự Thật ([`library/brands/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/brands/README.md)):** Gom `logo_flow_whitebg.png` + bảng màu + **Logo Lock Phrase** của **Manulife**, **AIA**, Daiichi Life, Generali vào 1 chỗ duy nhất — không copy trùng qua từng job.
- **Mô-Đun Bảo Hiểm Nhân Thọ ([`industries/life_insurance/playbook.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/industries/life_insurance/playbook.md)):** Kho ẩn dụ mới thay cho khiên/ô/tim/nhà sáo mòn + Cổng tuân thủ Luật KDBH 2022 / TT67 + mẫu Caption Facebook đi kèm để ảnh luôn giữ mức chữ **"vừa đủ"** (`35–65 từ VN/khung`).
- **Bộ 4 Ảnh Chống Lặp Khuôn:** Khung `01/04` làm bìa Hero ít chữ, khác biệt bố cục hẳn Khung `02/04 → 04/04` để lưới 2×2 Facebook không giống 4 bản photocopy.

---

## Cấu Trúc Workspace V11

```text
POSTER_PROMPT_SYSTEM_V2/
├── AGENTS.md                           # Hiến pháp V11: 5 họ thẩm mỹ, mật độ vừa đủ, 2 nhịp chốt
├── README.md                           # Tổng quan & lệnh nhanh
├── CHANGELOG.md                        # Lịch sử phiên bản (bản V10.6 lưu tại git tag v10.6-archive)
├── guides/
│   ├── styles.md                       # 5 họ thẩm mỹ (39 công thức) & Diegetic Labeling
│   ├── dna_engine.md                   # Học DNA từ 1 ảnh & săn Pinterest tự động qua Chrome
│   ├── quality_gate.md                 # Chống mùi AI, mật độ chữ vừa đủ, Cổng 8/8 & sửa ảnh
│   └── studio_workflow.md              # Quy trình 2 nhịp chốt, Carousel chống lặp & Google Flow
├── industries/
│   └── life_insurance/playbook.md      # Kho ẩn dụ mới, tuân thủ pháp lý VN & khung Caption
├── library/
│   ├── brands/                         # Brand Kit & logo nền trắng chuẩn Google Flow (Manulife, AIA...)
│   ├── dna/                            # 21 ảnh DNA người thật làm (images/, cards/, index.json, gallery.html)
│   └── typography/MASTER_FONT_CATALOG.md
├── scripts/dna_vault.py                # CLI quản lý DNA, Pinterest harvest inbox & sinh gallery.html
├── jobs/                               # Dự án V11 (brief.md, MASTER_PROMPTS.md, samples/)
└── tests/                              # Kiểm định tự động V11 & Smoke Tests
```

---

## Lệnh Nhanh

```bash
# Xem danh sách 21 ảnh DNA người thật (lọc theo họ: craft | graphic | editorial | still_life | spec)
python scripts/dna_vault.py list --real-only
python scripts/dna_vault.py list --family still_life

# Lấy nhanh Style Lock Block + thông số của 1 thẻ DNA
python scripts/dna_vault.py show dna_015_monochrome_sunlight_stilllife

# Ghép bộ ảnh tham chiếu (ảnh DNA + Logo hãng) chuẩn kéo thả Google Flow
python scripts/dna_vault.py fusion-args dna_015_monochrome_sunlight_stilllife library/brands/manulife/logo_flow_whitebg.png

# Quy trình săn Pinterest -> tạo contact sheet soi mắt -> nạp vào kho -> xuất gallery
python scripts/dna_vault.py inbox-fetch <pin_url_1> <pin_url_2> --query "swiss poster" --family graphic
python scripts/dna_vault.py inbox-sheet --cols 5 --rows 4
python scripts/dna_vault.py inbox-promote 1 --name "dna_022_..." --family graphic --medium swiss_grid
python scripts/dna_vault.py gallery

# Chạy bộ kiểm định toàn vẹn V11
python tests/test_studio_integrity.py
```
