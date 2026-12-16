# Anti-AI-Slop Filter, Copywriting Giàu Sức Hút & Vòng Sửa Ảnh Trả Về (V10.5)

Bộ gác cổng chất lượng toàn diện của **Tactile Craft & Visual DNA Studio V10.5** — chặn cả hai thái cực **"mùi AI nhựa / tường chữ rối"** lẫn **"poster trống trải tiết kiệm thông tin vô hồn"**, cung cấp **15 công thức tiêu đề kéo mắt đa ngành** và chuẩn hóa vòng sửa ảnh trả về từ **Google Flow (Nano Banana 3)**.

---

## 1. Lọc "Mùi AI" & Chống Poster Nhạt Theo Ngữ Cảnh (*Contextual Anti-Slop*)

### A. Motif Sáo Mòn & Lỗi Bố Cục Cần Tránh
- **Phố đêm ướt mưa + bokeh cam-xanh (*teal & orange*):** Công thức ảnh AI lặp lại quá nhiều, tối tăm và dễ gây cảm giác giả.
- **Ẩn dụ nghĩa đen lặp lại hoặc gây phản cảm:** Dán vết nứt vàng lên mũ bảo hiểm/xe cộ/đồ vật không liên quan để nói về "phục hồi" *(chỉ giữ vân men rạn tự nhiên khi đề bài thật sự nói về gốm thủ công)*; cảnh tai nạn/vật vỡ nát cho ngành bảo hiểm; bàn tay phát sáng nâng quả cầu; tia sáng *god rays* và bụi sáng lơ lửng vô cớ.
- **Bề mặt nhựa 3D CGI (*glossy plastic / claymation sheen*):** Giọt nước đều tăm tắp, nhân vật 3D mượt như tượng đất sét bóng, ánh sáng phản quang mượt không có nguồn chiếu thật, đối xứng gương vô hồn.
- **Poster trống trải, tiết kiệm thông tin & khẩu hiệu chung chung (*Empty Decorative Poster*):** Bỏ trống >25% đầu ảnh không có logo/nhãn biên tập, chỉ dán vỏn vẹn tên sản phẩm + 1 câu thơ chung chung không có con số hay lợi ích thật, hoặc hình minh họa chỉ để trang trí rời rạc không giúp người xem hiểu thêm về sản phẩm.
- **Người chụp ảnh thật & Nhân vật 3D CGI:** Tuyệt đối cấm. *(Chỉ cho phép nhân vật vẽ tay / cắt giấy phẳng 2D hoặc hình giải phẫu tuyến nét bản vẽ kỹ thuật khi phù hợp đề bài.)*

### B. Từ Khóa Độc Hại Cần Cấm Trong Prompt (*Prompt Poison*)
Không đưa các tính từ tung hô mơ hồ này vào prompt viết mới:
- `masterpiece`, `exquisite`, `breathtaking`, `stunning`, `gorgeous`, `hyper-detailed`, `8K ultra-detailed`, `photorealistic perfection`
- `cinematic lighting` *(thay bằng hướng sáng vật lý rõ: ví dụ `soft upper-left raking studio light` hoặc `crisp even technical drafting illumination`)*
- `award-winning`, `trending on artstation`, `unreal engine`, `octane render`, `poetic storytelling`, `deep emotional warmth`

### C. Kỷ Luật Mật Độ Chữ, Nhãn Trong Tranh & Logo Theo 3 Chế Độ
Model hiện đại (Google Flow / Nano Banana 3) render dấu tiếng Việt rất sắc nét khi bố cục có **phân khu rõ ràng** — vì vậy không còn bóp nghẹt mọi poster vào 20–40 từ, mà kiểm soát chính xác theo **3 Chế độ Mật độ Thông tin**:

| Chế độ thông tin | Trần chữ Việt & Độ dài Prompt | Quy tắc cấu trúc để chữ luôn sắc nét, 0 vỡ dấu |
| :--- | :--- | :--- |
| **Mode 1 — *Editorial Hook*** | **30–55 từ VN** · Prompt **130–185 từ** | 1 Tiêu đề 2 tầng có sức nặng (phối 2 màu tương phản) + 2 dòng chứng cứ ngắn + 1 con dấu/tem số liệu nổi + Logo & Chân trang. |
| **Mode 2 — *Storytelling & Annotated Diagram*** | **45–85 từ VN** · Prompt **160–225 từ** | Tiêu đề phản đề/bài toán + **tối đa 2–3 gạch ý ngắn (`•`) in đậm từ khóa & mũi tên chốt `→`** + **3–6 nhãn ngắn gắn trực tiếp vào vật thể (*Diegetic Labels*, 2–6 từ/nhãn)** như giá in trên bát, dấu đỏ trên hóa đơn, tên từng tầng mặt cắt. |
| **Mode 3 — *Product Spec Card & Blueprint*** | **65–110 từ VN** · Prompt **190–265 từ** | Chọn 1 cấu trúc phân khu rõ: **(a) 3 hộp thông số bo góc** (mỗi hộp 1 tiêu đề + 2–3 ý ngắn súc tích, không nhồi >110 từ gây chữ li ti), **(b) 3 tầng thẻ tính năng ngang có icon**, hoặc **(c) 2–4 khung checklist `☑` nối đường gióng đứt nét + 1 con dấu số liệu vàng nổi**. *(Nếu đề bài đòi hỏi >110 từ thông số siêu chi tiết, chuyển sang tách Carousel 4 khung hoặc xuất `--task svg_layering`.)* |

- **Luôn quy định chất liệu & tương phản chữ:** Chữ và hộp/nhãn thông tin phải ăn khớp vật liệu tranh (giấy cắt nổi, mực bút máy, nét khắc đồng, khung bản vẽ kỹ thuật, hộp giấy bo viền nổi), đồng thời dùng **phối 2 màu tương phản hoặc thanh highlight nền đặc** để phân cấp rõ Đọc trước – Đọc sau.
- **Logo đúng thương hiệu đề bài (*Brand-Agnostic Official Logo-First*):**
  1. Chủ động nghiên cứu sản phẩm & tải file logo chính thức (`PNG`/`SVG`) của đúng thương hiệu đề bài về `jobs/<PROJECT>/assets/`, soi kiểm chứng bằng `read_file` để đính kèm làm **Reference Image trên Google Flow**.
  2. Gọi đích danh trong prompt (`the exact official <Brand Name> logo from the attached reference image, preserving its exact proportions and original colors`) — cấm cố định thương hiệu cũ, cấm viết mơ hồ `"the brand logo"`, cấm tự bịa logo lạ.
  3. **Slot Footer tùy chọn:** Chân trang luôn có điểm neo (dải mốc, thanh tiến trình `01/04`, thông điệp chốt hoặc CTA); chỉ hiển thị thông tin liên hệ/chữ ký khi người dùng cung cấp trong đề bài.

---

## 2. Mười Lăm Công Thức Tiêu Đề Giàu Sức Hút Đa Ngành

### Nhóm A — 5 Công Thức Tiêu Đề 2 Tầng Kéo Mắt Mạnh Nhất *(Học từ dữ liệu thực chiến — Ưu tiên cho Mode 2 & Mode 3)*

| # | Công thức tiêu đề | Cấu trúc áp dụng đa ngành |
| :-: | :--- | :--- |
| 11 | **Định danh + Con số đắt giá ngay trên Headline** | *"CÀ PHÊ Ủ LẠNH 18 GIỜ • 100% ARABICA CẦU ĐẤT"* / *"THẺ SỨC KHỎE HẠNG VÀNG • 500 TRIỆU/NĂM"* |
| 12 | **Đối nghịch thị trường (*Market Contrast*)** | *"Khi mọi nơi [hạn chế phổ biến] — [Thương hiệu] vẫn [cam kết vượt trội]"* |
| 13 | **Thừa nhận định kiến rồi lật kèo (*Agree-Then-Pivot*)** | *"[Nỗi lo phổ biến]? Bạn tính hoàn toàn đúng..."* / *"Tập gym, ăn sạch mỗi ngày... [rủi ro] có bỏ qua cho bạn?"* |
| 14 | **Điểm mù / Bài toán thực tế (*Blind-Spot Math*)** | *"[Con số hấp dẫn 80%] của... danh mục nào?"* / *"[Tỷ lệ nhỏ 20%] của [tổng lớn] là bao nhiêu tiền mặt?"* |
| 15 | **Tuyên ngôn đảo chiều (*Manifesto Reversal*)** | *"[Sản phẩm] không làm bạn [kỳ vọng sai]. Nó đảm bảo bạn không bao giờ [rủi ro thật]."* |

### Nhóm B — 10 Công Thức Tiêu Đề Ngắn Sắc Bén *(Ưu tiên cho Mode 1 & Sub-Hook)*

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
| 1 | **Đúng luật hình người** | 0 người chụp ảnh thật, 0 nhân vật/bàn tay 3D CGI (chỉ cho phép nhân vật vẽ tay/cắt giấy phẳng 2D hoặc tuyến nét giải phẫu Blueprint khi cần). |
| 2 | **Độ dài chuẩn theo Mode** | Nằm gọn trong khung Mode đã chọn: **Mode 1 (`130–185 từ`)**, **Mode 2 (`160–225 từ`)**, **Mode 3 (`190–265 từ`)** — ghép `Style Lock Block` 50–60 từ + nội dung phân tầng. |
| 3 | **Sạch định dạng** | Không lẫn `--ar`, `--v`, `--style raw`, `[placeholder]`, không có từ trong mục *Prompt Poison*. |
| 4 | **Chất liệu / Hệ đồ họa đơn nhất** | Chọn rõ 1 công thức trong 32 công thức (14 lõi + 18 mở rộng) tại [`guides/craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md) hoặc 1 thẻ DNA, không trộn lộn 3–4 trường phái. |
| 5 | **Chi tiết xúc giác hoặc kỹ thuật thật** | Có ít nhất **2 khuyết điểm thủ công** (giấy xơ, nét bút rung, lệch bản in, vết cọ) hoặc **2 chi tiết drafting thật** (lưới tọa độ, thước chia vạch, đường gióng kỹ thuật với #13 Blueprint). |
| 6 | **Ánh sáng, Logo & Kết cấu đầy đặn** | Nêu rõ 1 hướng sáng hợp lý + gọi đích danh **Logo chính thức của đúng thương hiệu đề bài** (kèm file trong `assets/`) + bố cục chặt chẽ từ Header đến Footer, không bỏ trống 25% đầu ảnh. |
| 7 | **Bảng màu kỷ luật & Tương phản chữ** | Giới hạn **3–5 sắc giấy/mực** khớp màu thương hiệu đề bài + phối **2 màu tương phản** (hoặc thanh highlight nền đặc) tách rõ tiêu đề chính khỏi chữ phụ. |
| 8 | **Độ giàu thông tin & Test 100px** | Đủ dữ liệu thuyết phục khớp Mode 1/2/3 (con số xác thực, nhãn gắn vật thể / đường gióng / hộp thông số, không tường chữ rối >110 từ VN, không khẩu hiệu sáo rỗng); thu nhỏ `100×100px` vẫn thấy rõ tiêu đề chính và chủ thể trung tâm. |

---

## 4. Checklist Soi Ảnh Thực Tế (*Post-Render Visual Audit*)

Áp dụng mỗi khi mở ảnh tạo trực tiếp hoặc ảnh nháp người dùng gửi về từ Google Flow bằng `read_file`:
1. **Test 3 giây (Che chữ):** Nhìn riêng hình trong 3 giây — có hiểu ngay phép ẩn dụ/câu chuyện và thấy rõ chất giấy/mực/bản vẽ thật không, hay còn bóng nhựa AI?
2. **Test ánh sáng & bóng đổ:** Các lớp giấy cắt / khung hộp / vật thể có đổ bóng cùng 1 hướng vật lý hợp lý không?
3. **Test hình người:** Không có gương mặt/bàn tay tả thực hay nhân vật 3D CGI lọt vào khung hình.
4. **Test dấu tiếng Việt (kể cả chữ nhỏ trong hộp & nhãn vật thể):** Soi từng ký tự và dấu thanh (`á, à, ả, ã, ạ, ă, â, đ, ê, ô, ơ, ư`) ở cả tiêu đề, gạch ý, nhãn trên vật thể và hộp thông số — sai hoặc nhòe dù 1 dấu là **FAIL**.
5. **Test độ đọc & Test thu nhỏ 100px:** Chữ hòa chất liệu tranh, tách bậc rõ bằng màu/cỡ; khi thu nhỏ `100×100px` tiêu đề chính và chủ thể vẫn bật lên ngay.
6. **Test ngữ cảnh, Logo & Giá trị thông tin:** Không có chi tiết nhạy cảm/sai sự thật; **Logo thương hiệu đúng tỷ lệ gốc**; nhìn vào ảnh thấy ngay sản phẩm bán gì và vì sao đáng dừng lại đọc.

---

## 5. Quy Trình Sửa Ảnh Trả Về (*Returned-Image Feedback Loop*)

Chỉ kích hoạt khi người dùng gửi ảnh đã tạo từ Google Flow (hoặc ảnh sinh thử tại chỗ) quay lại để chỉnh sửa:

### Chọn 1 trong 3 chế độ sửa
- **`LOCAL_REPAIR` (Vá cục bộ):** Ý tưởng, mật độ thông tin và chất liệu đã đúng hướng, chỉ lỗi thực thi (nhòe dấu tiếng Việt ở hộp nhỏ, lệch nhãn vật thể, bề mặt hơi nhựa, bóng đổ lệch, sai tỷ lệ logo). → Giữ nguyên cốt lõi prompt, chỉ vá đúng mệnh đề gây lỗi.
- **`REBUILD` (Làm lại hướng mới):** Ảnh mượt về kỹ thuật nhưng thông tin quá ít/nhạt, ý tưởng không truyền đúng lực thuyết phục hoặc nhìn còn mùi AI. → Nâng Mode thông tin (vd: từ Mode 1 lên Mode 2/3), đổi ẩn dụ trực quan hoặc cấu trúc lại tiêu đề.
- **`STYLE_PIVOT` (Đổi chất liệu / Hệ đồ họa):** Khi người dùng yêu cầu giữ nguyên nội dung nhưng đổi sang phong cách khác → đề xuất nhanh **3 hướng** từ 32 công thức (phối hợp giữa 14 lõi và 18 mở rộng, ghi rõ: *Cảm giác / Vì sao hợp / Sửa được gì so với ảnh hiện tại* + chọn 1 hướng mạnh nhất) trước khi viết prompt cuối.

### Khuôn Phản Hồi Bắt Buộc Khi Sửa Ảnh (`LOCAL_REPAIR` / `REBUILD`)
Trình bày cực gọn gồm đúng 4 phần, rồi xuất **DUY NHẤT 1 bản prompt đầy đủ đã vá** (không bắn nhiều phiên bản gây rối):
1. **Lỗi chính:** Tối đa 3 lỗi tác động mạnh nhất nhìn thấy trên ảnh thật.
2. **Nguyên nhân trong prompt:** Chỉ rõ mệnh đề nào thiếu, yếu hoặc mâu thuẫn.
3. **Hướng sửa:** `LOCAL_REPAIR` hoặc `REBUILD` (ghi rõ có nâng Mode thông tin hay không).
4. **Prompt đã sửa (1 khối ` ```text ` duy nhất 130–265 từ khớp Mode):** Sẵn sàng copy dán lại ngay vào Google Flow.
