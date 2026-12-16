# TACTILE CRAFT & VISUAL DNA STUDIO V10.5

Hệ thống **tự nghiên cứu sản phẩm sâu, thiết kế kiến trúc thông tin 3 chế độ (130–265 từ), học Visual DNA từ ảnh mẫu & định hình 32 phong cách thủ công / đồ họa thông số (14 lõi + 18 mở rộng)** tối ưu trực tiếp cho **Google Flow (Nano Banana 3)** và **Antigravity (`image-generator` / `gemini-nano-banana-3`)**, áp dụng linh hoạt cho mọi thương hiệu và ngành nghề.

---

## Triết Lý V10.5 (Information-Rich Visual Storytelling & Tactile Craft)
- **Không Người Chụp Thật & Không 3D CGI Nhân Vật:** Cấm tuyệt đối chân dung/bàn tay tả thực và nhân vật 3D nhựa bóng; **cho phép nhân vật vẽ tay / cắt giấy phẳng 2D** hoặc tuyến nét giải phẫu bản vẽ kỹ thuật khi hợp đề bài.
- **3 Chế Độ Mật Độ Thông Tin (*Chấm dứt bệnh "tiết kiệm chữ vô hồn"*):** Chọn linh hoạt theo mục tiêu bài đăng — **Mode 1 (*Editorial Hook*, 30–55 từ VN · 130–185 từ prompt)**, **Mode 2 (*Storytelling & Annotated Diagram*, 45–85 từ VN · 160–225 từ prompt)** với gạch ý chốt `→` & nhãn gắn trực tiếp vào vật thể (*Diegetic Labels*), và **Mode 3 (*Product Spec Card & Technical Blueprint*, 65–110 từ VN · 190–265 từ prompt)** với 3 hộp thông số, 3 tầng thẻ ngang hoặc đường gióng `☑` + con dấu số liệu.
- **32 Công Thức Chất Liệu & Đồ Họa (14 Lõi + 18 Mở Rộng):** Gồm 14 công thức lõi (12 thủ công + #13 Technical Blueprint + #14 Modular Paper-Cut Spec Card) và 18 phong cách mở rộng (In ấn cổ điển, Trường phái Poster kinh điển, Di sản Á–Âu và Isotype / Exploded Patent / Archival Bento Ledger), kết hợp **15 công thức tiêu đề giàu sức hút** và phối màu chữ 2 tầng tương phản.
- **Một Kho Visual DNA Duy Nhất (`library/dna/`) + Chặn "AI Học AI":** Phân tách rõ **Ảnh tác phẩm người thật làm (`ai_generated: false`, `dna_role: "material"`)** và **Ảnh nguồn AI (`ai_generated: true`, `dna_role: "layout"`)** kèm **Style Lock Block (50–60 từ)** ở đầu mỗi thẻ.
- **Tự Nghiên Cứu Sản Phẩm Sâu, Quy Trình Giao Tiếp 2 Nhịp Chốt & Mặc Định `PROMPT_ONLY`:** Không cố định thương hiệu cũ; nhận đầu vào từ ý tưởng, vật liệu sẵn có hoặc link web → **Nhịp chốt 1 (chốt nội dung)** → **Nhịp chốt 2 (chọn 1 hoặc cả 3 phong cách + chốt định dạng chuẩn Facebook: Bộ 4 ảnh `1:1` lưới 2×2 ô vuông hoặc Ảnh đơn/Carousel `4:5`)** → xuất `MASTER_PROMPTS.md` kèm file Logo chính thức.

---

## Cấu Trúc Workspace V10.5

```text
POSTER_PROMPT_SYSTEM_V2/
├── AGENTS.md                           # Hiến pháp V10.5: Quy trình giao tiếp 2 nhịp chốt, 3 Mode, Luật hình người & PROMPT_ONLY
├── README.md                           # Tổng quan & hướng dẫn lệnh nhanh
├── CHANGELOG.md                        # Lịch sử nâng cấp V8 -> V9 -> V10.0 -> V10.5
├── guides/
│   ├── craft_styles.md                 # 32 công thức (14 lõi Trục A–D + 18 mở rộng Trục E–H) & Diegetic Labeling
│   ├── dna_engine.md                   # Quy trình Học DNA từ 1 ảnh, Style Lock Block & săn tác phẩm thật
│   ├── anti_slop.md                    # Lọc AI-Slop, 15 công thức tiêu đề, 3 Mode mật độ chữ & LOCAL_REPAIR
│   └── studio_workflow.md              # Quy trình giao tiếp 2 nhịp chốt, 5 bước thực thi, bộ 4 ảnh & Nano Banana 3
├── scripts/
│   └── dna_vault.py                    # CLI thống nhất (5 lệnh: add, list, show, fusion-args, remove)
├── library/
│   ├── dna/                            # Kho Visual DNA hợp nhất (images/, cards/, index.json, README.md)
│   └── typography/                     # 12 nhóm font, phối chữ 2 màu, tem số liệu & svg_layering
├── jobs/                               # Các dự án chuẩn: brief.md, MASTER_PROMPTS.md, assets/, refs/, samples/
└── tests/                              # Bộ kiểm thử thực chất & Smoke Tests V10.5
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
