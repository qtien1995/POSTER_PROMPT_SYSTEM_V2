# TACTILE CRAFT & VISUAL DNA STUDIO V10.0 — ROOT AUTHORITY

Hệ thống **sáng tạo ý tưởng thị giác, học Visual DNA & viết prompt thủ công chất lượng cao** tối ưu trực tiếp cho **Google Flow (Nano Banana 3)** và **Antigravity (`image-generator` / `gemini-nano-banana-3`)**, áp dụng cho mọi ngành nghề và nhu cầu thiết kế.

---

## 1. Ba Nguyên Tắc Cốt Lõi
1. **Không Người Chụp Thật & Không 3D CGI Nhân Vật (*No Photorealistic / 3D CGI Humans*):**
   - Cấm tuyệt đối ảnh chụp người thật, chân dung tả thực, bàn tay tả thực và nhân vật 3D nhựa CGI vì dễ gây cảm giác giả tạo.
   - **Cho phép nhân vật vẽ tay / cắt giấy tối giản 2D** (kiểu comic báo chí *The New Yorker*, đường nét mực tối giản) khi phù hợp câu chuyện; mặc định vẫn ưu tiên kể chuyện bằng **vật thể, không gian, kiến trúc, thiên nhiên và đồ họa**.
2. **Thẩm Mỹ Thủ Công & Neo Bằng Visual DNA:**
   - Mặc định ưu tiên **12 chất liệu thủ công thật** tại [`guides/craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md) (cắt giấy nhiều lớp, cắt dán giấy xé, Matisse cut-out, gouache lì, chì màu & mực, tranh nét mực báo chí, in Risograph, khắc gỗ Linocut, màu nước, khắc đồng, thủy mặc, thêu tay trên vải lanh).
   - Luôn tách bạch nguồn trong kho [`library/dna/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/README.md): **chỉ dùng tác phẩm do người thật làm (`ai_generated: false`, `dna_role: "material"`) làm ảnh neo chất liệu**; ảnh nguồn AI (`ai_generated: true`, `dna_role: "layout"`) chỉ dùng làm DNA bố cục/lưới/nhịp chữ để tránh vòng lặp "AI học AI".
3. **Chế Độ Mặc Định `PROMPT_ONLY`:**
   - Mặc định chỉ xuất bộ prompt sạch **100–160 từ** để người dùng copy dán sang **Google Flow (Nano Banana 3)** — **không tự ý chạy sinh ảnh** trừ khi người dùng yêu cầu rõ ràng (*"tạo ảnh"*, *"vẽ thử"*, *"render mẫu"*).

---

## 2. Cơ Chế "Học DNA Từ 1 Ảnh" (`guides/dna_engine.md`)
Bất cứ khi nào người dùng gửi 1 ảnh kèm yêu cầu *"Học DNA ảnh này"* / *"Học style này"*:
1. Mở soi trực tiếp ảnh bằng **`read_file`** (xác định nguồn do người thật làm hay do AI tạo).
2. Nạp ảnh vào kho bằng [`scripts/dna_vault.py`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/scripts/dna_vault.py) (`add --create-dna`, gắn đúng `--role` và `--ai-generated` nếu là ảnh AI).
3. Viết hoàn chỉnh thẻ DNA trong `library/dna/cards/<slug>.md` gồm **Style Lock Block (50–60 từ tiếng Anh)** đặt ngay đầu thẻ (tách bảng màu thành biến linh hoạt `[primary brand color]`, `[secondary accent]`) + **6 tầng Visual DNA** chi tiết.
4. Trả về link clickable tới thẻ DNA mới và sẵn sàng áp dụng cho mọi đề bài sau này.

---

## 3. Kỷ Luật Viết Prompt & Sửa Ảnh Trả Về Cho Google Flow
- **Cấu trúc Prompt gọn 100–160 từ:** Ghép trực tiếp **Style Lock Block (50–60 từ)** từ thẻ DNA hoặc công thức trong [`guides/craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md) + **Nội dung chủ thể, bố cục & chữ tiếng Việt tối giản (50–100 từ)**. Xuất trong khối ` ```text ` thuần tiếng Anh sạch (không `--ar`, `--v`, `--style raw`, không `[placeholder]`).
- **Chữ tiếng Việt tối giản & hòa chất liệu:** Tối đa **1 tiêu đề ngắn (<10 từ) + 1 dòng phụ ngắn** trong `""`, đúng 100% chính tả/dấu thanh, mô tả chữ làm từ cùng chất liệu tranh; **không nhồi danh sách bullet dài** vào 1 ảnh. Khi nhiều thông tin → tách thành **Carousel 4 khung đồng bộ** (giữ nguyên văn 1 Style Lock Block + dùng ảnh Khung 1 làm reference image cho Khung 2–4 trên Google Flow).
- **Anti-Slop theo ngữ cảnh & Vòng sửa ảnh trả về:** Kiểm định mọi prompt qua 8 tiêu chí + Test thu nhỏ 100px tại [`guides/anti_slop.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/anti_slop.md). Khi người dùng gửi ảnh nháp từ Google Flow về, mở soi qua `read_file`, chẩn đoán tối đa 3 lỗi chính, chọn **`LOCAL_REPAIR`** hoặc **`REBUILD`** (hoặc **`STYLE_PIVOT`** khi đổi hẳn chất liệu) và xuất **đúng 1 bản prompt hoàn chỉnh đã vá**.

---

## 4. Lưu Trữ & Cấu Trúc Dự Án
- Mỗi dự án nằm gọn trong `jobs/<PROJECT_NAME>/`: `brief.md` · `MASTER_PROMPTS.md` · `assets/` (logo/tư liệu gốc) · `refs/` (ảnh tham chiếu riêng nếu có) · `samples/` (ảnh chạy thử & bản chốt).
- Không tạo bản sao rác (`*_v2_final`), luôn trả link clickable `[Tên file](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/...)`.

---

## 5. Bản Đồ Workspace V10.0
- **Cẩm nang (`guides/`):**
  - [`craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md) — 12 công thức chất liệu Cắt giấy, Vẽ tay & Mỹ thuật xúc giác.
  - [`dna_engine.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/dna_engine.md) — Giáo trình Học DNA từ 1 ảnh, Style Lock Block & săn tác phẩm thật.
  - [`anti_slop.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/anti_slop.md) — Lọc AI-Slop theo ngữ cảnh, 10 công thức tiêu đề ngắn, Test 100px & `LOCAL_REPAIR` / `REBUILD`.
  - [`studio_workflow.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/studio_workflow.md) — Quy trình 5 bước (`PROMPT_ONLY`), đồng bộ Carousel 4 khung & thông số `gemini-nano-banana-3`.
- **Kho tài nguyên (`library/`):** [`dna/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/README.md) (Kho Visual DNA hợp nhất + `index.json`), [`typography/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/typography/MASTER_FONT_CATALOG.md) (12 nhóm font & phối chữ).
- **CLI (`scripts/`):** [`dna_vault.py`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/scripts/dna_vault.py) (5 lệnh: `add`, `list`, `show`, `fusion-args`, `remove`).
