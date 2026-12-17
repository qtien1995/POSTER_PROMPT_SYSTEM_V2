# PLAYBOOK NGÀNH BẢO HIỂM NHÂN THỌ (`industries/life_insurance/`)

Mô-đun chuyên ngành dùng khi đề bài thuộc mảng **Bảo hiểm Nhân thọ / Sức khỏe** (ưu tiên **Manulife** và **AIA**, áp dụng chung mọi hãng). Khi làm ngành khác (F&B, công nghệ, bất động sản...), **không tải mô-đun này** để giữ lõi hệ thống đa ngành.

---

## 1. Kho Ẩn Dụ Chống Sáo Mòn (*Anti-Cliché Metaphor Bank*)

**Cấm chọn làm hình chủ đạo (Hero Visual):** Cái khiên phát sáng, chiếc ô che mưa chung chung, đôi bàn tay nâng trái tim/ngôi nhà, quả cầu phát sáng, cảnh tai nạn / xe cấp cứu / ống tiêm u ám. Những hình này đã bão hòa trên mạng xã hội và lập tức tạo cảm giác "ảnh tư vấn bảo hiểm làm bằng AI".

Thay thế bằng **vật thể đời thực, kiến trúc, tĩnh vật hoặc sơ đồ ẩn dụ thông minh** (chọn 1 ý niệm duy nhất mỗi khung):

| Dòng sản phẩm / Chủ đề | Ẩn dụ thị giác mới, có gu *(thay cho khiên/ô/tim/nhà)* | Họ phong cách hợp nhất |
| :--- | :--- | :--- |
| **Thẻ Sức Khỏe / Nội trú / Bảo lãnh viện phí** | Khung cửa sổ đón nắng sớm + chìa khóa phòng thanh lịch; phích trà ấm đặt cạnh chiếc thẻ tinh gọn; tấm lịch giấy đánh dấu 100 ngày nghỉ ngơi trọn vẹn; ly nước trong đặt trên thước chia vạch chi phí (lật bài toán đồng chi trả). | Tĩnh vật dàn dựng (`still_life`) · Minh họa tạp chí (`editorial`) · Lưới tọa độ sáng (`spec`) |
| **Bệnh Hiểm Nghèo / Bảo vệ Thu nhập** | Hai tầng móng đá – nhịp cầu chịu lực; vật thể điêu khắc cân bằng vững vàng trên 1 bệ gốm (`#017`); công tắc dự phòng / bình ắc quy giấy sạch giữ ánh đèn không tắt giữa đêm; cán cân 2 đĩa so sánh quỹ dự phòng vs chi phí điều trị. | Minh họa ý niệm (`editorial`) · Tĩnh vật điêu khắc (`still_life`) · Swiss Grid (`graphic`) |
| **Liên Kết Đơn Vị / Tích Lũy Dài Hạn (vd: Xanh Phú Quý)** | Thước mốc thời gian kiến trúc (`5 · 10 · 15 · 50 năm`) kiểu Swiss Grid (`#008`); quyển sổ mở ra thành khu vườn bậc thang (`#013`); vòng năm thân gỗ khắc lino (`#003`, `#005`); bình gốm lớn giữ đều mực nước dù có vòi chiết nhỏ 10%. | Khắc lino (`craft`) · Swiss Grid (`graphic`) · Tĩnh vật đơn sắc xanh (`still_life`) |
| **Quỹ Giáo Dục / Tương Lai Cho Con** | Khối xếp gỗ kiến trúc xếp thành bậc thang vững chắc; chiếc đèn bàn + chồng sách chia theo mốc tuổi `0 → 18 → 22`; la bàn đồng đặt trên bản đồ giấy thủ công. | Tĩnh vật ánh nắng (`still_life`) · Minh họa hạt mịn (`editorial`) · Mộc bản (`craft`) |
| **Hưu Trí Chủ Động / Gia Sản** | Ghế đọc sách bên nắng chiều + đồng hồ cát thanh lịch; ấm trà gốm trên khăn lanh trầm (`#018`); đường chân trời tĩnh lặng với cột mốc năm tuổi tối giản kiểu Nhật (`#006`). | Tĩnh vật vải lanh (`still_life`) · Tối giản Nhật (`graphic`) · Khắc gỗ (`craft`) |
| **Giải thích Điều khoản / Thời gian chờ / Phá định kiến** | Hóa đơn thật đánh dấu phần được chi trả / phần tự trả (bố cục tạp chí `#021`); sơ đồ 4 ô liên hoàn (`#019`); hai cột lưới Swiss so sánh "Nghĩ là" vs "Thực tế điều khoản" (`#010`). | Đồ họa thông số (`spec`) · Lưới Swiss (`graphic`) · Báo chí nét mực (`editorial`) |

---

## 2. Cổng Tuân Thủ Pháp Lý Việt Nam (Bắt Buộc Kiểm Trước Khi Xuất)

Mọi chữ trên ảnh **và** caption Facebook phải vượt qua 5 kiểm tra sau (căn cứ Luật Kinh doanh bảo hiểm 2022, Thông tư 67/2023/TT-BTC và khoản 10 Điều 8 Luật Quảng cáo 2012):

1. **Cấm so sánh trực tiếp hạ thấp hãng khác:** Không viết *"tốt hơn hãng X"*, *"vượt trội hơn thị trường"*, *"rẻ nhất / số 1"*. Nếu làm bài giáo dục nhiều hãng, chỉ nêu thông số khách quan theo tài liệu công bố của từng hãng, không xếp hạng chủ quan.
2. **Cấm cam kết lợi nhuận cho Bảo hiểm Liên kết Đầu tư / Liên kết Đơn vị:** Không ghi con số lãi suất đảm bảo tương lai, không dùng từ *"chắc chắn sinh lời"*, *"lãi kép đảm bảo"*. Luôn giữ nguyên tắc minh bạch: kết quả đầu tư phụ thuộc diễn biến thị trường và quỹ liên kết.
3. **Không dùng từ tuyệt đối gây hiểu nhầm quyền lợi:** Tránh *"chi trả 100% mọi bệnh"*, *"miễn phí toàn bộ"*, *"không loại trừ"*. Luôn gắn đúng phạm vi (`theo hạn mức từng gói`, `theo Quy tắc & Điều khoản`).
4. **Dẫn nguồn sản phẩm chính thống:** Số liệu trên ảnh phải trích từ brochure / Quy tắc & Điều khoản hiện hành của đúng hãng (Manulife, AIA...). Ghi rõ cảnh báo để tư vấn viên đối chiếu quy định truyền thông nội bộ của công ty trước khi đăng tải công khai.
5. **Chuyển chi tiết pháp lý xuống Caption, không nhồi lên ảnh:** Ảnh giữ tinh gọn để đẹp và có gu; mọi lưu ý điều kiện/ngoại lệ/câu miễn trừ đưa gọn vào **Caption Facebook** đi kèm.

---

## 3. Khung Caption Facebook Đi Kèm Bộ Ảnh (Luôn Xuất Cùng `MASTER_PROMPTS.md`)

Để ảnh giữ mật độ chữ **"vừa đủ"** (`35–65 từ VN/khung`), mỗi job bảo hiểm luôn xuất kèm **1 mẫu Caption Facebook tự nhiên, không giọng robot**:

```text
[1 câu mở bằng tình huống đời thật hoặc con số khiến người đọc dừng lại — không chào hỏi sáo rỗng]

[3 gạch ý ngắn giải thích điều ảnh chưa cần nói hết: điều kiện áp dụng, mốc chờ, ai phù hợp nhất]

[1 câu gợi mở trao đổi tự nhiên, không hối mua]

Lưu ý: Thông tin mang tính chất tóm tắt tham khảo; quyền lợi và điều kiện chi trả chi tiết áp dụng theo Quy tắc & Điều khoản sản phẩm hiện hành của [Tên hãng]. (Với sản phẩm liên kết đầu tư: giá trị tài khoản đầu tư biến động theo thị trường, không đảm bảo lợi nhuận cố định.)
```
