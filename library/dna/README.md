# Kho Visual DNA Hợp Nhất (`library/dna/` — V10.0)

Nguồn sự thật duy nhất chứa toàn bộ **ảnh mẫu tham chiếu**, **thẻ Visual DNA 6 tầng** (kèm **Style Lock Block 50–60 từ** dán thẳng vào Google Flow) và chỉ mục [`index.json`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/index.json), quản lý bằng một CLI duy nhất [`scripts/dna_vault.py`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/scripts/dna_vault.py).

## Nguyên Tắc Phân Tách Nguồn DNA (Chặn Vòng Lặp "AI Học AI")
| Loại DNA (`dna_role`) | Cờ `ai_generated` | Mục đích sử dụng |
| :--- | :---: | :--- |
| **`material` / `hybrid`** *(Ảnh tác phẩm do người thật làm)* | `false` | **Ảnh neo chất liệu tốt nhất:** học trực tiếp thớ giấy, nét cọ, mực in Riso/linocut, ánh sáng và khuyết điểm thủ công thật. |
| **`layout`** *(Ảnh tham chiếu do AI tạo)* | `true` | **Chỉ dùng làm DNA bố cục:** học lưới chia khung, tỷ lệ khoảng thở, quỹ đạo mắt và phân cấp chữ — **không** sao chép bề mặt/texture từ ảnh gốc, luôn ghép thêm từ khóa chất liệu thật từ [`guides/craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md). |

---

## Danh Mục DNA Hiện Có

### 1. Kho DNA Tác Phẩm Người Thật (`dna_role: "material"`, `ai_generated: false`)
- *(Hiện tại: **0 mẫu** — sẵn sàng để bạn nạp 6–10 ảnh tác phẩm cắt giấy, gouache, Risograph, linocut do nghệ sĩ thật làm. Chỉ cần gửi ảnh kèm lệnh **"Học DNA ảnh này"** hoặc chạy lệnh `add` bên dưới.)*

### 2. Kho DNA Bố Cục Khôi Phục Từ GitHub (`dna_role: "layout"`, `ai_generated: true`)
1. [`dna_001_vietnam_woodcut_silk_relief`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/cards/dna_001_vietnam_woodcut_silk_relief.md) — Phù điêu S-Curve 3 tầng kể chuyện · **0 hình người**
2. [`dna_002_linocut_woodblock_print`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/cards/dna_002_linocut_woodblock_print.md) — Khung mộc bản khắc gỗ trên giấy dó mép xơ · **0 hình người**
3. [`dna_003_chu_dau_ceramics_crescent`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/cards/dna_003_chu_dau_ceramics_crescent.md) — Bố cục vầng trăng khuyết chừa 45% khoảng âm tối · **0 hình người**
4. [`dna_004_lunar_serenity_flat_poster`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/cards/dna_004_lunar_serenity_flat_poster.md) — Vòng tròn sáng neo chữ serif & kiến trúc tối giản · **0 hình người**
5. [`dna_005_editorial_comic_timeline`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/cards/dna_005_editorial_comic_timeline.md) — Lưới 3 tầng dọc tranh nét mực báo chí (*The New Yorker*) · **Nhân vật vẽ tay 2D**
6. [`dna_006_modern_flat_vector_editorial`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/cards/dna_006_modern_flat_vector_editorial.md) — Lưới 2 tầng vuông 40/60 siêu đậm tối ưu mobile · **Nhân vật vẽ tay 2D**

---

## 5 Lệnh Thực Chiến Với `scripts/dna_vault.py`

```bash
# 1. Nạp ảnh tác phẩm thật bạn sưu tầm + tạo phôi thẻ DNA có Style Lock Block
python scripts/dna_vault.py add "path/to/real_papercut.jpg" \
  --name "real_papercut_01" \
  --role material \
  --medium papercut \
  --tags "papercut,editorial,real_craft" \
  --axes "materiality,lighting,shadows" \
  --create-dna

# 2. Liệt kê kho DNA (có thể lọc chỉ lấy ảnh người thật làm: --real-only)
python scripts/dna_vault.py list
python scripts/dna_vault.py list --real-only --medium papercut

# 3. Xem nhanh thông số + trích xuất sẵn Style Lock Block để dán Google Flow
python scripts/dna_vault.py show dna_002_linocut_woodblock_print

# 4. Đóng gói 1–14 ảnh tham chiếu (tự cảnh báo nếu là ảnh AI layout-only)
python scripts/dna_vault.py fusion-args dna_004_lunar_serenity_flat_poster real_papercut_01

# 5. Gỡ mục khỏi kho
python scripts/dna_vault.py remove real_papercut_01 --delete-files
```

Xem quy trình đầy đủ tại [`guides/dna_engine.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/dna_engine.md).
