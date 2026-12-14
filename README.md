# TACTILE CRAFT & VISUAL DNA STUDIO V10.0

Hệ thống **học Visual DNA từ ảnh mẫu, định hình phong cách thủ công & viết prompt tinh gọn 100–160 từ** tối ưu trực tiếp cho **Google Flow (Nano Banana 3)** và **Antigravity (`image-generator` / `gemini-nano-banana-3`)**, áp dụng cho mọi ngành nghề.

---

## Triết Lý V10.0 (Final Master Architecture)
- **Không Người Chụp Thật & Không 3D CGI Nhân Vật:** Cấm tuyệt đối chân dung/bàn tay tả thực và nhân vật 3D nhựa bóng; **cho phép nhân vật vẽ tay / cắt giấy tối giản 2D** (kiểu comic báo chí) khi hợp câu chuyện, mặc định ưu tiên vật thể, không gian và tĩnh vật.
- **Một Kho Visual DNA Duy Nhất (`library/dna/`) + Chặn "AI Học AI":** Phân tách rõ **Ảnh tác phẩm người thật làm (`ai_generated: false`, `dna_role: "material"`)** làm neo chất liệu và **Ảnh nguồn AI (`ai_generated: true`, `dna_role: "layout"`)** chỉ làm neo bố cục/lưới/nhịp chữ. Mỗi thẻ DNA đều có sẵn **Style Lock Block (50–60 từ)** ở đầu thẻ để dán thẳng vào Google Flow.
- **Học DNA Từ 1 Ảnh:** Gửi bất kỳ ảnh đẹp nào kèm lệnh *"Học DNA ảnh này"* → hệ thống soi ảnh thật, bóc tách 6 tầng DNA, nén Style Lock Block tách biến màu linh hoạt và lưu vĩnh viễn vào `library/dna/`.
- **Mặc Định `PROMPT_ONLY` (Single Poster & Carousel 4 Khung):** Chỉ xuất prompt sạch cho Google Flow, kèm kỹ thuật khóa đồng bộ Carousel 4 khung bằng **ảnh Khung 1 + nguyên văn 1 Style Lock Block** và quy trình sửa ảnh trả về **`LOCAL_REPAIR` / `REBUILD`**.

---

## Cấu Trúc Workspace V10.0

```text
POSTER_PROMPT_SYSTEM_V2/
├── AGENTS.md                           # Hiến pháp V10.0: Luật hình người, Gu thủ công, Học DNA & PROMPT_ONLY
├── README.md                           # Tổng quan & hướng dẫn lệnh nhanh
├── CHANGELOG.md                        # Lịch sử nâng cấp V8 -> V9 -> V10.0 Final
├── guides/
│   ├── craft_styles.md                 # 12 công thức chất liệu Cắt giấy, Vẽ tay & Mỹ thuật xúc giác
│   ├── dna_engine.md                   # Quy trình Học DNA từ 1 ảnh, Style Lock Block & săn tác phẩm thật
│   ├── anti_slop.md                    # Lọc AI-Slop theo ngữ cảnh, 10 công thức tiêu đề, Test 100px & LOCAL_REPAIR
│   └── studio_workflow.md              # Quy trình 5 bước (Single + Carousel 4 khung) & thông số Nano Banana 3
├── scripts/
│   └── dna_vault.py                    # CLI thống nhất (5 lệnh: add, list, show, fusion-args, remove)
├── library/
│   ├── dna/                            # Kho Visual DNA hợp nhất (images/, cards/, index.json, README.md)
│   └── typography/                     # 12 nhóm font & 12 công thức phối chữ hòa chất liệu
├── jobs/                               # Các dự án chuẩn: brief.md, MASTER_PROMPTS.md, assets/, refs/, samples/
└── tests/                              # Bộ kiểm thử thực chất & Smoke Tests V10.0
```

---

## Hướng Dẫn Nhanh

### 1. Quản Lý Kho Visual DNA (`scripts/dna_vault.py`)
```bash
# Nạp ảnh tác phẩm thủ công do người thật làm + tạo phôi thẻ DNA có Style Lock Block
python scripts/dna_vault.py add "path/to/real_papercut.jpg" \
  --name "real_papercut_01" \
  --role material \
  --medium papercut \
  --tags "papercut,editorial,real_craft" \
  --axes "materiality,lighting,shadows" \
  --create-dna

# Liệt kê kho DNA (thêm --real-only để lọc riêng tác phẩm do người thật làm)
python scripts/dna_vault.py list
python scripts/dna_vault.py list --real-only

# Xem thông số & trích nhanh Style Lock Block để dán vào Google Flow
python scripts/dna_vault.py show dna_002_linocut_woodblock_print

# Xuất gói 1–14 ảnh tham chiếu kèm Style Lock Block & cảnh báo nguồn AI
python scripts/dna_vault.py fusion-args dna_004_lunar_serenity_flat_poster real_papercut_01
```

### 2. Kiểm Chứng Hệ Thống
```bash
python tests/test_studio_integrity.py
```
