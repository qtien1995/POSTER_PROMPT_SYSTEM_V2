# Visual DNA Engine — Học Style Từ 1 Ảnh & Nén Style Lock Block (V10.0)

Giáo trình cốt lõi định hình gu thẩm mỹ ổn định cho **Tactile Craft & Visual DNA Studio V10.0**: biến bất kỳ **1 ảnh mẫu đẹp nào** thành một thẻ Visual DNA 6 tầng tái sử dụng vô hạn cho **Google Flow (Nano Banana 3)** — đồng thời chặn đứng vòng lặp "AI học từ ảnh AI".

---

## 1. Quy Tắc Vàng: Phân Tách Nguồn Ảnh Thật vs Ảnh AI

| Vai trò (`dna_role`) | Cờ `ai_generated` | Khi nào dùng? | Quy tắc sử dụng trên Google Flow |
| :--- | :---: | :--- | :--- |
| **`material` / `hybrid`** | `false` *(Tác phẩm do người thật làm)* | Ảnh chụp sản phẩm cắt giấy thật, tranh gouache/màu nước quét thật, bản in Riso/linocut thật, mẫu thêu tay thật. | **Ảnh neo chất liệu giá trị nhất:** được phép truyền trực tiếp làm reference image cho trục vật liệu, ánh sáng, độ sần giấy & khuyết điểm thủ công. |
| **`layout`** | `true` *(Ảnh tham chiếu do AI tạo)* | Ảnh bố cục đẹp nhưng sinh ra từ AI (bao gồm 6 mẫu khôi phục từ GitHub). | **Chỉ học lưới bố cục, khoảng thở và nhịp chữ:** không sao chép bề mặt/texture từ ảnh gốc; luôn kết hợp với từ khóa vật liệu thủ công thật trong [`guides/craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md) hoặc ghép cùng 1 ảnh `material` do người thật làm. |

---

## 2. Quy Trình 4 Bước: "Học DNA Từ 1 Ảnh"

Kích hoạt bất cứ khi nào người dùng gửi 1 ảnh kèm yêu cầu *"Học DNA ảnh này"* hoặc *"Học style này"*:

### Bước 1 — Soi Ảnh Thật & Xác Định Nguồn
- Mở ảnh trực tiếp bằng **`read_file`**.
- Nhận diện trung thực:
  1. Ảnh này là tác phẩm thủ công do người thật làm (`ai_generated: false`, `role: material` hoặc `hybrid`), hay có dấu hiệu ảnh render AI (`ai_generated: true`, `role: layout`)?
  2. Ảnh thuộc chất liệu gì (`papercut`, `gouache`, `linocut`, `riso`, `editorial_comic`, `embroidery`...)?
  3. Ảnh có 0 hình người hay có nhân vật vẽ tay tối giản 2D? *(Từ chối nạp nếu ảnh là chân dung người chụp thật hoặc nhân vật 3D CGI.)*

### Bước 2 — Nạp Vào Kho Hợp Nhất Bằng `scripts/dna_vault.py`
```bash
# Ví dụ nạp 1 ảnh cắt giấy thật do người dùng cung cấp:
python scripts/dna_vault.py add "path/to/user_papercut.jpg" \
  --name "dna_007_editorial_papercut_pastel" \
  --title "Cắt Giấy Nhiều Lớp Ánh Sáng Xiên Dịu" \
  --role material \
  --medium papercut \
  --tags "papercut,editorial,real_craft" \
  --axes "materiality,lighting,shadows,layout" \
  --create-dna

# Nếu là ảnh AI chỉ học bố cục, bắt buộc thêm cờ --ai-generated --role layout:
python scripts/dna_vault.py add "path/to/ai_layout.png" \
  --name "dna_008_split_grid_layout" \
  --role layout --ai-generated --medium flat_vector --create-dna
```

### Bước 3 — Hoàn Thiện Thẻ DNA 6 Tầng & Viết `Style Lock Block` (50–60 Từ)
Mở thẻ mới tạo tại `library/dna/cards/<slug>.md` và điền đầy đủ:
1. **`## Style Lock Block` (đặt ngay đầu thẻ — 50–60 từ tiếng Anh):** Nén toàn bộ tinh hoa chất liệu + bố cục + 1 hướng sáng + 2 khuyết điểm thủ công + bảng màu biến đổi (`[primary brand color]`, `[secondary accent]`) + cách chữ hòa nền. **Không gắn cứng màu của thương hiệu cũ**, không chứa từ khóa AI-slop.
2. **6 Tầng Visual DNA:**
   - *Tầng 1:* Bố cục, tỷ lệ chia khung, khoảng thở (*negative space*) & vùng chừa logo.
   - *Tầng 2:* Vật lý ánh sáng & không khí.
   - *Tầng 3:* Bảng màu tách thành **biến linh hoạt theo thương hiệu từng job** (`Base` + `[primary brand color]` + `[secondary accent]`).
   - *Tầng 4:* Chất liệu vật lý & **2–3 khuyết điểm thủ công bắt buộc** (*Anti-Plastic Imperfections*).
   - *Tầng 5:* Góc nhìn & kỹ thuật tạo hình.
   - *Tầng 6:* Typography hòa chất liệu (chữ cắt giấy / vẽ cọ / khắc mộc bản / in Riso).

### Bước 4 — Bàn Giao & Kiểm Chứng Chuyển Chủ Đề
- Trả link clickable tới thẻ DNA mới và in sẵn đoạn `Style Lock Block`.
- Để kiểm chứng thẻ DNA mới thực sự "ăn style", áp dụng nó sang **1 chủ đề mới hoàn toàn khác ảnh gốc** và kiểm tra độ giữ chất liệu/bố cục.

---

## 3. Cầu Nối DNA → Prompt Google Flow (Công Thức 2 Mảnh Theo 3 Chế Độ Thông Tin)

Mỗi prompt hoàn chỉnh dài **130–265 từ** (Mode 1: `130–185`, Mode 2: `160–225`, Mode 3: `190–265`) được ráp gọn từ đúng 2 mảnh:
1. **Mảnh 1 — `Style Lock Block` (50–60 từ):** Copy nguyên văn từ thẻ DNA trong `library/dna/cards/<slug>.md` (chạy nhanh `python scripts/dna_vault.py show <slug>`), chỉ thay `[primary brand color]` và `[secondary accent]` bằng 2 màu nhận diện thật của thương hiệu đề bài.
2. **Mảnh 2 — `Subject, Official Logo & Hierarchical Copy` (80–205 từ):** Gọi đích danh **Logo chính thức của đúng thương hiệu đề bài** (đính kèm file logo gốc trong `assets/`) + mô tả 1–3 vật thể/sơ đồ đã nghiên cứu sâu + **hệ thống thông tin phân cấp theo Mode 1/2/3** trong ngoặc kép `""` (Tiêu đề 2 tầng phối 2 màu, gạch ý ngắn chốt mũi tên `→`, nhãn gắn trực tiếp lên vật thể *Diegetic Labels* hoặc hộp thông số/đường gióng và dải chân trang).

---

## 4. Phối Trộn Đa Trục DNA (`fusion-args`) & Săn 6–10 Tác Phẩm Người Thật

- **Phối trộn tối ưu nhất:** Ghép **1 DNA Bố cục (`layout`)** + **1–2 Ảnh Tác Phẩm Thật (`material`)** bằng lệnh:
  ```bash
  python scripts/dna_vault.py fusion-args dna_004_lunar_serenity_flat_poster real_gouache_01
  ```
  CLI tự động xuất đường dẫn ảnh, cảnh báo nếu có ảnh `ai_generated: true` (chỉ lấy trục layout), in sẵn `Style Lock Block` và dòng lệnh mẫu cho `gemini-nano-banana-3`.
- **Gợi ý săn 6–10 ảnh tác phẩm thật trên Chrome / Pinterest để xây kho `material` (`ai_generated: false`):**
  - *Cắt giấy thật:* `layered paper cut craft studio photography`, `paper diorama editorial artist shadows`, `cut paper illustration physical cardstock`
  - *Vẽ tay Gouache / Chì màu thật:* `matte gouache sketchbook still life scan`, `colored pencil dip pen editorial book illustration`
  - *In Riso / Khắc gỗ / Thêu tay thật:* `risograph 2 color print poster studio photo`, `hand carved linocut block print handmade paper`, `hand embroidery raw linen botanical still life`
  - *(Lưu ý: Pinterest thường chặn tải tự động; hãy duyệt trực tiếp trên trình duyệt Chrome của bạn, lưu 6–10 tác phẩm người thật ưng ý nhất rồi gửi vào chat kèm lệnh **"Học DNA bộ ảnh này"**.)*
