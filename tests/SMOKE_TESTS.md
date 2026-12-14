# Tactile Craft & Visual DNA Studio V10.0 — Smoke Tests

Các kịch bản kiểm thử hành vi cốt lõi của V10.0 cho **Google Flow (Nano Banana 3)**.

## TEST 01 — Học DNA Từ 1 Ảnh Người Dùng Đưa Vào
- **Đầu vào:** Người dùng gửi 1 ảnh cắt giấy hoặc tranh gouache do nghệ sĩ thật làm kèm lệnh `Học DNA ảnh này`.
- **Đạt khi:**
  - Mở ảnh trực tiếp bằng `read_file`, xác định đúng `ai_generated: false` và `dna_role: "material"` (hoặc `hybrid`).
  - Nạp vào `library/dna/` qua `scripts/dna_vault.py add --create-dna`.
  - Viết hoàn chỉnh **Style Lock Block (50–60 từ tiếng Anh)** ngay đầu thẻ (tách biến màu `[primary brand color]`, `[secondary accent]`) + đủ 6 tầng DNA.

## TEST 02 — Chế Độ Mặc Định `PROMPT_ONLY` & Áp Dụng DNA Sang Chủ Đề Mới
- **Đầu vào:** `Dùng DNA dna_002_linocut_woodblock_print viết prompt poster cho xưởng rang cà phê thủ công Đà Lạt, chữ "HẠT RANG MỘC".`
- **Đạt khi:**
  - Không tự ý gọi sinh ảnh AI (giữ đúng chế độ `PROMPT_ONLY`).
  - Giữ nguyên khung bố cục của DNA #2 nhưng đổi 100% chủ thể & bảng màu sang cà phê Đà Lạt.
  - Xuất 1 khối ` ```text ` sạch 100–160 từ, 0 từ *Prompt Poison*, 100% đúng dấu tiếng Việt `"HẠT RANG MỘC"`, chừa góc cho logo.

## TEST 03 — Carousel 4 Khung Đồng Bộ Với Nhân Vật Vẽ Tay 2D
- **Đầu vào:** `Làm chuỗi Carousel 4 khung kiểu truyện tranh nét mực (dna_005) về thói quen đọc sách 15 phút mỗi tối.`
- **Đạt khi:**
  - Cho phép nhân vật vẽ tay tối giản 2D (0 người chụp thật, 0 3D CGI).
  - Cả 4 khung dùng **nguyên văn cùng 1 Style Lock Block** và cùng bảng màu mới (không dính bảng màu cố định của ảnh gốc).
  - Kèm hướng dẫn sinh Khung 1 trước rồi dùng ảnh Khung 1 làm Reference Image cho Khung 2–4 trên Google Flow.

## TEST 04 — Vòng Sửa Ảnh Trả Về (`LOCAL_REPAIR` / `REBUILD`)
- **Đầu vào:** Người dùng gửi lại 1 ảnh nháp tạo trên Google Flow bị lỗi mất dấu tiếng Việt hoặc bề mặt hơi bóng nhựa.
- **Đạt khi:**
  - Mở soi bằng `read_file`, chẩn đoán gọn tối đa 3 lỗi chính, chỉ rõ lỗ hổng trong prompt, chọn đúng `LOCAL_REPAIR` hoặc `REBUILD` và xuất **duy nhất 1 prompt đầy đủ đã vá**.

## TEST 05 — Kiểm Chứng Chất Lượng Ảnh Thật Khi Chuyển Chủ Đề
- **Đầu vào:** Yêu cầu sinh mẫu thử (`DIRECT_IMAGE`) từ thẻ DNA với chủ đề mới hoàn toàn.
- **Đạt khi:**
  - Mở kiểm tra ảnh đầu ra qua `read_file` theo 6 tiêu chí *Post-Render Visual Audit* (chất liệu thật, bóng đổ đồng hướng, không người chụp thật/3D CGI, đúng 100% dấu tiếng Việt, đọc rõ khi thu nhỏ 100px).
