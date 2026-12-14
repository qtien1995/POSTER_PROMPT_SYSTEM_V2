# Anti-AI-Slop Filter, Copywriting Ngắn & Vòng Sửa Ảnh Trả Về (V10.0)

Bộ gác cổng chất lượng toàn diện của **Tactile Craft & Visual DNA Studio V10.0** — chặn "mùi AI" theo ngữ cảnh ngay từ khâu viết prompt, rút gọn tiêu đề đọc hiểu trong 1.5 giây và chuẩn hóa vòng sửa ảnh trả về từ **Google Flow (Nano Banana 3)**.

---

## 1. Lọc "Mùi AI" Theo Ngữ Cảnh (*Contextual Anti-Slop*)

### A. Motif Sáo Mòn Cần Tránh Khi Đặt Sai Ngữ Cảnh
- **Phố đêm ướt mưa + bokeh cam-xanh (*teal & orange*):** Công thức ảnh AI lặp lại quá nhiều, tối tăm và dễ gây cảm giác giả.
- **Ẩn dụ nghĩa đen lặp lại hoặc gây phản cảm:** Dán vết nứt vàng lên mũ bảo hiểm/xe cộ/đồ vật không liên quan để nói về "phục hồi" *(chỉ giữ vân men rạn tự nhiên khi đề bài thật sự nói về gốm thủ công truyền thống)*; cảnh tai nạn/vật vỡ nát cho ngành bảo hiểm; bàn tay phát sáng nâng quả cầu; tia sáng *god rays* và bụi sáng lơ lửng vô cớ.
- **Bề mặt nhựa 3D CGI (*glossy plastic / claymation sheen*):** Giọt nước đều tăm tắp, ánh sáng phản quang mượt không có nguồn chiếu thật, đối xứng gương vô hồn.
- **Người chụp ảnh thật & Nhân vật 3D CGI:** Tuyệt đối cấm. *(Chỉ cho phép nhân vật vẽ tay / cắt giấy tối giản 2D khi phù hợp cốt truyện.)*

### B. Từ Khóa Độc Hại Cần Cấm Trong Prompt (*Prompt Poison*)
Không đưa các tính từ tung hô mơ hồ này vào prompt viết mới:
- `masterpiece`, `exquisite`, `breathtaking`, `stunning`, `gorgeous`, `hyper-detailed`, `8K ultra-detailed`, `photorealistic perfection`
- `cinematic lighting` *(thay bằng hướng sáng vật lý rõ: ví dụ `soft upper-left raking studio light`)*
- `award-winning`, `trending on artstation`, `unreal engine`, `octane render`, `poetic storytelling`, `deep emotional warmth`

### C. Lỗi Chữ Chết Người Trên Google Flow
- **Nhồi danh sách 3–6 dòng bullet dài vào 1 tấm poster:** Model dễ dán font UI kiểu Roboto/Arial và lỗi dấu tiếng Việt ở cỡ nhỏ → thay bằng **1 tiêu đề + 1 dòng phụ ngắn**, hoặc tách thành **Carousel 4 khung đồng bộ**.
- **Không quy định chất liệu chữ:** Luôn ghi rõ chữ cắt từ giấy, vẽ cọ gouache, khắc mộc bản, in Riso hay thêu chỉ để chữ ăn liền vào bề mặt tranh.
- **Bắt AI tự bịa logo hãng:** Nếu không truyền file logo chính thức trong `assets/`, luôn chừa 1 góc khoảng thở sạch để dán logo thật sau.

---

## 2. Mười Công Thức Tiêu Đề Ngắn (< 10 Từ — Đọc Hiểu Trong 1.5 Giây)

Áp dụng cho **mọi ngành nghề** để giữ chữ cực gọn cho Google Flow nhưng vẫn sắc bén:

| # | Công thức tiêu đề | Cấu trúc áp dụng đa ngành |
| :-: | :--- | :--- |
| 1 | **Tương phản nhận thức (*Paradox Hook*)** | *"CHƯA CẦN ĐÂU."* / *"NGON KHÔNG CẦN CẦU KỲ."* |
| 2 | **Đạt kết quả mà không chịu nỗi đau** | *"Tỉnh táo cả ngày — không cần uống gấp đôi."* |
| 3 | **Biến nhỏ thành lớn** | *"Mười phút mỗi sáng, đổi trọn một năm đọc."* |
| 4 | **Dứt điểm cũ — Bắt đầu mới** | *"Bớt vội một nhịp. Thêm trọn hương trà."* |
| 5 | **Định danh trúng đối tượng** | *"Góc làm việc gọn cho người hay di chuyển."* |
| 6 | **Khác biệt độc bản** | *"Hạt rang mộc trong ngày — không pha phụ gia."* |
| 7 | **Câu hỏi thức tỉnh (*What-If*)** | *"ĐỢI DƯ RỒI MỚI BẮT ĐẦU?"* |
| 8 | **Mốc thời gian cụ thể** | *"7 ngày thử lọc giấy — vị cà phê khác hẳn."* |
| 9 | **Không bao giờ lặp lại bất tiện** | *"Không còn lo hụt hơi giữa chừng hành trình."* |
| 10 | **Trọn gói tinh gọn** | *"Một hộp nhỏ — đủ vị cho cả buổi chiều."* |

---

## 3. Cổng Kiểm Duyệt Prompt Trước Khi Giao (*Pre-Flight 8-Point Gate*)

| # | Tiêu chí kiểm tra | Điều kiện ĐẠT (Pass) |
| :-: | :--- | :--- |
| 1 | **Đúng luật hình người** | 0 người chụp ảnh thật, 0 nhân vật/bàn tay 3D CGI (chỉ cho phép nhân vật vẽ tay/cắt giấy 2D khi cần). |
| 2 | **Độ dài chuẩn Flow** | Nằm gọn trong **100–160 từ tiếng Anh** (ghép `Style Lock Block` + chủ thể & chữ). |
| 3 | **Sạch định dạng** | Không lẫn `--ar`, `--v`, `--style raw`, `[placeholder]`, không có từ trong mục *Prompt Poison*. |
| 4 | **Chất liệu đơn nhất** | Chọn rõ 1 chất liệu thủ công thật (từ [`guides/craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md) hoặc thẻ DNA), không trộn 3–4 trường phái. |
| 5 | **Khuyết điểm thủ công** | Có ít nhất **2 khuyết điểm thủ công** cụ thể phá cảm giác nhựa/phẳng số. |
| 6 | **Ánh sáng & Khoảng thở** | Nêu rõ 1 hướng sáng hợp lý + chừa 35–45% khoảng thở đặt chữ và góc cho logo. |
| 7 | **Bảng màu kỷ luật** | Giới hạn **3–5 sắc giấy/mực** khớp màu thương hiệu của dự án (không dính màu thương hiệu cũ). |
| 8 | **Chữ gọn & Test 100px** | Tối đa **1 tiêu đề (<10 từ) + 1 dòng phụ ngắn** trong `""` (100% đúng dấu tiếng Việt), hòa chất liệu, không bullet dài; hình dung thu nhỏ về `100×100px` trên điện thoại vẫn thấy rõ tiêu đề & trọng tâm. |

---

## 4. Checklist Soi Ảnh Thực Tế (*Post-Render Visual Audit*)

Áp dụng mỗi khi mở ảnh tạo trực tiếp hoặc ảnh nháp người dùng gửi về từ Google Flow bằng `read_file`:
1. **Test 3 giây (Che chữ):** Nhìn riêng hình trong 3 giây — có hiểu ngay cảm xúc cốt lõi và thấy rõ chất giấy/mực/cọ thật không, hay còn bóng nhựa AI?
2. **Test ánh sáng & bóng đổ:** Các lớp giấy cắt / vật thể có đổ bóng cùng 1 hướng vật lý hợp lý không?
3. **Test hình người:** Không có gương mặt/bàn tay tả thực hay 3D CGI lọt vào khung hình.
4. **Test dấu tiếng Việt:** Soi từng ký tự và dấu thanh (`á, à, ả, ã, ạ, ă, â, đ, ê, ô, ơ, ư`) — sai dù 1 dấu là **FAIL**.
5. **Test độ hòa chữ & Test thu nhỏ 100px:** Chữ có ăn cùng chất liệu tranh không, không bị font hệ thống dán đè và còn đọc tốt trên màn hình điện thoại?
6. **Test ngữ cảnh & khoảng trống logo:** Không có chi tiết nhạy cảm/phản cảm; góc chừa logo đủ thoáng.

---

## 5. Quy Trình Sửa Ảnh Trả Về (*Returned-Image Feedback Loop*)

Chỉ kích hoạt khi người dùng gửi ảnh đã tạo từ Google Flow (hoặc ảnh sinh thử tại chỗ) quay lại để chỉnh sửa:

### Chọn 1 trong 3 chế độ sửa
- **`LOCAL_REPAIR` (Vá cục bộ):** Ý tưởng và chất liệu đã đúng hướng, chỉ lỗi thực thi (chữ nhỏ/sai dấu, vùng chữ chật, vật thể hơi nhựa, bóng đổ lệch, dính thừa chữ lạ). → Giữ nguyên cốt lõi prompt, chỉ vá đúng mệnh đề gây lỗi.
- **`REBUILD` (Làm lại hướng mới):** Ảnh mượt về kỹ thuật nhưng ý tưởng không truyền đúng cảm xúc, nhìn quá AI hoặc người dùng không thích tinh thần tổng thể. → Đổi ẩn dụ, bố cục hoặc chất liệu mới.
- **`STYLE_PIVOT` (Đổi chất liệu):** Khi người dùng yêu cầu giữ nguyên nội dung nhưng đổi sang chất liệu khác → đề xuất nhanh **3 hướng chất liệu** (ghi rõ: *Cảm giác / Vì sao hợp / Sửa được gì so với ảnh hiện tại* + chọn 1 hướng mạnh nhất) trước khi viết prompt cuối.

### Khuôn Phản Hồi Bắt Buộc Khi Sửa Ảnh (`LOCAL_REPAIR` / `REBUILD`)
Trình bày cực gọn gồm đúng 4 phần, rồi xuất **DUY NHẤT 1 bản prompt đầy đủ đã vá** (không bắn nhiều phiên bản gây rối):
1. **Lỗi chính:** Tối đa 3 lỗi tác động mạnh nhất nhìn thấy trên ảnh thật.
2. **Nguyên nhân trong prompt:** Chỉ rõ mệnh đề nào thiếu, yếu hoặc mâu thuẫn.
3. **Hướng sửa:** `LOCAL_REPAIR` hoặc `REBUILD`.
4. **Prompt đã sửa (1 khối ` ```text ` duy nhất 100–160 từ):** Sẵn sàng copy dán lại ngay vào Google Flow.
