# Changelog

## V11.0 (Multi-Family Visual DNA Studio, Real Pinterest Vault, Brand Kits & Life Insurance Module)
- **Mở rộng từ 1 gu thủ công → 5 Họ Thẩm Mỹ ([`guides/styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/styles.md)):** Thủ công/In ấn (`craft`), Đồ họa Poster Hiện đại (`graphic`), Minh họa Biên tập Đương đại (`editorial`), Tĩnh vật Dàn dựng *không người* (`still_life`) và Đồ họa Thông số (`spec`).
- **Tái xây dựng 100% kho Visual DNA bằng tác phẩm người thật làm ([`library/dna/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/README.md)):**
  - Nâng cấp [`scripts/dna_vault.py`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/scripts/dna_vault.py) với quy trình thu thập Pinterest qua Chrome người dùng (`inbox-fetch`, `inbox-list`, `inbox-sheet`, `inbox-promote`, `inbox-reject`) và xuất trang chọn phong cách bằng mắt [`library/dna/gallery.html`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/gallery.html).
  - Xóa bỏ 6 ảnh DNA AI cũ (`ai_generated: true`), thay bằng **21 tác phẩm do người thật làm** (`ai_generated: false`) chọn lọc từ 74 ảnh nghiên cứu trên Pinterest.
- **Kiến trúc 2 lớp — Đa ngành + Mô-đun Bảo hiểm Nhân thọ:**
  - Tạo kho nhận diện tập trung [`library/brands/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/brands/README.md) cho **Manulife**, **AIA**, Daiichi Life, Generali (`logo_flow_whitebg.png` + **Logo Lock Phrase** cho Google Flow).
  - Tạo [`industries/life_insurance/playbook.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/industries/life_insurance/playbook.md): kho ẩn dụ chống sáo mòn (thay khiên/ô/tim/nhà), Cổng tuân thủ Luật KDBH 2022 / Thông tư 67/2023 / Luật Quảng cáo 2012 và mẫu Caption Facebook đi kèm.
- **Nội dung "Vừa Đủ", Prompt Khẳng Định & Bộ 4 Ảnh Chống Lặp Khuôn:**
  - Chuẩn hóa lại [`guides/quality_gate.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/quality_gate.md) & [`guides/studio_workflow.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/studio_workflow.md): mặc định **35–65 từ VN/khung** (đẩy chi tiết pháp lý xuống Caption), bỏ chuỗi phủ định dài kiểu `strictly zero humans...` khỏi đầu prompt, tách biệt bố cục Khung `01/04` khỏi Khung `02/04 → 04/04`.
- **Dọn sạch toàn diện bản cũ (Zero Legacy Bloat):**
  - Đóng thẻ lưu trữ lịch sử `git tag v10.6-archive` trước khi dọn.
  - Gỡ bỏ `guides/craft_styles.md`, `guides/anti_slop.md`, 6 thẻ DNA AI cũ và 5 thư mục demo V9/V10 cũ để workspace sạch tuyệt đối, 1 nguồn sự thật duy nhất (kèm bộ demo V11 mới cho Manulife & AIA).

## Lịch sử các bản trước (`v10.6-archive`)
- Toàn bộ lịch sử V2.5 → V10.6 được lưu nguyên vẹn tại `git tag v10.6-archive` (xem lại bất cứ lúc nào qua `git show v10.6-archive:CHANGELOG.md`).
