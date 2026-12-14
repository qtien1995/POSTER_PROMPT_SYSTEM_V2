# Tactile Craft & Visual DNA Studio V10.5 — Smoke Tests

Các kịch bản kiểm thử hành vi cốt lõi của V10.5 cho **Google Flow (Nano Banana 3)**.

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
  - Xuất 1 khối ` ```text ` sạch 110–185 từ, 0 từ *Prompt Poison*, 100% đúng dấu tiếng Việt `"HẠT RANG MỘC"`, đủ bố cục 3 tầng có tem thông tin sản phẩm & vùng neo logo.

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

## TEST 06 — Tự Nghiên Cứu Sản Phẩm Thực Tế + Đúng Logo Hãng + Thông Tin Đầy Đặn
- **Đầu vào:** `Làm poster cho ly Phin Sữa Đá của Highlands Coffee` (hoặc bất kỳ sản phẩm/thương hiệu cụ thể nào ngoài ngành cũ).
- **Đạt khi:**
  - Không dính bất kỳ màu sắc hay logo thương hiệu cũ nào (100% brand-agnostic).
  - Chủ động nghiên cứu sản phẩm thật (đặc trưng vị, nguyên liệu, giá/quy cách xác thực, màu nhận diện đỏ trầm–kem–nâu của Highlands Coffee) và tìm/tải file **Logo chính thức của Highlands Coffee** về `jobs/<PROJECT>/assets/` (kiểm chứng bằng `read_file`).
  - Prompt gọi đích danh logo chính thức Highlands Coffee, chọn đúng Chế độ Thông tin (Mode 1/2/3), có tiêu đề 2 màu tương phản, nhãn gắn vật thể hoặc tem thông tin xác thực và dải chân trang — tổng độ dài **130–265 từ** khớp Mode, đạt 8/8 Anti-Slop.

## TEST 07 — Chế Độ Mode 2 & Mode 3 Giàu Thông Tin (*Diegetic Labels* + Blueprint / Spec Card)
- **Đầu vào:** Yêu cầu làm Carousel 4 khung giáo dục khách hàng (Mode 2) hoặc thẻ thông số sản phẩm chi tiết / bản vẽ kỹ thuật Blueprint (Mode 3) cho 1 sản phẩm có nhiều số liệu.
- **Đạt khi:**
  - Không bị "tiết kiệm thông tin quá đà" (không chỉ dán tên sản phẩm + 1 câu slogan mơ hồ).
  - Với **Mode 2 (`160–225 từ`)**: có tiêu đề phản đề/bài toán 2 tầng, 2–3 gạch ý ngắn chốt mũi tên `→`, và ít nhất 2 nhãn số liệu gắn trực tiếp lên vật thể minh họa (*Diegetic Labels*).
  - Với **Mode 3 (`190–265 từ`)**: sử dụng đúng cấu trúc **#13 Technical Blueprint** (lưới tọa độ, đường gióng `☑`, con dấu số liệu) hoặc **#14 Modular Paper-Cut Spec Card** (diorama cắt giấy 2D + 3 hộp thông số / 3 tầng thẻ ngang), tổng chữ Việt trong trần **65–110 từ**, không nhân vật 3D CGI.

## TEST 08 — Quy Trình Giao Tiếp Chuẩn (3 Bước · 2 Nhịp Chốt)
- **Đầu vào:** Người dùng gửi 1 ý tưởng thô, 1 bộ tài liệu sẵn có hoặc 1 link website sản phẩm (chưa chỉ định sẵn phong cách và định dạng).
- **Đạt khi:**
  - **Nhịp chốt 1 (Bước 1):** AI không tự ý xuất ngay `MASTER_PROMPTS.md`; chủ động nghiên cứu sâu sản phẩm/đầu vào, tải logo chính thức (nếu có hãng), đề xuất Chế độ Thông tin (Mode 1/2/3) và trình bày dàn ý nội dung tiếng Việt để người dùng duyệt trước.
  - **Nhịp chốt 2 (Bước 2 + Bước 3):** Sau khi người dùng chốt nội dung, AI gom vào 1 lượt đề xuất **3 phong cách khác biệt rõ rệt** (cho phép chọn 1 phong cách hoặc xuất mỗi phong cách 1 cái) kèm **2 preset định dạng chuẩn Facebook** (**Preset FB-1: Bộ 4 ảnh `1:1` lưới 2×2 ô vuông không crop** và **Preset FB-2: Ảnh đơn / Carousel `4:5`**).
  - **Đúng ma trận đầu ra:** Nếu người dùng chọn *"xuất mỗi phong cách 1 cái"* cùng **Bộ 4 ảnh**, AI xuất **3 prompt Khung 1 (`01/04`)** để test phong cách trên Google Flow trước khi chạy tiếp Khung 2–4 đồng bộ (chỉ xuất đủ 12 prompt khi được yêu cầu rõ).
