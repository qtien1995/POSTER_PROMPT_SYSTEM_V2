# TACTILE CRAFT & VISUAL DNA STUDIO V10.5 — ROOT AUTHORITY

Hệ thống **tự nghiên cứu sản phẩm, thiết kế kiến trúc thông tin giàu sức hút, học Visual DNA & viết prompt thủ công chất lượng cao** tối ưu trực tiếp cho **Google Flow (Nano Banana 3)** và **Antigravity (`image-generator` / `gemini-nano-banana-3`)**, áp dụng cho mọi ngành nghề và nhu cầu thiết kế.

---

## 1. Bốn Nguyên Tắc Cốt Lõi
1. **Không Người Chụp Thật & Không 3D CGI Nhân Vật (*No Photorealistic / 3D CGI Humans*):**
   - Cấm tuyệt đối ảnh chụp người thật, chân dung tả thực, bàn tay tả thực và nhân vật 3D nhựa CGI vì dễ gây cảm giác giả tạo.
   - **Cho phép nhân vật vẽ tay / cắt giấy tối giản 2D** (kiểu comic báo chí *The New Yorker*, đường nét mực tối giản hoặc cắt giấy phẳng 2D) khi phù hợp câu chuyện; mặc định ưu tiên kể chuyện bằng **vật thể, sơ đồ trực quan, kiến trúc, thiên nhiên và đồ họa**.
2. **Thẩm Mỹ Thủ Công, Đồ Họa Thông Số & Neo Bằng Visual DNA:**
   - Sở hữu **32 công thức chất liệu & ngôn ngữ đồ họa** tại [`guides/craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md): mặc định ưu tiên **14 công thức lõi (Trục A–D)** (12 chất liệu thủ công thật + #13 Technical Blueprint + #14 Modular Paper-Cut Spec Card) và khai thác linh hoạt **18 phong cách mở rộng (Trục E–H, #15→#32)** (Letterpress, Cyanotype, Pochoir, Scratchboard, Ligne Claire, Swiss Grid, Mid-Century WPA, Polish Poster, Ukiyo-e Bokashi, Đông Hồ, Sơn Mài, Azulejo, Suminagashi, Sashiko/Batik, Stained Glass 2D, Isotype, USPTO Exploded Patent, Archival Bento Ledger).
   - Luôn tách bạch nguồn trong kho [`library/dna/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/README.md): **chỉ dùng tác phẩm do người thật làm (`ai_generated: false`, `dna_role: "material"`) làm ảnh neo chất liệu**; ảnh nguồn AI (`ai_generated: true`, `dna_role: "layout"`) chỉ dùng làm DNA bố cục/lưới/nhịp chữ để tránh vòng lặp "AI học AI".
3. **Tự Nghiên Cứu Sản Phẩm Sâu & Không Cố Định Thương Hiệu (*Auto Deep Research & Brand-Agnostic*):**
   - Hệ thống hoàn toàn **không khóa cứng vào bất kỳ thương hiệu hay ngành hàng nào**. Mỗi khi người dùng nêu 1 sản phẩm/thương hiệu cụ thể (vd: F&B, cà phê, thời trang, công nghệ, tài chính, y tế, bán lẻ...), **chủ động nghiên cứu sâu sản phẩm đó trước khi viết prompt**: đào ra con số xác thực, cơ chế hoạt động, phạm vi/ngoại lệ đắt giá, điểm khác biệt so với thị trường (USP), bảng màu nhận diện chuẩn & tải file **Logo chính thức của đúng thương hiệu đó** vào `jobs/<PROJECT>/assets/`.
4. **Chế Độ Mặc Định `PROMPT_ONLY` Theo 3 Mức Mật Độ Thông Tin:**
   - Mặc định chỉ xuất bộ prompt sạch (**130–265 từ tiếng Anh**, tùy theo 1 trong 3 Chế độ Mật độ Thông tin) để người dùng copy dán sang **Google Flow (Nano Banana 3)** — **không tự ý chạy sinh ảnh** trừ khi người dùng yêu cầu rõ ràng (*"tạo ảnh"*, *"vẽ thử"*, *"render mẫu"*).

---

## 2. Quy Trình Giao Tiếp Chuẩn (3 Bước · 2 Nhịp Chốt)
Mọi dự án mới đều đi theo **2 nhịp chốt tương tác** (tuyệt đối **không nhảy cóc xuất ngay `MASTER_PROMPTS.md`** trước khi người dùng duyệt xong 2 nhịp này; xem chi tiết tại [`guides/studio_workflow.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/studio_workflow.md)):

1. **Nhịp chốt 1 — Bước 1 (Khai thác & Chốt Nội dung):**
   - Nhận 1 trong 3 loại đầu vào: **(a) 1 ý tưởng thô**, **(b) vật liệu sẵn có** (ảnh, PDF, brochure, file trong workspace, text người dùng gửi), hoặc **(c) 1 link trang web**.
   - Chủ động nghiên cứu sâu sản phẩm/chủ đề (số liệu xác thực, cơ chế, USP, bảng màu & tải logo chính thức nếu gắn thương hiệu), đề xuất Chế độ Mật độ Thông tin (Mode 1/2/3) và trình bày **dàn ý nội dung tiếng Việt** để người dùng chốt trước.
2. **Nhịp chốt 2 — Bước 2 + Bước 3 (Chốt Phong cách & Định dạng xuất trong cùng 1 lượt):**
   - **Bước 2 (Đề xuất 3 phong cách):** Đưa **3 hướng phong cách khác biệt rõ rệt** từ [`guides/craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md) hoặc [`library/dna/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/README.md) (kèm chất liệu, cảm giác thị giác, lý do hợp đề bài và bảng màu) để người dùng chọn **chốt 1 phong cách** hoặc **xuất mỗi phong cách 1 cái**.
   - **Bước 3 (Chốt định dạng xuất):** Gợi ý sẵn **2 preset chuẩn Facebook mặc định** để chốt ngay cùng Bước 2:
     - **Preset FB-1 — Bộ 4 ảnh `1:1` (1080×1080):** Lưới 2×2 (4 hình ghép thành 1 ô vuông đều trên newsfeed Facebook, 0% bị crop mất chữ/logo).
     - **Preset FB-2 — Ảnh đơn hoặc Carousel `4:5` (1080×1350):** Khung dọc tối ưu diện tích hiển thị mobile *(hoặc mở rộng `3:4`, `16:9`, bố cục lai `1 dọc 4:5 + 3 vuông 1:1` khi yêu cầu)*.
   - **Quy tắc xuất khi chọn "Mỗi phong cách 1 cái":** Nếu xuất **Ảnh đơn** → xuất đủ **3 prompt hoàn chỉnh** (mỗi phong cách 1 bản). Nếu xuất **Bộ 4 ảnh** → xuất **3 prompt Khung 1 (`01/04`)** để người dùng test trên Google Flow trước, chốt phong cách ưng ý rồi mới xuất tiếp Khung 2–4 đồng bộ (trừ khi người dùng yêu cầu rõ xuất đủ cả 12 prompt).
- **Ngoại lệ *Fast-Track*:** Chỉ bỏ qua 2 nhịp hỏi khi người dùng đã ghi rõ đầy đủ **Nội dung + Phong cách/DNA + Định dạng** trong cùng một tin nhắn, hoặc đang chạy lệnh *"Học DNA ảnh này"* / *"Sửa ảnh trả về"*.

---

## 3. Cơ Chế "Học DNA Từ 1 Ảnh" (`guides/dna_engine.md`)
Bất cứ khi nào người dùng gửi 1 ảnh kèm yêu cầu *"Học DNA ảnh này"* / *"Học style này"*:
1. Mở soi trực tiếp ảnh bằng **`read_file`** (xác định nguồn do người thật làm hay do AI tạo).
2. Nạp ảnh vào kho bằng [`scripts/dna_vault.py`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/scripts/dna_vault.py) (`add --create-dna`, gắn đúng `--role` và `--ai-generated` nếu là ảnh AI).
3. Viết hoàn chỉnh thẻ DNA trong `library/dna/cards/<slug>.md` gồm **Style Lock Block (50–60 từ tiếng Anh)** đặt ngay đầu thẻ (tách bảng màu thành biến linh hoạt `[primary brand color]`, `[secondary accent]`) + **6 tầng Visual DNA** chi tiết.
4. Trả về link clickable tới thẻ DNA mới và sẵn sàng áp dụng cho mọi đề bài sau này.

---

## 4. Kiến Trúc Truyền Tải Thông Tin & Kỷ Luật Viết Prompt (V10.5)
Tuyệt đối **tránh bệnh "tiết kiệm thông tin quá đà"** (chỉ dán mỗi tên sản phẩm + 1 câu khẩu hiệu chung chung khiến poster thành thiệp trang trí vô hồn). Chọn đúng **1 trong 3 Chế độ Mật độ Thông tin (*Information Density Modes*)** ngay từ `brief.md` — mặc định ưu tiên **Mode 2 hoặc Mode 3** cho đề bài sản phẩm, bán hàng và giáo dục khách hàng:

| Chế độ thông tin | Mục tiêu & Ngữ cảnh sử dụng | Trần chữ Việt & Độ dài Prompt | Kỹ thuật thị giác đặc trưng |
| :--- | :--- | :--- | :--- |
| **Mode 1 — *Editorial Hook Poster*** | Tuyên ngôn thương hiệu, bìa mở đầu giàu cảm xúc, thông điệp định vị mạnh. | **30–55 từ VN** · Prompt **130–185 từ** | Logo chính thức + Tiêu đề 2 tầng đắt giá (phối 2 màu/con số) + 2 dòng chứng cứ ngắn + 1 ẩn dụ hình ảnh sắc & con dấu số liệu. |
| **Mode 2 — *Storytelling & Annotated Diagram*** *(Ưu tiên Carousel giáo dục & bán hàng)* | Phá định kiến, giải thích cơ chế, so sánh bài toán thực tế khiến người xem dừng đọc 5–10 giây. | **45–85 từ VN** · Prompt **160–225 từ** | Tiêu đề phản đề/câu hỏi thực tế + **2–3 gạch ý ngắn có từ khóa in đậm & mũi tên chốt `→`** + **Nhãn gắn trực tiếp vào vật thể (*Diegetic Labels*)** (in số trên bát/cốc, đóng dấu lên hóa đơn, ghi tên từng tầng mặt cắt). |
| **Mode 3 — *Product Spec Card & Technical Blueprint*** *(Ưu tiên tờ thông số chốt đơn)* | Tổng hợp đầy đủ quyền lợi/thông số sản phẩm để người xem lưu về và chuyển đổi ngay. | **65–110 từ VN** · Prompt **190–265 từ** | Khung **Diorama + 3 hộp thông số** (`Dành cho ai? / Quyền lợi / Điểm đắt giá`), **3 tầng thẻ tính năng ngang**, hoặc **Bản vẽ kỹ thuật Blueprint** có đường gióng `☑` nối tới bộ phận & con dấu số liệu nổi. |

### Quy Tắc Bắt Buộc Khi Ráp Prompt Cho Google Flow
- **Công thức 2 mảnh sạch định dạng:** Ghép **Style Lock Block (50–60 từ)** từ thẻ DNA hoặc [`guides/craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md) + **Nội dung chủ thể, Logo chính thức & Hệ thống thông tin phân cấp** trong khối ` ```text ` thuần tiếng Anh (không `--ar`, `--v`, `--style raw`, không `[placeholder]`). Mọi chữ tiếng Việt nằm trong `""`, đúng 100% chính tả và dấu thanh.
- **Tiêu đề có sức nặng & Phân cấp 2 màu tương phản:** Không viết tiêu đề kiểu brochure khô khan; ưu tiên 15 công thức tại [`guides/anti_slop.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/anti_slop.md) (đặc biệt nhóm tiêu đề 2 tầng gắn con số định vị, đối nghịch thị trường, thừa nhận ngược, bài toán tiền mặt thực tế). Sử dụng **phối 2 màu tiêu đề tương phản** hoặc **dải highlight nền đặc** để người xem đọc trúng ý cốt lõi trong 1.5 giây.
- **Hình minh họa biết nói (*Diegetic Labeling & Visual Proof*):** Tránh vẽ đồ vật trang trí rời rạc. Bất cứ khi nào có thể, biến chính vật thể thành biểu đồ/mặt cắt/đối chứng (cán cân, mặt cắt nhiều tầng, đường gióng chỉ thẳng bộ phận, dải ruy-băng mang mốc thời gian, con dấu số liệu).
- **Logo đúng thương hiệu đề bài & Chân trang linh hoạt (*Official Logo-First & Flexible Footer*):** Chủ động tải file `PNG`/`SVG` chính thức của đúng thương hiệu đề bài vào `jobs/<PROJECT>/assets/`, soi kiểm chứng qua `read_file`, và gọi đích danh trong prompt kèm câu khóa giữ nguyên 100% hình khối và màu gốc (cấm cố định thương hiệu cũ, cấm viết mơ hồ `"brand logo"`, cấm bỏ trống 25% đầu ảnh). Vùng chân trang chứa dải thông điệp chốt / thanh tiến trình `01/04` / CTA; chỉ chèn tên cá nhân hoặc hotline khi người dùng cung cấp cụ thể trong đề bài.
- **Anti-Slop theo ngữ cảnh & Vòng sửa ảnh trả về:** Kiểm định mọi prompt qua Cổng 8/8 tại [`guides/anti_slop.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/anti_slop.md). Khi người dùng gửi ảnh nháp từ Google Flow về, mở soi qua `read_file`, chẩn đoán tối đa 3 lỗi chính, chọn **`LOCAL_REPAIR`**, **`REBUILD`** hoặc **`STYLE_PIVOT`** và xuất **đúng 1 bản prompt hoàn chỉnh đã vá**.

---

## 5. Lưu Trữ & Cấu Trúc Dự Án
- Mỗi dự án nằm gọn trong `jobs/<PROJECT_NAME>/`: `brief.md` · `MASTER_PROMPTS.md` · `assets/` (logo/tư liệu gốc) · `refs/` (ảnh tham chiếu riêng nếu có) · `samples/` (ảnh chạy thử & bản chốt).
- Không tạo bản sao rác (`*_v2_final`), luôn trả link clickable `[Tên file](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/...)`.

---

## 6. Bản Đồ Workspace V10.5
- **Cẩm nang (`guides/`):**
  - [`craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md) — **32 công thức** chất liệu thủ công & đồ họa thông số (**14 lõi Trục A–D** + **18 mở rộng Trục E–H**) & kỹ thuật Diegetic Labeling.
  - [`dna_engine.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/dna_engine.md) — Giáo trình Học DNA từ 1 ảnh, Style Lock Block & săn tác phẩm thật.
  - [`anti_slop.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/anti_slop.md) — Lọc AI-Slop theo ngữ cảnh, **15 công thức tiêu đề** giàu sức hút, 3 chế độ mật độ chữ, Test 100px & `LOCAL_REPAIR` / `REBUILD`.
  - [`studio_workflow.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/studio_workflow.md) — Quy trình giao tiếp 2 nhịp chốt (3 bước), 5 bước thực thi (`PROMPT_ONLY`), 2 kịch bản Carousel 4 khung & thông số `gemini-nano-banana-3`.
- **Kho tài nguyên (`library/`):** [`dna/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/README.md) (Kho Visual DNA hợp nhất + `index.json`), [`typography/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/typography/MASTER_FONT_CATALOG.md) (12 nhóm font & phối chữ 2 màu hòa chất liệu).
- **CLI (`scripts/`):** [`dna_vault.py`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/scripts/dna_vault.py) (5 lệnh: `add`, `list`, `show`, `fusion-args`, `remove`).
