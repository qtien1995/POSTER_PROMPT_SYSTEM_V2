# Changelog

## V10.6 (Extended Style Library — 14 Core + 18 Deep-Researched Styles)
- **Mở Rộng Kho Phong Cách Từ 14 → 32 Công Thức (Phương án 2 Tầng: 14 Lõi + 18 Mở Rộng):**
  - Giữ nguyên **14 công thức lõi (Trục A–D)** tại [`guides/craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md) và bổ sung **18 phong cách mới (`#15 → #32`)** qua 4 trục mở rộng từ Deep Research (toàn bộ tuân thủ 0 người chụp thật, 0 nhân vật 3D CGI nhựa):
    - **Trục E (In ấn & khắc ngược):** `#15 Letterpress Wood-Type`, `#16 Cyanotype Sun-Print`, `#17 Pochoir Stencil Gouache`, `#18 Scratchboard Engraving`.
    - **Trục F (Trường phái poster & minh họa kinh điển):** `#19 Ligne Claire`, `#20 Swiss International Typographic Grid`, `#21 Mid-Century Geometric / WPA`, `#22 Polish School of Posters`.
    - **Trục G (Di sản thủ công Á–Âu & vật liệu đặc thù):** `#23 Ukiyo-e / Shin-hanga Bokashi`, `#24 Đông Hồ Giấy Điệp`, `#25 Sơn Mài Khảm Vỏ Trứng`, `#26 Azulejo Ceramic Tile`, `#27 Suminagashi Marbling`, `#28 Indigo Sashiko & Batik`, `#29 Flat 2D Stained Glass & Cloisonné`.
    - **Trục H (Đồ họa thông số, biểu tượng & chứng từ lưu trữ cho Mode 2–3):** `#30 Isotype Pictogram System`, `#31 USPTO Exploded Patent & Botanical Plate`, `#32 Archival Bento Ledger & Receipt Ephemera`.
  - Đồng bộ Bảng chọn nhanh theo nhu cầu và cập nhật tài liệu tham chiếu tại [`AGENTS.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/AGENTS.md), [`README.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/README.md), [`guides/anti_slop.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/anti_slop.md) và [`guides/studio_workflow.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/studio_workflow.md) (mặc định phối **2 lõi + 1 mở rộng** khi gợi ý 3 lựa chọn để tránh loãng).

## V10.5 (Information-Rich Visual Storytelling & Multi-Mode Spec Architecture)
- **Quy Trình Giao Tiếp Chuẩn (3 Bước · 2 Nhịp Chốt) & 2 Preset Facebook:**
  - Khóa quy trình tương tác 2 nhịp chốt vào [`AGENTS.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/AGENTS.md), [`guides/studio_workflow.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/studio_workflow.md) và [`tests/SMOKE_TESTS.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/tests/SMOKE_TESTS.md) (TEST 08): **Nhịp chốt 1** khai thác từ ý tưởng/vật liệu sẵn có/link web để chốt nội dung trước → **Nhịp chốt 2** đề xuất 3 phong cách (chọn 1 hoặc xuất mỗi phong cách 1 cái) kèm chọn định dạng chuẩn Facebook (**Preset FB-1: Bộ 4 ảnh `1:1` lưới 2×2 ô vuông không crop** & **Preset FB-2: Ảnh đơn/Carousel `4:5`**).
  - Chuẩn hóa ma trận xuất khi chọn *"mỗi phong cách 1 cái"* + Bộ 4 ảnh: xuất trước **3 prompt Khung 1 (`01/04`)** để test trên Google Flow, chốt phong cách ưng ý rồi mới triển khai Khung 2–4 đồng bộ (cùng ngoại lệ *Fast-Track* khi người dùng đã chốt đủ 3 yếu tố từ đầu).
- **Kiến Trúc 3 Chế Độ Mật Độ Thông Tin (Chấm dứt lỗi "tiết kiệm chữ vô hồn"):**
  - Nâng cấp [`AGENTS.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/AGENTS.md), [`guides/studio_workflow.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/studio_workflow.md) và [`guides/dna_engine.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/dna_engine.md) với **3 Information Density Modes**: **Mode 1 (*Editorial Hook*, 30–55 từ VN · 130–185 từ prompt)**, **Mode 2 (*Storytelling & Annotated Diagram*, 45–85 từ VN · 160–225 từ prompt)** và **Mode 3 (*Product Spec Card & Technical Blueprint*, 65–110 từ VN · 190–265 từ prompt)**.
  - Bổ sung **2 kịch bản Carousel 4 khung giàu thông tin** (Kịch bản A: Phá định kiến & Bài toán thực tế; Kịch bản B: Trình diễn sản phẩm chuyên sâu + 3 tầng đặc quyền vượt trội).
- **Mở Rộng 12 → 14 Công Thức Đồ Họa & Kỹ Thuật "Đọc Hình" (*Diegetic Labeling*):**
  - Thêm **#13 Technical Blueprint & Architectural Schematic** (lưới tọa độ, đường gióng `☑`, con dấu số liệu) và **#14 Modular Paper-Cut Spec Card & Feature Stack** (diorama cắt giấy 2D + 3 hộp thông số hoặc 3 tầng thẻ ngang) vào [`guides/craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md).
  - Chuẩn hóa kỹ thuật **Diegetic Labeling** (chữ/số gắn trực tiếp vào vật thể minh họa) và **phối màu chữ 2 tầng tương phản / thanh highlight nền đặc / con dấu số liệu** tại [`library/typography/MASTER_FONT_CATALOG.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/typography/MASTER_FONT_CATALOG.md).
- **15 Công Thức Tiêu Đề Kéo Mắt & Bộ Kiểm Định Thực Chất:**
  - Bổ sung 5 công thức tiêu đề 2 tầng giàu sức hút (gắn con số định vị, đối nghịch thị trường, thừa nhận ngược, điểm mù/bài toán thực tế, tuyên ngôn đảo chiều) và cho phép bullet ngắn có mũi tên chốt `→` trong [`guides/anti_slop.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/anti_slop.md).
  - Cập nhật [`tests/test_studio_integrity.py`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/tests/test_studio_integrity.py) (khung 95–275 từ theo 3 Mode, kiểm soát chống tường chữ thay vì cấm cứng `•`, giữ nghiêm 100% Zero-Leak) và nâng cấp bộ đối chứng Carousel 4 khung trong `jobs/`.

## V10.0 Final (Tactile Craft & Visual DNA Studio — Unified DNA Vault, Style Lock Block & Anti-AI Verification)
- **Hợp Nhất Một Kho Visual DNA Duy Nhất & Chặn Vòng Lặp "AI Học AI":**
  - Thay thế `library/pinterest/` + `scripts/pinterest_ref.py` bằng kho tập trung [`library/dna/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/README.md) và CLI tinh gọn 5 lệnh [`scripts/dna_vault.py`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/scripts/dna_vault.py) (`add`, `list`, `show`, `fusion-args`, `remove`).
  - Khôi phục 6 bộ ảnh & thẻ Visual DNA từ lịch sử Git, gắn cờ `ai_generated: true` và `dna_role: "layout"` (chỉ học bố cục/lưới/nhịp chữ, tách bảng màu thành biến linh hoạt theo thương hiệu, không dùng làm neo chất liệu texture), đồng thời mở sẵn rãnh `dna_role: "material"` (`ai_generated: false`) cho tác phẩm thủ công người thật làm.
  - Đặt **Style Lock Block (50–60 từ tiếng Anh)** ở đầu mọi thẻ DNA và hỗ trợ tự trích trong `show` / `fusion-args` làm cầu nối trực tiếp sang prompt 100–160 từ của Google Flow.
- **Chuẩn Hóa Luật Hình Người, Học DNA Từ 1 Ảnh & Bộ Cẩm Nang Tinh Gọn:**
  - Cập nhật [`AGENTS.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/AGENTS.md): cấm tuyệt đối người chụp ảnh thật và người 3D CGI; cho phép nhân vật vẽ tay / cắt giấy tối giản 2D khi hợp câu chuyện; mặc định chế độ **`PROMPT_ONLY`**.
  - Thêm [`guides/dna_engine.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/dna_engine.md) chuẩn hóa quy trình 4 bước *"Học DNA từ 1 ảnh"* và hướng dẫn săn tác phẩm người thật.
  - Mở rộng [`guides/craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md) lên **12 công thức chất liệu thủ công** (thêm Tranh nét mực báo chí, Khắc đồng, Thủy mặc, Thêu tay trên vải lanh; loại bỏ Claymation để tránh bề mặt nhựa 3D).
  - Nâng cấp [`guides/anti_slop.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/anti_slop.md) với lọc AI-Slop theo ngữ cảnh, 10 công thức tiêu đề ngắn <10 từ đa ngành, Test 3 giây / Test thu nhỏ 100px và vòng sửa ảnh trả về **`LOCAL_REPAIR` / `REBUILD` / `STYLE_PIVOT`**.
  - Gộp `creative_playbook.md` vào [`guides/studio_workflow.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/studio_workflow.md) và bổ sung kỹ thuật khóa đồng bộ **Carousel 4 khung** trên Google Flow qua ảnh Khung 1 + nguyên văn 1 Style Lock Block.
- **Gỡ Bỏ Phần Dư Thừa & Nghiệm Thu Bằng Ảnh Thật:**
  - Gỡ bỏ hoàn toàn `library/prompts_chat/` và `scripts/prompts_chat_tool.py` để repo siêu gọn, 100% tập trung vào DNA + Craft Styles + Anti-Slop + Google Flow.
  - Thay thế bộ test cũ bằng [`tests/test_studio_integrity.py`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/tests/test_studio_integrity.py) kiểm định thực chất (toàn vẹn `index.json`, Style Lock Block, link sống, CLI E2E, chất lượng prompt) và nghiệm thu chuyển chủ đề thực tế bằng 6 ảnh thật.

## V9.0 (Tactile Craft Prompt Studio — Paper-Cut & Hand-Drawn Default, Anti-AI-Slop)
- Thiết lập gu thủ công mặc định (Cắt giấy & Vẽ tay), tạo bộ lọc `guides/anti_slop.md`, chuẩn hóa prompt gọn 100–160 từ cho Google Flow (Nano Banana 3) và làm lại trọn bộ demo [`jobs/DAIICHI_TAI_NAN_24_7/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/jobs/DAIICHI_TAI_NAN_24_7/MASTER_PROMPTS.md) với 3 hướng thủ công + 3 ảnh kiểm chứng thật.

## V8.0 (Unchained No-Real-Humans Studio)
- Dọn bỏ 32 dự án lịch sử cũ và các ràng buộc đóng cứng vào một ngành/thương hiệu cũ.
