# BRIEF DỰ ÁN — QUYỀN LỢI THẺ SỨC KHỎE DAIICHI LIFE (CHĂM SÓC SỨC KHỎE TOÀN CẦU 24/7)

- **Trạng thái:** **HOÀN TẤT 4/4 KHUNG (`01/04 → 04/04`, `1:1`)** — Phương án 5 (`#04 Matte Editorial Gouache`, Mode 3). Tất cả 4 ảnh + bản xem trước lưới `2×2` Facebook đã ghép logo chính thức 2026 chuẩn từng pixel và soi kiểm chứng trong `samples/`.
- **Chế độ vận hành hiện tại:** `HYBRID` (`image-generator` + ghép logo gốc PNG bằng Python cho `samples/` và xuất prompt đồng bộ tại [`MASTER_PROMPTS.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/jobs/DAIICHI_CHAM_SOC_SUC_KHOE_24_7/MASTER_PROMPTS.md)).
- **Nguồn xác thực trực tiếp (đã tải & đối chiếu toàn văn):**
  - Trang sản phẩm chính thức: `https://daiichilife.com.vn/bao-ve-va-cham-soc-suc-khoe-6/bao-hiem-cham-soc-suc-khoe-toan-cau-24-7-2755`
  - Brochure chính thức bản nhận diện mới (08/2026): [`Brochure_CSSK_Toan_Cau_247_0826.pdf`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/jobs/DAIICHI_CHAM_SOC_SUC_KHOE_24_7/assets/Brochure_CSSK_Toan_Cau_247_0826.pdf)
  - Tóm tắt Quy tắc & Điều khoản (QĐ số `373/GD/Dai-ichi/2025`): [`Tom_Tat_QTDK_CSSK_Toan_Cau_247.pdf`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/jobs/DAIICHI_CHAM_SOC_SUC_KHOE_24_7/assets/Tom_Tat_QTDK_CSSK_Toan_Cau_247.pdf)

---

## 1. Nhận Diện Thương Hiệu & Logo Chính Thức (`assets/`)

- **Nhận diện mới từ 01/04/2026:** Tên gọi **Daiichi Life** (bỏ dấu gạch nối `-`), bỏ logo đỏ cũ, chuyển sang biểu tượng **lăng kính cánh buồm 4 sắc Xanh Dương** + chữ đen.
- **Bảng màu nhận diện chuẩn:**
  - Primary Brand Colors: Navy đậm `#000064`, Xanh Royal `#1746FF`
  - Secondary Accents: Xanh Azure `#0091FF`, Xanh Cyan `#4EDAFF`
  - Nền hài hòa: Giấy kem ấm / Trắng ngà / Giấy kỹ thuật xanh nhạt tùy phong cách chốt ở Bước 2.
- **File Logo đã kiểm chứng qua `read_file`:**
  - Bản nền trắng có khoảng lề an toàn *(khuyên dùng làm Reference Image #1 trên Google Flow để tránh lỗi flatten kênh trong suốt)*: [`daiichi_logo_official_whitebg.png`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/jobs/DAIICHI_CHAM_SOC_SUC_KHOE_24_7/assets/daiichi_logo_official_whitebg.png)
  - Bản gốc trong suốt & vector: [`daiichi_logo_official.png`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/jobs/DAIICHI_CHAM_SOC_SUC_KHOE_24_7/assets/daiichi_logo_official.png) · [`daiichi_logo_official.svg`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/jobs/DAIICHI_CHAM_SOC_SUC_KHOE_24_7/assets/daiichi_logo_official.svg)
- **Quy tắc khóa hình khối logo (đã kiểm chứng thực tế sau vòng `LOCAL_REPAIR`):** Biểu tượng bên trái là **1 khối lăng kính tam giác cong liền khít 4 mảng màu xanh dương hướng phải (không khe hở)** đứng cạnh chữ đen `Daiichi Life`; tuyệt đối không mô tả bằng từ `layered`, `sail` hay `wave` để tránh AI tách logo thành nhiều lá sóng xếp chồng.

---

## 2. Dữ Liệu Quyền Lợi Đã Kiểm Chứng (Brochure 08/2026)

| Hạng mục quyền lợi | Cơ Bản (Prime) · Phổ Thông (Classic) · Đặc Biệt (Superior) | Cao Cấp (Elite) · Thịnh Vượng (Super Elite) | Điểm đắt giá / Điều kiện chính |
| :--- | :--- | :--- | :--- |
| **Hạn mức tối đa / mỗi Bệnh hoặc Thương tật** | `150 triệu` · `300 triệu` · `600 triệu` | `1 tỷ` · **`2 tỷ`** | Tính riêng theo **từng Bệnh/Thương tật** suốt thời gian tham gia; phạm vi nội trú **Toàn cầu**; đồng chi trả chọn `0% / 20% / 30%`. |
| **Tiền phòng thường & ICU (tối đa 100 ngày/bệnh/năm)** | Phòng: `750k / 1,5tr / 2,5tr` · ICU: `1,05tr / 2,1tr / 3,15tr` | Phòng: `3tr / 6tr` · ICU: `5,25tr / Chi phí thực tế` | Giường người thân chăm bé `<18 tuổi` đến `1,25tr/ngày` (10 ngày/năm); điều dưỡng tại nhà đến `750k/ngày` (30 ngày/năm). |
| **Phẫu thuật nội trú & Chi phí nội trú khác** | Phẫu thuật/ca: `12,5tr / 25tr / 50tr` (năm: `25tr / 50tr / 100tr`) · Khác: `10tr / 20tr / 40tr` | Phẫu thuật/ca: `75tr / 125tr` (năm: `150tr / 250tr`) · Khác: `60tr / 100tr` | Tích hợp sẵn phẫu thuật trong ngày (`đến 25tr`), chạy thận (`5tr–25tr`), cấp cứu tai nạn (`đến 15tr`), xe cấp cứu (`thực tế` từ Cao Cấp). |
| **Điều trị Ung thư & Cấy ghép bộ phận** | Miễn dịch/trúng đích: `10tr / 20tr / 40tr/năm` · Cấy ghép: `75tr / 150tr / 300tr` | Miễn dịch/trúng đích: `60tr / 100tr/năm` · Cấy ghép: `500tr / 1 tỷ` | Hóa trị & xạ trị theo **chi phí thực tế**; cấy ghép (thận, tim, gan, tủy xương) chi trả cả **người nhận & người hiến** (tối đa 50% cho người hiến). |
| **Bẩm sinh/di truyền & Biến chứng thai sản** | Cơ Bản: Không áp dụng · Phổ Thông `15tr` · Đặc Biệt `25tr` | Cao Cấp `35tr` · Thịnh Vượng `55tr` | Áp dụng từ gói Phổ Thông trở lên; bẩm sinh tính suốt thời gian tham gia, biến chứng thai sản tính theo mỗi lần mang thai. |
| **Quyền lợi chọn thêm (Phạm vi Việt Nam)** | Ngoại trú: `5tr / 10tr/năm` (từ Phổ Thông) · Nha khoa: Không áp dụng | Ngoại trú: `15tr / 25tr/năm` (`đến 6,5tr/lần`) · Nha khoa: `10,5tr / 17,5tr/năm` | Ngoại trú gồm cả Y học thay thế (`đến 6,5tr/năm`); Nha khoa gồm cạo vôi răng (`1tr–1,5tr/năm`) & điều trị nha khoa bệnh lý thực tế. |
| **Độ tuổi, Thời gian chờ & Bảo lãnh** | Tham gia: `30 ngày – 65 tuổi` (Nội trú), `30 ngày – 60 tuổi` (Ngoại trú & Răng) | Bảo vệ đến **`75 tuổi`** (Nội trú) · `65 tuổi` (Ngoại trú & Răng) | Chờ **`0 ngày`** Tai nạn · **`30 ngày`** bệnh thường · **`90 ngày`** bệnh đặc biệt; bảo lãnh qua thẻ vật lý hoặc **Daiichi Connect**. |

---

## 3. Đề Xuất Chế Độ Mật Độ Thông Tin & Dàn Ý Nội Dung (Chờ Duyệt Nhịp 1)

- **Chế độ khuyến nghị:** **Mode 2 (*Storytelling & Annotated Diagram*)** kết hợp **Mode 3 (*Product Spec Card / Technical Blueprint*)** — đủ số liệu xác thực để người xem dừng đọc, lưu lại và hỏi tư vấn.
- **4 trụ cột nội dung dự kiến (chạy trọn 4 khung nếu làm bộ 4 ảnh, hoặc nén gọn 3 hộp thông số nếu làm 1 ảnh đơn):**
  1. **Trụ cột 1 — Toàn cảnh & Khác biệt cốt lõi:** *"THẺ SỨC KHỎE TOÀN CẦU 24/7 · TỐI ĐA 2 TỶ / MỖI BỆNH"* — 5 chương trình linh hoạt (`150tr → 2 tỷ`), tính hạn mức riêng cho **từng Bệnh/Thương tật**, phạm vi Toàn cầu, bảo vệ đến 75 tuổi, chọn đồng chi trả `0% / 20% / 30%`.
  2. **Trụ cột 2 — Nội trú, Phòng bệnh & Phẫu thuật:** *"NẰM VIỆN AN TÂM TỚI 100 NGÀY · PHÒNG ĐẾN 6 TRIỆU/NGÀY"* — Phòng thường đến `6tr/ngày`, ICU đến **chi phí thực tế**, phẫu thuật nội trú đến `125tr/ca` (`250tr/năm`), giường người thân chăm bé `<18 tuổi` + điều dưỡng tại nhà.
  3. **Trụ cột 3 — Quyền lợi Điều trị Đặc biệt:** *"UNG THƯ, CẤY GHÉP & BIẾN CHỨNG · CHI TRẢ CẢ PHÁC ĐỒ TIÊN TIẾN"* — Hóa trị/xạ trị thực tế + miễn dịch & trúng đích đến `100tr/năm`; cấy ghép nội tạng đến `1 tỷ` (cả người nhận & người hiến); bẩm sinh & biến chứng thai sản đến `55tr`.
  4. **Trụ cột 4 — Tùy chọn mở rộng & Minh bạch điều khoản:** *"MỞ RỘNG NGOẠI TRÚ · NHA KHOA & BẢO LÃNH TOÀN CẦU"* — Ngoại trú đến `25tr/năm` (Tây y + Y học thay thế), Nha khoa đến `17,5tr/năm`, thời gian chờ `0 / 30 / 90 ngày`, bảo lãnh trực tiếp qua thẻ **Daiichi Connect**.
- **Điều cấm kỵ:** Không người chụp thật / không 3D CGI; không dùng logo đỏ cũ `Dai-ichi Life` có dấu gạch nối; không hình ảnh giường bệnh u ám, ống tiêm, tai nạn; không cam kết sai điều khoản loại trừ.
