# CỔNG CHẤT LƯỢNG, MẬT ĐỘ CHỮ "VỪA ĐỦ" & SỬA ẢNH (`guides/quality_gate.md` · V11)

Bộ tiêu chuẩn kiểm định duy nhất của **Visual DNA Studio V11** — ngăn cả 2 lỗi: **"mùi AI công nghiệp / nhồi tường chữ"** lẫn **"poster trống rỗng thiếu thông tin"**.

---

## 1. Chống "Mùi AI" Bằng Thẩm Mỹ & Ngôn Ngữ Khẳng Định

### A. Những Thứ Tuyệt Đối Không Để Lọt Vào Ảnh
- **Người chụp ảnh thật & Nhân vật 3D CGI:** Cấm hoàn toàn chân dung, bàn tay tả thực, tượng đất sét/3D nhựa bóng. *(Cho phép: tĩnh vật đồ vật chụp studio không có người; nhân vật vẽ tay phẳng 2D tối giản khi thật sự hợp câu chuyện.)*
- **Motif AI sáo mòn:** Phố đêm ướt mưa cam-xanh (*teal & orange*), tia sáng *god rays*, bụi phát sáng, bề mặt nhựa phản quang bóng đều, bố cục đối xứng 100% kiểu template hàng loạt.
- **Ẩn dụ ngành bảo hiểm cũ rích:** Khiên sáng, ô che mưa, đôi tay ôm trái tim/ngôi nhà *(xem kho ẩn dụ thay thế tại [`industries/life_insurance/playbook.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/industries/life_insurance/playbook.md))*.

### B. Nguyên Tắc Viết Prompt Khẳng Định (*Positive Framing*)
- **Cấm từ khóa rác (*Prompt Poison*):** `masterpiece`, `exquisite`, `breathtaking`, `stunning`, `gorgeous`, `hyper-detailed`, `8K ultra-detailed`, `cinematic lighting`, `trending on artstation`, `unreal engine`, `octane render`.
- **Không nhồi chuỗi phủ định dài ở đầu prompt** (như `strictly zero humans, no hands, no people, zero 3D CGI`): vừa tốn 15–20 từ quý giá, vừa dễ khiến model ảnh liên tưởng ngược tới chính từ `humans`/`hands`. Thay vào đó, mô tả rõ ràng chủ thể vật thể/kiến trúc, 1 chất liệu thật, 1 hướng sáng vật lý và 2 chi tiết bề mặt thật — luật cấm người/3D được kiểm ở Cổng 8/8 và Soi ảnh sau render.

---

## 2. Kỷ Luật Mật Độ Nội Dung "Vừa Đủ" (4 Chế Độ Theo Tỷ Lệ Khung)

> **Quy tắc vàng V11:** Chọn mật độ chữ theo đúng **tỷ lệ khung hình và mục đích**: ảnh vuông `1:1` / dọc ngắn `4:5` mặc định đi theo **Chế độ Cân Bằng** (`35–65 từ VN`), còn **Poster đơn dọc `9:16` giới thiệu trọn sản phẩm** dùng **Chế độ Poster Dọc Thông Số (`80–115 từ VN`, chia 4 tầng mạch lạc)**. Điều kiện dài, ngoại lệ và lưu ý pháp lý vẫn đẩy xuống Caption đi kèm.

| Chế độ | Khi nào dùng | Trần chữ tiếng Việt trên ảnh | Độ dài Prompt EN | Cấu trúc thị giác khuyên dùng |
| :--- | :--- | :---: | :---: | :--- |
| **Tối Giản (*Editorial Hero*)** | Tuyên ngôn thương hiệu, ảnh Tĩnh vật, **Khung 1 (`01/04`) của Bộ 4 ảnh**. | **20–40 từ VN** | **115–165 từ** | Logo + 1 Tiêu đề sắc (2 tầng màu) + 1 câu dẫn ngắn hoặc 1 con số neo + Chủ thể giàu khoảng thở. |
| **Cân Bằng (*Balanced Story* — Mặc định `1:1` / `4:5`)** | Hầu hết ảnh đơn `4:5` và **Khung 2–4** kể chuyện/giáo dục/giới thiệu sản phẩm. | **35–65 từ VN** | **140–205 từ** | Logo + Tiêu đề 2 tầng + **tối đa 2–3 ý ngắn có mũi tên chốt `→`** + **2–4 nhãn gắn trực tiếp vào vật thể (*Diegetic Labels*)** + Chân trang gọn. |
| **Thông Số Ngắn (*Compact Spec* `1:1` / `4:5`)** | Thẻ tóm tắt quyền lợi trên khung vuông/ngắn để khách lưu xem nhanh. | **55–80 từ VN** | **165–225 từ** | Lưới Swiss 2–3 cột, Lưới tọa độ sáng (`#39`), Thẻ 3 hộp tối đa 1 dòng/hộp, hoặc Blueprint có 3 đường gióng `☑`. |
| **Poster Dọc Thông Số (*Tall Spec* `9:16`)** | **1 Poster dọc `9:16`** (Zalo / Stories / Tờ rơi số) cần chở trọn quyền lợi sản phẩm trong 1 khung duy nhất. | **80–115 từ VN** *(chia đều 4 tầng, mỗi dòng 5–8 từ, cấm viết đoạn văn)* | **195–265 từ** | 4 tầng dọc thoáng mắt: Header + Hero con số neo → Trục mốc/sơ đồ trực quan → 3 thẻ/khối thông số gọn (`01/02/03`) → Chân trang gọn. |

---

## 3. Mười Hai Công Thức Tiêu Đề Có Sức Nặng Đa Ngành

1. **Định danh + Con số định vị:** *"XANH PHÚ QUÝ · ĐÓNG NGẮN 5 NĂM, BẢO VỆ ĐẾN TUỔI 99"*
2. **Thừa nhận ngược rồi lật kèo:** *"Khỏe mạnh, tập đều mỗi tuần — rủi ro có chừa ai không?"*
3. **Điểm mù / Bài toán tiền thật:** *"Bảo hiểm y tế trả 80%... nhưng 20% còn lại là bao nhiêu?"*
4. **Tuyên ngôn đảo chiều:** *"Thẻ sức khỏe không ngăn bạn ốm. Nó ngăn hóa đơn làm chao đảo cả nhà."*
5. **Đối nghịch thói quen:** *"Chi tiêu theo cảm hứng hay có sẵn một quỹ dự phòng không chạm tới?"*
6. **Tương phản nhận thức ngắn:** *"CHƯA CẦN ĐÂU — CHO ĐẾN NGÀY KHÔNG MUA ĐƯỢC NỮA."*
7. **Mốc thời gian cụ thể:** *"10 năm giữ kỷ luật, mở ra một quỹ tự chủ dài hạn."*
8. **Đạt kết quả không chịu đánh đổi:** *"Rút dòng tiền linh hoạt — vẫn giữ trọn quyền lợi dài hạn."*
9. **Định danh trúng đối tượng:** *"Tấm đệm tài chính gọn gàng cho người gánh vác gia đình."*
10. **Biến nhỏ thành lớn:** *"Một khoản trích nhỏ mỗi tháng, giữ trọn kế hoạch 18 năm của con."*
11. **Câu hỏi thức tỉnh:** *"Nếu thu nhập tạm dừng 6 tháng, chi phí cố định ai trả?"*
12. **Khác biệt quy trình/cơ chế:** *"1 thẻ điện tử — bảo lãnh trực tiếp, không phải gom trước tiền mặt."*

---

## 4. Cổng Kiểm Duyệt Prompt 8/8 (*Pre-Flight Gate*)

Chỉ xuất `MASTER_PROMPTS.md` khi đạt đủ 8/8:

| # | Tiêu chí | Điều kiện ĐẠT |
| :-: | :--- | :--- |
| 1 | **Đúng luật hình người & ẩn dụ** | Không mô tả người chụp thật, bàn tay tả thực hay nhân vật 3D CGI; không dùng khiên/ô/tim/nhà sáo mòn cho bảo hiểm. |
| 2 | **1 họ · 1 công thức rõ ràng** | Bám đúng 1 công thức trong [`guides/styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/styles.md) hoặc 1 thẻ DNA trong `library/dna/`, không trộn lộn 3–4 trường phái. |
| 3 | **Chi tiết vật lý thật** | Có 1 hướng sáng rõ ràng + tối thiểu 2 dấu hiệu chất liệu/in ấn/ảnh phim thật (hạt giấy, hạt phim 35mm, vân khắc, lưới tọa độ...). |
| 4 | **Sạch định dạng & Khẳng định** | Thuần tiếng Anh trong khối ` ```text `, không `--ar`/`--v`/`[placeholder]`, không từ *Prompt Poison*, không chuỗi phủ định `strictly zero humans...`. |
| 5 | **Đúng độ dài & Mật độ vừa đủ** | Khớp trần từ VN theo tỷ lệ khung (`20–40` / `35–65` / `55–80` / `80–115` cho `9:16`) và độ dài prompt (`115–265 từ EN`); chữ tiếng Việt trong `""` đúng 100% dấu thanh. |
| 6 | **Logo đúng hãng & khóa hình** | Đính kèm `library/brands/<brand>/logo_flow_whitebg.png` và dùng nguyên văn **Logo Lock Phrase** trong `brand.md`. |
| 7 | **Bảng màu & Tương phản chữ** | Tối đa 3–5 sắc khớp màu hãng; tách rõ tiêu đề chính – chữ phụ bằng 2 sắc tương phản hoặc độ lớn; thu nhỏ `100×100px` vẫn đọc ngay ý chính. |
| 8 | **Tuân thủ ngành & có Caption** | Với Bảo hiểm Nhân thọ: qua đủ 5 mục tuân thủ tại [`industries/life_insurance/playbook.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/industries/life_insurance/playbook.md) và có Caption Facebook đi kèm. |

---

## 5. Soi Ảnh Sau Render & Vòng Sửa Ảnh Trả Về

Khi mở ảnh sinh ra từ Google Flow bằng `read_file`, kiểm 5 điểm: **(1) Chất liệu có thật hay còn bóng AI? · (2) Dấu tiếng Việt ở cả chữ nhỏ có đúng 100%? · (3) Logo có giữ nguyên tỷ lệ & màu gốc? · (4) Có quá dày chữ trên màn hình điện thoại? · (5) Có vô tình lọt người thật / 3D CGI?**

Chọn đúng 1 chế độ sửa và trả về **4 mục cực gọn + duy nhất 1 prompt đầy đủ đã vá**:
- **`LOCAL_REPAIR`:** Đúng hướng và có gu, chỉ lỗi cục bộ (sai 1 dấu tiếng Việt, logo hơi lệch, bề mặt hơi bóng) → vá đúng mệnh đề gây lỗi.
- **`REBUILD`:** Đẹp kỹ thuật nhưng ý tưởng nhạt, ẩn dụ cũ hoặc bố cục lặp khuôn → đổi ẩn dụ hoặc cấu trúc khung.
- **`STYLE_PIVOT`:** Đổi sang họ thẩm mỹ khác → gợi ý 3 lựa chọn thuộc 3 họ khác nhau (kèm mã DNA trong `gallery.html`) rồi viết lại.
