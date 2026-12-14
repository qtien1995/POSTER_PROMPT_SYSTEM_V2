# Changelog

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
