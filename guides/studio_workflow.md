# Studio Workflow — Quy Trình Giao Tiếp 2 Nhịp Chốt, 5 Bước Thực Thi & Bộ 4 Ảnh (V10.5)

Quy trình thực chiến của **Tactile Craft & Visual DNA Studio V10.5** cho cả **Single Poster / Product Spec Card** lẫn **Bộ 4 ảnh đồng bộ (Lưới 2×2 `1:1` / Carousel `4:5`)**, tối ưu cho chế độ mặc định **`PROMPT_ONLY`** dán trực tiếp vào **Google Flow (Nano Banana 3)**.

---

## 1. Ba Chế Độ Vận Hành Hệ Thống
- **`PROMPT_ONLY` *(Mặc định)*:** Chủ động nghiên cứu sâu sản phẩm & thương hiệu của đề bài, chọn Chế độ Mật độ Thông tin + DNA/chất liệu và xuất bộ prompt sạch **130–265 từ** để bạn tự chạy trên **Google Flow (Nano Banana 3)**. Tuyệt đối **không tự gọi sinh ảnh AI** khi chưa được yêu cầu.
- **`DIRECT_IMAGE`:** Kích hoạt chỉ khi bạn yêu cầu rõ ràng (*"tạo ảnh luôn"*, *"vẽ thử mẫu"*...) — gọi `image-generator` hoặc `gemini-nano-banana-3`, mở soi ảnh thật bằng `read_file` và lưu vào `jobs/<PROJECT>/samples/`.
- **`HYBRID`:** Vừa xuất `MASTER_PROMPTS.md` cho Google Flow vừa chạy sinh ảnh mẫu kiểm chứng tại chỗ khi bạn yêu cầu cả hai.

---

## 2. Quy Trình Giao Tiếp Chuẩn Với Người Dùng (3 Bước · 2 Nhịp Chốt)

Để tránh việc AI tự ý phỏng đoán góc nhìn, chọn lệch gu hoặc xuất sai tỷ lệ khung hình, mọi dự án mới **bắt buộc đi qua 2 nhịp chốt tương tác** trước khi xuất `MASTER_PROMPTS.md`:

| Nhịp giao tiếp & Phạm vi | Việc AI chủ động thực hiện trước khi hỏi | Quyết định người dùng chốt để đi tiếp |
| :--- | :--- | :--- |
| **Nhịp chốt 1 · Bước 1**<br>*Khai thác & Chốt Nội dung* | Tiếp nhận 1 trong 3 đầu vào: **1 ý tưởng thô**, **vật liệu sẵn có** (ảnh, PDF, brochure, file dự án, text dán), hoặc **1 link trang web**. Tự nghiên cứu sâu số liệu/cơ chế/USP, tải logo chính thức (nếu có hãng), đề xuất Mode 1/2/3 và lên dàn ý chữ Việt + nhãn vật thể dự kiến. | Duyệt nội dung, sửa/chốt góc tiếp cận hoặc bổ sung số liệu, thông điệp ưu tiên trước khi chuyển sang bước chọn phong cách. |
| **Nhịp chốt 2 · Bước 2 + Bước 3**<br>*Chọn Phong cách & Định dạng xuất* | Gom gọn cả 2 quyết định vào **cùng 1 lượt**: (1) đề xuất **3 phong cách khác biệt rõ rệt** từ 32 công thức (14 lõi + 18 mở rộng) hoặc kho `library/dna/` kèm bảng màu & lý do hợp đề bài; (2) đưa sẵn **2 preset định dạng chuẩn Facebook mặc định** cùng chế độ xuất (`PROMPT_ONLY` mặc định). | Chọn **1 phong cách** hoặc **xuất mỗi phong cách 1 cái**, đồng thời chốt định dạng đầu ra (**Preset FB-1 `1:1` bộ 4 ảnh** hay **Preset FB-2 `4:5` ảnh đơn/Carousel**, hoặc tỷ lệ khác). |

### Hai Preset Định Dạng Chuẩn Facebook Mặc Định (Bước 3)
- **Preset FB-1 — Bộ 4 ảnh `1:1` (`1080×1080` / `1200×1200`):** Chuẩn tuyệt đối cho bài đăng Facebook hiển thị **lưới 2×2 (4 hình ghép thành 1 ô vuông đều)** trên newsfeed, giữ trọn logo ở đỉnh và chân trang ở đáy mà không bị Facebook crop mép.
- **Preset FB-2 — Ảnh đơn hoặc Carousel `4:5` (`1080×1350`):** Tỷ lệ dọc tối ưu diện tích màn hình điện thoại cho bài đăng 1 ảnh nổi bật hoặc chuỗi Carousel vuốt ngang Facebook/Instagram.
- *(Tùy chọn mở rộng khi đề bài yêu cầu riêng: bố cục 4 ảnh lai **`1 ảnh chính dọc 4:5 + 3 ảnh phụ vuông 1:1`**, poster dọc **`3:4`**, hoặc banner ngang **`16:9`**.)*

### Ma Trận Đầu Ra Khi Kết Hợp Bước 2 × Bước 3

| Lựa chọn Phong cách (Bước 2) | Với Ảnh đơn (`4:5` / `1:1` / `3:4`) | Với Bộ 4 ảnh (`1:1` lưới 2×2 hoặc `4:5` Carousel) |
| :--- | :--- | :--- |
| **Chốt 1 phong cách** | Xuất trọn vẹn **1 prompt hoàn chỉnh** trong `MASTER_PROMPTS.md`, kiểm định 8/8 Anti-Slop. | Xuất trọn **4 prompt đồng bộ (`01/04 → 04/04`)** khóa cùng 1 `Style Lock Block` và hướng dẫn nạp ảnh Khung 1 + Logo lên Google Flow. |
| **Xuất mỗi phong cách 1 cái** *(3 phong cách)* | Xuất **3 prompt hoàn chỉnh** tương ứng 3 phong cách (cùng nội dung đã chốt ở Bước 1) để người dùng chạy đối chiếu trực tiếp. | Xuất **3 prompt Khung 1 (`01/04`)** — mỗi phong cách 1 ảnh đại diện để test thực tế trên Google Flow trước; sau khi người dùng chốt phong cách thắng cuộc mới viết tiếp Khung 2–4 đồng bộ *(chỉ xuất đủ 12 prompt ngay khi người dùng yêu cầu rõ)*. |

> **Ngoại lệ *Fast-Track* (Chống rườm rà):** Nếu trong tin nhắn đầu tiên người dùng đã cung cấp rõ đủ cả **Nội dung + Phong cách/DNA + Định dạng** (hoặc đang chạy tác vụ chuyên biệt như *"Học DNA ảnh này"*, *"Sửa ảnh trả về"*), AI tóm tắt xác nhận ngắn và thực thi thẳng không dừng hỏi lại vòng vo.

---

## 3. Quy Trình 5 Bước Thực Thi Nội Bộ Cho Mỗi Dự Án (`jobs/<PROJECT_NAME>/`)

### Bước 1 — Nghiên Cứu Sâu Sản Phẩm & Chốt Nội Dung *(Nhịp chốt 1 → `jobs/<PROJECT_NAME>/brief.md`)*
Hệ thống **không cố định bất kỳ thương hiệu nào**. Ngay khi người dùng đưa 1 ý tưởng thô, bộ vật liệu sẵn có hoặc 1 URL website, **chủ động nghiên cứu sâu sản phẩm/chủ đề đó** trước khi viết prompt, rồi chốt đủ 8 đầu mục (trình bày phần cốt lõi để người dùng duyệt tại **Nhịp chốt 1**):
1. **Nghiên cứu sản phẩm ở độ sâu thuyết phục (*Deep Product Research*):** Không dừng ở khẩu hiệu chung chung — đào ra **con số thật, cơ chế hoạt động, phạm vi/ngoại lệ đắt giá, so sánh vượt trội với mặt bằng chung, quy cách/mức giá xác thực** và ngữ cảnh đời thật. Tuyệt đối không bịa số liệu hay cam kết sai quy định ngành.
2. **Chọn 1 trong 3 Chế Độ Mật Độ Thông Tin (*Information Density Mode*):**
   - **Mode 1 — *Editorial Hook Poster* (`30–55 từ VN` · Prompt `130–185 từ`):** Dùng cho tuyên ngôn thương hiệu, bìa mở đầu hoặc thông điệp cảm xúc cao (Logo + Tiêu đề 2 tầng sắc + 2 dòng chứng cứ + 1 ẩn dụ/huy chương số liệu + Chân trang).
   - **Mode 2 — *Storytelling & Annotated Diagram* (`45–85 từ VN` · Prompt `160–225 từ` — *Mặc định cho Carousel giáo dục & bán hàng*):** Dùng khi cần lập luận, đập tan định kiến hoặc giải thích cơ chế — kết hợp tiêu đề 2 tầng + **2–3 gạch ý ngắn chốt mũi tên `→`** + **nhãn/số gắn trực tiếp lên vật thể minh họa (*Diegetic Labels*)**.
   - **Mode 3 — *Product Spec Card & Technical Blueprint* (`65–110 từ VN` · Prompt `190–265 từ` — *Mặc định cho tờ thông số sản phẩm*):** Dùng khi người xem cần đủ dữ liệu để lưu lại và hỏi mua ngay — kết hợp **Diorama + 3 hộp thông số** (`Dành cho ai? / Quyền lợi / Điểm đắt giá`), **3 tầng thẻ tính năng ngang**, hoặc **Bản vẽ kỹ thuật có đường gióng `☑` + con dấu số liệu**.
3. **Định dạng & Tỷ lệ (chốt tại Nhịp chốt 2):** Ưu tiên 2 preset chuẩn Facebook — **Preset FB-1: Bộ 4 ảnh `1:1` (lưới 2×2 = 4 hình 1 ô vuông không bị crop)** hoặc **Preset FB-2: Ảnh đơn / Carousel `4:5`** *(mở rộng `3:4`, `16:9` hoặc bố cục lai `1 dọc 4:5 + 3 vuông 1:1` khi có yêu cầu)*.
4. **Khán giả, Định kiến & Insight đời thật:** Người xem đang nghi ngờ, e ngại hay muốn biết điều gì nhất? Vật thể đời thường nào giúp họ hiểu ngay trong 2 giây?
5. **Tông giọng & Điều cấm kỵ:** Cảm xúc chủ đạo + các hình ảnh nhạy cảm hoặc lỗi tuân thủ ngành cần tránh.
6. **Bảng màu & Logo chính thức của đúng thương hiệu đề bài:** Rút đúng màu nhận diện thương hiệu (**1 màu chính `[primary brand color]` + 1 màu phụ `[secondary accent]`** trên nền giấy/bản vẽ hài hòa); **chủ động tìm/tải file logo chính thức (`PNG`/`SVG`)** của đúng thương hiệu đó, lưu vào `assets/` và soi kiểm chứng qua `read_file` để đính kèm làm Reference Image trên Google Flow.
7. **Kịch bản Copy phân cấp & Nhãn trong tranh (*Copy + Diegetic Labels*):** Chốt trước toàn bộ chữ tiếng Việt (chính tả, dấu thanh, con số đã xác thực) cho từng tầng: *Header/Tag → Tiêu đề 2 tầng → Dẫn giải/Bullet `→` → Nhãn gắn trực tiếp vào vật thể minh họa → Hộp thông số / Chân trang*.
8. **Trạng thái ảnh neo DNA & Footer tùy chọn:** Dùng thẻ DNA sẵn trong [`library/dna/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/README.md) hay công thức trong [`guides/craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md); xác định vùng chân trang dùng thông điệp chốt / thanh tiến trình / CTA hay có thông tin liên hệ do người dùng cung cấp.

### Bước 2 — Đề Xuất 3 Phong Cách & Chốt Định Dạng *(Nhịp chốt 2 — Ghép #01–#14 hoặc DNA)*
- **Nếu đã có thẻ DNA phù hợp trong `library/dna/`:** Chạy `python scripts/dna_vault.py list` / `show <slug>` để lấy trực tiếp **Style Lock Block (50–60 từ)** đưa vào 1 trong 3 phương án đề xuất (hoặc dùng thẳng khi người dùng chỉ định trước). Nếu thẻ DNA đó là `ai_generated: true` (`dna_role: "layout"`), chỉ học bố cục và kết hợp thêm từ khóa vật liệu thật.
- **Đề xuất 3 phong cách + chốt định dạng trong cùng 1 lượt (Nhịp chốt 2):** Luôn đưa **3 hướng thuộc 3 chất liệu / ngôn ngữ đồ họa khác nhau** từ [`guides/craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md) ăn khớp với Chế độ Thông tin đã chốt ở Bước 1 (ưu tiên phối **2 công thức lõi + 1 công thức mở rộng** hoặc tùy chỉnh theo đặc thù ngành để tránh loãng lựa chọn), kèm 2 preset định dạng Facebook mặc định (`Preset FB-1: Bộ 4 ảnh 1:1` vs `Preset FB-2: Ảnh đơn/Carousel 4:5`):
  - *Mode 1:* Lõi (`#01 Paper-Cut`, `#04 Gouache`, `#08 Linocut`, `#12 Embroidery`) + Mở rộng (`#15 Letterpress`, `#16 Cyanotype`, `#24 Đông Hồ`, `#25 Sơn Mài`).
  - *Mode 2:* Lõi (`#06 Editorial Ink Comic`, `#10 Copperplate`, `#01 Paper-Cut`, `#07 Risograph`) + Mở rộng (`#19 Ligne Claire`, `#22 Polish Poster`, `#30 Isotype`, `#32 Archival Bento Ledger`).
  - *Mode 3:* Lõi (**#13 Technical Blueprint**, **#14 Modular Paper-Cut Spec Card**) + Mở rộng (`#20 Swiss Grid`, `#30 Isotype Pictogram`, `#31 USPTO Exploded Patent`, `#32 Archival Bento Ledger`).

### Bước 3 — Ráp Prompt 2 Mảnh Chuẩn Flow *(Chỉ chạy sau khi qua Nhịp chốt 2 → `MASTER_PROMPTS.md`)*
Ráp chuẩn theo công thức **2 mảnh** trong khối ` ```text ` thuần tiếng Anh sạch (không `--ar`, `--v`, `--style raw`, không `[placeholder]`), tổng độ dài theo đúng Mode đã chọn (**130–265 từ**):
1. **Mảnh 1 — `Style Lock Block` (50–60 từ):** Chất liệu thật / hệ bản vẽ + cấu trúc bố cục + 1 hướng sáng + 2–3 khuyết điểm thủ công (hoặc chi tiết lưới/thước kỹ thuật với #13 Blueprint) + bảng màu đúng thương hiệu đề bài + chất liệu chữ hòa nền.
2. **Mảnh 2 — `Subject, Official Logo & Hierarchical Copy` (80–205 từ):** Tổ chức đầy đặn theo đúng tầng thị giác:
   - *Header gọn & Logo chính thức:* Gọi **đích danh Logo chính thức của đúng thương hiệu đề bài** (`places the exact official <Brand Name> logo from the attached reference image cleanly at top-center [or top-left], preserving original mark geometry and colors`), kết hợp nhãn phân khúc/số khung (`01/04`) hoặc viền khung biên tập, tuyệt đối không bỏ trống 25% đầu ảnh.
   - *Tiêu đề 2 tầng tương phản & Dẫn giải:* Nêu rõ **phối 2 màu chữ tương phản** (hoặc dải highlight nền đặc) cho Tiêu đề chính trong `""`, theo sau là 2 dòng chứng cứ ngắn (Mode 1) hoặc 2–3 gạch ý ngắn kèm mũi tên chốt `→` (Mode 2).
   - *Minh họa biết kể chuyện + Nhãn gắn vật thể (*Diegetic Labels*):* Mô tả 1–3 vật thể/mặt cắt/cán cân/sơ đồ giàu chi tiết thủ công (0 người chụp thật / 0 3D CGI), **chỉ rõ chữ/số nào gắn trực tiếp lên vật thể nào** (vd: chữ in trên thân cốc, dấu đỏ đóng lên hóa đơn, nhãn ghi trên tầng móng/tầng mái, đường gióng đứt nét `☑` chỉ vào từng bộ phận, con dấu/huy chương số liệu nổi).
   - *Hộp thông số (Mode 3) & Chân trang neo đáy:* Với Mode 3, bố trí 3 khung thông số bo góc đều nhau (`Dành cho ai? / Quyền lợi / Điểm đắt giá`) hoặc 3 tầng thanh tính năng ngang có icon. Khép đáy bằng dải thông điệp chốt, dải mốc, thanh tiến trình hoặc CTA/thông tin liên hệ (khi người dùng yêu cầu).

Ghi rõ Chế độ Thông tin (`Mode 1/2/3`), tỷ lệ khung hình, nguồn DNA/chất liệu, bảng màu và danh sách ảnh tham chiếu ngay phía trên khối ` ```text `.

### Bước 4 — Kiểm Duyệt Cổng 8/8 Anti-Slop
Trước khi bàn giao `MASTER_PROMPTS.md`, tự chấm đủ **8/8 tiêu chí + Test thu nhỏ 100px** tại [`guides/anti_slop.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/anti_slop.md).

### Bước 5 — Vòng Phản Hồi & Sửa Ảnh Trả Về (`LOCAL_REPAIR` / `REBUILD` / `STYLE_PIVOT`)
Khi bạn mang ảnh nháp tạo trên Google Flow quay lại:
- Mở soi ảnh thật qua **`read_file`**, kiểm tra đủ 6 tiêu chí *Post-Render Visual Audit* (bao gồm độ sắc nét của dấu tiếng Việt trong hộp thông số và nhãn trên vật thể).
- Chẩn đoán gọn tối đa 3 lỗi chính → nêu nguyên nhân trong prompt → chọn `LOCAL_REPAIR`, `REBUILD` hoặc `STYLE_PIVOT` → xuất **đúng 1 prompt đầy đủ đã vá**.

---

## 4. Hai Kịch Bản Bộ 4 Ảnh Giàu Thông Tin Trên Google Flow (`1:1` Lưới 2×2 / `4:5` Carousel)

Mỗi khung trong Carousel phải **đứng độc lập vẫn hiểu giá trị**, có con số hoặc luận điểm thật — tuyệt đối không tách 1 câu slogan vô hồn ra làm 4 khung:

### Kịch Bản A — Giáo Dục Thị Trường & Lật Định Kiến *(Mode 2 — Hợp #06 Editorial Ink Comic / #10 Etching)*
- **`Khung 1 (01/04 — Hook Phản Đề):`** Gọi thẳng nỗi nghi ngờ lớn nhất của khách hàng bằng câu hỏi hoặc phép so sánh đời thường + thừa nhận ngược kéo người đọc vuốt tiếp (có nhãn số liệu gắn ngay trên vật thể quen thuộc).
- **`Khung 2 (02/04 — Điểm Mù Thực Tế):`** Bóc trần lỗ hổng / chi phí ẩn bằng 2 gạch ý ngắn + mũi tên `→` + tranh minh họa đối chiếu Trái/Phải có nhãn rõ ràng.
- **`Khung 3 (03/04 — Bài Toán Cụ Thể / Cơ Chế):`** Đưa con số thực tế (tỷ lệ %, mốc năm, số tiền cụ thể) lên cán cân, biểu đồ hoặc sơ đồ đối chứng có dấu nổi.
- **`Khung 4 (04/04 — Công Thức Chốt & Tuyên Ngôn):`** Đúc kết thành 1 mô hình dễ nhớ (*Tầng móng – Tầng mái*, *Công thức 8/92*, *2 chân kiềng*) + tuyên ngôn chốt + CTA rõ ràng.

### Kịch Bản B — Trình Diễn Sản Phẩm Chuyên Sâu *(Mode 2 + Mode 3 — Hợp #13 Technical Blueprint / #14 Modular Paper-Cut)*
- **`Khung 1 (01/04 — Toàn Cảnh & Định Vị):`** Logo chính thức + Tên sản phẩm + Con số/Lợi ích định vị mạnh nhất + Hình chủ thể trung tâm kèm 2 nhãn thông số nổi bật nhất và dải mốc chân trang.
- **`Khung 2 (02/04 — Trụ Cột Quyền Lợi / Cơ Chế #1):`** Đánh sâu vào tính năng/mốc đầu tiên kèm con số cụ thể, 2–3 checklist có đường gióng `☑` hoặc nhãn gắn trực tiếp vào vật thể + con dấu số liệu nổi.
- **`Khung 3 (03/04 — Trụ Cột Quyền Lợi / Cơ Chế #2):`** Đánh sâu vào tính năng/mốc thứ hai (tạo nhịp tiến triển rõ rệt so với Khung 2) kèm bằng chứng cụ thể và dải nhấn phụ ở đáy.
- **`Khung 4 (04/04 — Đặc Quyền Vượt Trội & CTA):`** Xếp **3 tầng thẻ ngang** so sánh điểm đắt giá nhất của sản phẩm (mỗi tầng: 1 icon đồng chất liệu + 1 cụm in đậm + 1 dòng giải thích ngắn) + dải CTA chốt ở đáy.

### Kỹ Thuật Khóa Đồng Bộ 4 Khung Trên Google Flow (Nano Banana 3)
1. **Khóa nguyên văn 1 `Style Lock Block` (50–60 từ)** và đúng 1 bảng màu ở cả 4 prompt — chỉ thay nội dung, nhãn và minh họa từng khung.
2. **Bước A:** Đính kèm **file Logo gốc (`PNG`/`SVG`)** làm Reference Image để sinh **Khung 1** trước; soi kỹ chất liệu, độ nét dấu tiếng Việt ở nhãn/hộp chữ, tỷ lệ logo và bố cục cho tới khi ưng ý tuyệt đối.
3. **Bước B:** Tải **cùng lúc ảnh Khung 1 đã chốt + file Logo gốc** lên Google Flow làm **Reference Images** cho Khung 2, Khung 3 và Khung 4 (kèm câu nhắc giữ đồng bộ chất liệu, vị trí logo, hệ màu chữ và chỉ báo `02/04`→`04/04` từ Khung 1).

---

## 5. Thông Số Kỹ Thuật Nano Banana 3 (`image-generator` & `gemini-nano-banana-3`)

Áp dụng khi chạy ở chế độ `DIRECT_IMAGE` / `HYBRID` hoặc khi cần chữ siêu nhỏ chỉnh sửa được bằng `svg_layering` (rất hữu ích cho Mode 3 nhiều thông số):

| Nhu cầu chuyên sâu | Lệnh `gemini-api` CLI (`-m gemini-nano-banana-3`) | Lưu ý kỹ thuật để tránh lỗi API |
| :--- | :--- | :--- |
| **Ảnh 4K / 8K & 1–14 ảnh tham chiếu** | `gemini-api image "<prompt>" -m gemini-nano-banana-3 -i ref1.jpg -i ref2.png --image-size 4K --aspect-ratio 4:5 --out "jobs/<PROJECT>/samples/render.png"` | `8K` dùng trên `v1beta`; bỏ `max_output_tokens`; timeout `>= 300s` cho `4K`/`8K`, SVG hoặc tách lớp. |
| **Nền trong suốt RGBA PNG** | `gemini-api image "<prompt>" -m gemini-nano-banana-3 --background transparent --output-mime-type image/png --image-size 2K --out "jobs/<PROJECT>/samples/asset.png"` | Không ghép `background="transparent"` với `image/jpeg` (API trả lỗi `400`). |
| **Tách 3–6 lớp PNG đồng bộ** | `google-genai >= 3.8.0` (`v1beta`): `background="auto"`, `mime_type="image/png"`, khớp `aspect_ratio`, `thinking_level="high"`, nhắc model không crop/căn giữa lại. | Lớp 0 là nền opaque, các lớp 1..N là vật thể/chữ RGBA PNG trong suốt đúng tọa độ gốc. |
| **Poster / Spec Card SVG có `<text>` chỉnh được** | `gemini-api image "<prompt>" -m gemini-nano-banana-3 --task svg_layering --thinking-level high --out "jobs/<PROJECT>/samples/poster.svg"` | Chạy single-turn (không `previous_interaction_id`, không tools); lý tưởng cho **Mode 3** khi cần sửa số liệu sau này. |
| **Sửa cục bộ bằng mặt nạ (`--mask`)** | `gemini-api image "<edit_prompt>" -m gemini-nano-banana-3 -i "jobs/<PROJECT>/samples/v1.png" --mask "jobs/<PROJECT>/samples/mask.png" --out "jobs/<PROJECT>/samples/v2.png"` | Mask PNG lossless cùng kích thước ảnh gốc: vùng trắng (`> 127`) sửa, vùng đen giữ nguyên 100%. |
| **Nâng độ phân giải (`upscale`)** | `gemini-api image -m gemini-nano-banana-3 -i "jobs/<PROJECT>/samples/v1.png" --task upscale --image-size 4K --out "jobs/<PROJECT>/samples/v1_4k.png"` | Truyền 1–14 ảnh đầu vào, **không** truyền text prompt và bỏ `aspect_ratio`; lên `8K` cần ảnh nguồn `>= 2K`. |

---

## 6. Cấu Trúc Thư Mục Dự Án Chuẩn & Bàn Giao

```text
jobs/<PROJECT_NAME>/
├── brief.md              # Nghiên cứu sâu sản phẩm, Mode 1/2/3, màu/logo thương hiệu & kịch bản copy + nhãn
├── MASTER_PROMPTS.md     # Prompt chuẩn Flow (130–265 từ tùy Mode) đạt 8/8 Anti-Slop
├── assets/               # Logo chính thức, tài liệu thương hiệu (nếu có)
├── refs/                 # Ảnh tham chiếu riêng của dự án (nếu có)
└── samples/              # Ảnh chạy thử / bản chốt đã soi qua read_file
```

Luôn trả link clickable dùng dấu `/`: `[Tên file](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/jobs/<PROJECT_NAME>/<ten_file>)`.
