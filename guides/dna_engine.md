# VISUAL DNA ENGINE & THU THẬP PINTEREST TỰ ĐỘNG (`guides/dna_engine.md` · V11)

Hướng dẫn 2 luồng làm giàu kho thẩm mỹ [`library/dna/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/README.md): **(1) Học DNA từ 1 ảnh bất kỳ** và **(2) Tự động nghiên cứu Pinterest qua trình duyệt Chrome đã đăng nhập của người dùng**.

---

## 1. Quy Tắc Tách Nguồn (Chặn Vòng Lặp "AI Học AI")

| Trường `ai_generated` | Vai trò (`dna_role`) | Quy tắc sử dụng |
| :---: | :---: | :--- |
| **`false`** *(Tác phẩm do người thật làm)* | `material` hoặc `hybrid` | **Chuẩn kho V11.** Được đính kèm trực tiếp lên Google Flow cùng logo để kéo chất liệu, ánh sáng và bố cục thật. |
| **`true`** *(Ảnh tạo bởi AI)* | `layout` *(bắt buộc)* | Chỉ ghi nhận khi người dùng yêu cầu học riêng bố cục. Cấm dùng làm ảnh neo chất liệu bề mặt. |

---

## 2. Luồng A — Học DNA Từ 1 Ảnh Người Dùng Gửi

Khi người dùng gửi ảnh kèm *"Học DNA ảnh này"* / *"Học style này"*:
1. **Soi ảnh trực tiếp bằng `read_file`:** Kiểm tra thật/AI, xác định thuộc 1 trong 5 họ (`craft`, `graphic`, `editorial`, `still_life`, `spec`), từ chối nếu là chân dung người chụp thật hoặc nhân vật 3D CGI.
2. **Nạp vào kho:**
   ```bash
   python scripts/dna_vault.py add "<duong_dan_anh>" \
     --name "dna_022_ten_phong_cach" \
     --title "Tên hiển thị tiếng Việt" \
     --family graphic --style-ref "#20" \
     --role hybrid --medium swiss_grid \
     --tags "swiss,grid,editorial" \
     --axes "layout,typography,contrast" \
     --create-dna
   ```
3. **Điền thẻ DNA gọn** tại `library/dna/cards/<slug>.md` (bắt buộc có **Style Lock Block 45–60 từ tiếng Anh** tách màu thành `[primary brand color]` và `[secondary accent]`, mục *Học gì*, *Dùng khi*, *Tránh*).
4. **Cập nhật trang chọn bằng mắt:** Chạy `python scripts/dna_vault.py gallery` và gửi link [`gallery.html`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/gallery.html) + thẻ DNA mới.

---

## 3. Luồng B — Nghiên Cứu & Thu Thập Phong Cách Từ Pinterest Qua Chrome Của Bạn

Hệ thống kết hợp **`cua-driver`** (dùng chính Chrome đang đăng nhập Pinterest của bạn, không tạo profile lạ) + bộ lệnh **`inbox-*`** trong [`scripts/dna_vault.py`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/scripts/dna_vault.py):

### Bước 1 — Mở Chrome tìm theo bộ từ khóa đa họ & đa ngành
1. Dùng `cua-driver` (`list_windows` → `browser_prepare` với `existing_profile` nếu cần) trên cửa sổ Chrome đã đăng nhập Pinterest.
2. Duyệt từng nhóm từ khóa (1 cửa sổ tuần tự, tránh mở nhiều tab cùng lúc để không bị Pinterest giật trang trắng) và trích danh sách URL `/pin/<id>/` qua `page(action="query_dom", css_selector="a[href*='/pin/']")`:
   - **Thủ công (`craft`):** `risograph poster print`, `linocut print poster design`, `letterpress wood type poster`, `cyanotype botanical art print`
   - **Đồ họa hiện đại (`graphic`):** `swiss style poster design`, `japanese poster design minimal`, `bauhaus exhibition poster`, `typographic poster design`
   - **Minh họa biên tập (`editorial`):** `conceptual editorial illustration magazine`, `editorial illustration grain texture`, `ligne claire illustration poster`
   - **Tĩnh vật dàn dựng (`still_life`):** `still life set design colorful`, `product still life photography hard shadow color backdrop`, `minimalist sculptural still life editorial`
   - **Thông số & sơ đồ (`spec`):** `editorial infographic poster design`, `vintage patent diagram poster`, `modern grid spec poster`

### Bước 2 — Tải vào vùng đệm `library/dna/inbox/` & gắn cờ lọc AI
```bash
python scripts/dna_vault.py inbox-fetch <pin_url_1> <pin_url_2> ... \
  --query "swiss style poster design" --family graphic
```
- CLI tự tải ảnh chất lượng gốc (`/originals/`), lấy tên miền nguồn (`behance.net`, `artfinder.com`, website họa sĩ...) và tự gắn cờ `ai_flags` nếu phát hiện từ khóa/tên miền AI.
- Thư mục `library/dna/inbox/` đã nằm trong `.gitignore` nên không làm bẩn repo.

### Bước 3 — Dựng bảng liên hệ (Contact Sheet) & Soi bằng mắt
```bash
python scripts/dna_vault.py inbox-sheet --cols 5 --rows 4 --cell 300
```
- Mở `_sheet_01.jpg`, `_sheet_02.jpg`... bằng `read_file` để lọc nhanh bằng mắt:
  - **Loại ngay:** ảnh có người chụp thật, nhân vật 3D CGI, ảnh AI mịn nhựa, mẫu quảng cáo bán hàng/Shopee, ảnh chữ rác.
  - **Ưu tiên giữ:** tác phẩm rõ nguồn họa sĩ/studio, bố cục sạch, ánh sáng/vật liệu thật, ứng dụng được sang đa ngành.

### Bước 4 — Nạp chính thức, Dọn Inbox & Xây lại Gallery
```bash
# Nạp ảnh đã chốt thành DNA chính thức
python scripts/dna_vault.py inbox-promote <id> \
  --name "dna_022_..." --title "..." --family graphic --style-ref "#20" \
  --role hybrid --medium swiss_grid --tags "..." --axes "..."

# Từ chối các ứng viên còn lại (xóa file ảnh nhưng lưu pin_id để lần sau không tải trùng)
python scripts/dna_vault.py inbox-reject <id1> <id2> --reason "ai_or_off_style"

# Xuất lại trang gallery để chọn phong cách bằng mắt
python scripts/dna_vault.py gallery
```

---

## 4. Phối Trộn Tham Chiếu Cho Google Flow (`fusion-args`)
Khi cần ghép nhanh 1 ảnh DNA mẫu + 1 file Logo hãng lên Google Flow:
```bash
python scripts/dna_vault.py fusion-args dna_015_monochrome_sunlight_stilllife library/brands/manulife/logo_flow_whitebg.png
```
CLI tự động in đường dẫn ảnh đính kèm, trích sẵn **Style Lock Block** và cảnh báo ngay nếu có ảnh `ai_generated: true`.
