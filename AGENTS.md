# VISUAL DNA STUDIO V11 — ROOT AUTHORITY

Hệ thống **nghiên cứu sản phẩm sâu, thiết kế hình ảnh có gu đa họ thẩm mỹ, gắn logo chuẩn theo từng hãng trên Google Flow (Nano Banana 3)** — cấu trúc **2 lớp**: lõi dùng chung cho mọi ngành + mô-đun chuyên sâu **Bảo hiểm Nhân thọ** (ưu tiên **Manulife**, **AIA**).

---

## 1. Năm Nguyên Tắc Cốt Lõi V11

1. **Ưu Tiên Số 1 Là Tính Sáng Tạo Độc Bản — Không Rập Khuôn Ngành Hay Bố Cục (*5 Visual Families*):**
   - Không đóng khung phong cách nào chỉ dành cho ngành nào: mọi chất liệu trong **39 công thức / 5 họ thị giác** tại [`guides/styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/styles.md) (từ **Sơn Mài, Khắc Đồng tiền giấy, Thủy Mặc, Pochoir Art Deco, Đông Hồ** cho đến **Swiss Grid, Bauhaus, Editorial, Still Life, Blueprint**) đều có thể ứng dụng đột phá cho **Bảo hiểm / Tài chính** hay bất kỳ ngành nào — miễn có **ý niệm thị giác bất ngờ ăn khớp câu chuyện** và **vùng thở sạch cho chữ**.
   - Khi xuất nhiều phương án cho cùng 1 đề bài, **BẮT BUỘC khác biệt ở cả 3 tầng: khác Ý niệm ẩn dụ · khác Cấu trúc bố cục · khác Chất liệu thẩm mỹ** — cấm lặp lại cùng 1 khung xương (vd: 3 hộp `01/02/03`) hay cùng 1 hình ảnh (vd: 3 bậc thang) rồi chỉ thay lớp da.
   - 5 họ thị giác cùng **21 ảnh DNA người thật làm** tại [`library/dna/gallery.html`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/gallery.html):
     1. **Thủ công & In ấn (`craft`)** — Sơn Mài mài lì, Khắc đồng tiền giấy, Pochoir Art Deco, Cắt giấy nổi, Risograph, Khắc gỗ/Lino, Thủy mặc, Gouache, Đông Hồ, Letterpress, Cyanotype...
     2. **Đồ họa Poster Hiện đại (`graphic`)** — Swiss Grid, Bauhaus, Polish Poster siêu thực, Tối giản Nhật Bản, Mảng màu phẳng.
     3. **Minh họa Biên tập Đương đại (`editorial`)** — Vector hạt nhiễu (*stipple grain*), Minh họa ý niệm tạp chí (NYT/Monocle), Ligne Claire / New Yorker.
     4. **Tĩnh vật Dàn dựng *không người* (`still_life`)** — Tĩnh vật đơn sắc, Flat-lay mảng màu tương phản, Tĩnh vật điêu khắc cân bằng, Vải lanh ánh sáng bên.
     5. **Đồ họa Thông số & Sơ đồ (`spec`)** — Blueprint CAD, Thẻ giấy cắt nổi, Lưới tọa độ sáng, Thước đo ẩn dụ tạp chí, Bản vẽ sáng chế tách lớp, Isotype.
2. **Chống "Mùi AI" Bằng Chất Liệu Thật & Bố Cục Có Gu:**
   - **Cấm tuyệt đối:** Người chụp ảnh thật, chân dung/bàn tay tả thực, nhân vật 3D CGI nhựa bóng, bokeh phố đêm cam-xanh, ẩn dụ sáo mòn (khiên/ô/tim/nhà phát sáng). *(Cho phép vật thể chụp tĩnh vật không người và nhân vật vẽ tay phẳng 2D tối giản khi hợp câu chuyện.)*
   - **Khóa ảnh neo do người thật làm:** Kho [`library/dna/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/README.md) ưu tiên ảnh nguồn người thật (`ai_generated: false`); ảnh AI (nếu có) bắt buộc gắn `dna_role: "layout"` và không bao giờ dùng làm neo bề mặt.
   - **Viết prompt khẳng định (*Positive Framing*):** Không chèn chuỗi phủ định lặp vô ích (`strictly zero humans, no hands, zero 3D CGI...`) vào đầu prompt vì dễ gây kích hoạt ngược; thay bằng mô tả rõ chất liệu thật, hướng sáng vật lý, hạt giấy/mực/phim thật và khóa ở Cổng kiểm duyệt.
3. **Nội Dung "Vừa Đủ" — Không Nhạt, Không Nhồi Chữ:**
   - Mặc định mỗi ảnh chỉ chở **1 ý chính + 1 con số neo + tối đa 3 ý phụ ngắn** (**Chế độ Cân Bằng: 35–65 từ VN · Prompt 130–205 từ EN**).
   - Chi tiết điều kiện, ngoại lệ, giải thích sâu và lưu ý pháp lý **đẩy xuống Caption Facebook đi kèm** thay vì nhồi lên ảnh. *(Chỉ dùng Mode Tối Giản 20–35 từ VN cho ảnh tuyên ngôn/tĩnh vật, hoặc Mode Thông Số 55–80 từ VN tối đa cho thẻ tóm tắt.)*
4. **Logo Chuẩn Theo Từng Hãng Trên Google Flow (`library/brands/`):**
   - Mỗi hãng có **1 nguồn sự thật duy nhất** trong [`library/brands/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/brands/README.md) (sẵn **Manulife**, **AIA**, Daiichi Life, Generali) gồm `logo_flow_whitebg.png` và **Logo Lock Phrase** trong `brand.md`.
   - Khi làm cho thương hiệu khác ngoài kho, tự nghiên cứu bảng màu, tải logo chính thức và tạo thêm 1 thư mục `library/brands/<brand>/`.
5. **Lõi Đa Ngành + Mô-Đun Bảo Hiểm Nhân Thọ:**
   - Mặc định vận hành ở chế độ **`PROMPT_ONLY`** (chỉ sinh ảnh trực tiếp khi người dùng yêu cầu).
   - Khi đề bài là **Bảo hiểm Nhân thọ / Sức khỏe**, tự động áp dụng [`industries/life_insurance/playbook.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/industries/life_insurance/playbook.md) (kho ẩn dụ chống sáo mòn + Cổng tuân thủ pháp lý VN + mẫu Caption). Khi làm ngành khác, chỉ chạy lớp lõi.

---

## 2. Quy Trình Giao Tiếp Chuẩn (2 Nhịp Chốt)

Mọi dự án mới đi qua **2 nhịp chốt** (xem chi tiết tại [`guides/studio_workflow.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/studio_workflow.md)):
1. **Nhịp chốt 1 — Nội dung, Góc nhìn & Caption:** Nhận ý tưởng / tài liệu / URL → tự nghiên cứu sâu số liệu xác thực → đề xuất chế độ mật độ chữ + dàn ý tiếng Việt từng khung + ẩn dụ hình ảnh không sáo mòn để người dùng chốt.
2. **Nhịp chốt 2 — Chọn 3 Phong Cách Đa Họ & Định Dạng Xuất:** Đề xuất **3 phong cách thuộc 3 họ khác nhau** (kèm mã DNA trong [`library/dna/gallery.html`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/gallery.html) để người dùng chọn bằng mắt) + chốt định dạng chuẩn Facebook (**Preset FB-1: Bộ 4 ảnh `1:1` lưới 2×2** — trong đó **Khung 1 bố cục Hero khác biệt hẳn Khung 2–4 để tránh lặp photocopy** — hoặc **Preset FB-2: Ảnh đơn / Carousel `4:5`**).
- **Ngoại lệ *Fast-Track*:** Bỏ qua hỏi vòng vo nếu người dùng đã chốt đủ Nội dung + Phong cách + Định dạng trong 1 tin nhắn, hoặc đang chạy *"Học DNA ảnh này"*, *"Săn phong cách Pinterest"*, *"Sửa ảnh trả về"*.

---

## 3. Bản Đồ Workspace V11 (Một Nguồn Sự Thật Duy Nhất)

- **Hướng dẫn (`guides/`):**
  - [`styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/styles.md) — Hệ 5 họ thẩm mỹ (39 công thức chọn lọc) & kỹ thuật Diegetic Labeling.
  - [`dna_engine.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/dna_engine.md) — Học DNA từ 1 ảnh + quy trình thu thập Pinterest tự động qua Chrome (`cua-driver` + `dna_vault.py inbox-*`).
  - [`quality_gate.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/quality_gate.md) — Chống mùi AI, mật độ chữ "vừa đủ", 12 công thức tiêu đề, Cổng 8/8 & vòng sửa ảnh (`LOCAL_REPAIR` / `REBUILD` / `STYLE_PIVOT`).
  - [`studio_workflow.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/studio_workflow.md) — Quy trình 2 nhịp chốt, nhịp Carousel chống lặp khuôn, Google Flow checklist & thông số Nano Banana 3.
- **Tài nguyên (`library/`):**
  - [`brands/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/brands/README.md) — Brand Kit + `logo_flow_whitebg.png` + Logo Lock Phrase (Manulife, AIA, Daiichi Life, Generali).
  - [`dna/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/README.md) — 21 ảnh Visual DNA người thật làm (`index.json`, `cards/`, `gallery.html`).
  - [`typography/MASTER_FONT_CATALOG.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/typography/MASTER_FONT_CATALOG.md) — Phối chữ, màu 2 tầng & tem số liệu.
- **Mô-đun ngành (`industries/`):** [`life_insurance/playbook.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/industries/life_insurance/playbook.md) — Kho ẩn dụ mới, tuân thủ Luật KDBH 2022 / TT67 & khung Caption Facebook.
- **CLI & Kiểm định:** [`scripts/dna_vault.py`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/scripts/dna_vault.py) · [`tests/test_studio_integrity.py`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/tests/test_studio_integrity.py) · [`jobs/README.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/jobs/README.md).
