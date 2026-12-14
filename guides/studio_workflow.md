# Studio Workflow — Quy Trình 5 Bước, Carousel 4 Khung & Nano Banana 3 (V10.0)

Quy trình thực chiến của **Tactile Craft & Visual DNA Studio V10.0** cho cả **Single Poster** lẫn **Carousel 4 khung đồng bộ**, tối ưu cho chế độ mặc định **`PROMPT_ONLY`** dán trực tiếp vào **Google Flow (Nano Banana 3)**.

---

## 1. Ba Chế Độ Vận Hành Hệ Thống
- **`PROMPT_ONLY` *(Mặc định)*:** Thảo luận brief, chọn DNA/chất liệu và xuất bộ prompt gọn 100–160 từ sạch để bạn tự chạy trên **Google Flow (Nano Banana 3)**. Tuyệt đối **không tự gọi sinh ảnh AI** khi chưa được yêu cầu.
- **`DIRECT_IMAGE`:** Kích hoạt chỉ khi bạn yêu cầu rõ ràng (*"tạo ảnh luôn"*, *"vẽ thử mẫu"*...) — gọi `image-generator` hoặc `gemini-nano-banana-3`, mở soi ảnh thật bằng `read_file` và lưu vào `jobs/<PROJECT>/samples/`.
- **`HYBRID`:** Vừa xuất `MASTER_PROMPTS.md` cho Google Flow vừa chạy sinh ảnh mẫu kiểm chứng tại chỗ khi bạn yêu cầu cả hai.

---

## 2. Quy Trình 5 Bước Cho Mỗi Dự Án (`jobs/<PROJECT_NAME>/`)

### Bước 1 — Lập Hồ Sơ Đề Bài (`jobs/<PROJECT_NAME>/brief.md`)
Chốt nhanh 6 đầu mục trước khi viết prompt:
- **Định dạng & Tỷ lệ:** `Single Poster` (`3:4`, `4:5`, `1:1`, `16:9`) hay `Carousel 4 khung` (`1:1` hoặc `4:5`).
- **Khán giả & Insight đời thật:** Người xem là ai, đồ vật/bối cảnh nào gần gũi với họ?
- **Tông giọng & Điều cấm kỵ:** Cảm xúc cần truyền tải + các hình ảnh nhạy cảm cần tránh.
- **Bảng màu thương hiệu:** Chọn **1 màu chính (`[primary brand color]`) + 1 màu phụ (`[secondary accent]`)** trên nền giấy/mực hài hòa; xác định có logo gốc trong `assets/` hay cần chừa góc trống.
- **Nội dung chữ tối giản:** 1 tiêu đề ngắn (<10 từ, áp dụng 10 công thức tại [`guides/anti_slop.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/anti_slop.md)) + 1 dòng phụ ngắn; đưa danh sách dài sang caption bài đăng hoặc tách thành Carousel 4 khung.
- **Trạng thái ảnh neo DNA:** Dùng thẻ DNA sẵn trong [`library/dna/`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/dna/README.md) hay nạp ảnh mẫu mới.

### Bước 2 — Chọn Visual DNA Hoặc Đề Xuất 3 Hướng Chất Liệu
- **Nếu đã có thẻ DNA phù hợp trong `library/dna/`:** Chạy `python scripts/dna_vault.py list` / `show <slug>` để lấy trực tiếp **Style Lock Block (50–60 từ)**. Lưu ý: nếu thẻ DNA đó là `ai_generated: true` (`dna_role: "layout"`), chỉ học bố cục và kết hợp thêm từ khóa chất liệu thật (hoặc ảnh `material` do người thật làm).
- **Nếu đề bài chưa chọn DNA:** Đề xuất **3 hướng thuộc 3 chất liệu thủ công khác nhau** từ [`guides/craft_styles.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/craft_styles.md) (ví dụ: Cắt giấy nhiều lớp / Gouache lì / In Risograph hoặc Tranh nét mực), giải thích ngắn vì sao từng hướng thoát khỏi thiết kế đại trà cùng ngành.

### Bước 3 — Ráp Prompt Gọn 100–160 Từ Cho Google Flow (`MASTER_PROMPTS.md`)
Ráp chuẩn theo công thức **2 mảnh (50/50)** trong khối ` ```text ` sạch (không `--ar`, `--v`, `--style raw`, không `[placeholder]`):
1. **Mảnh 1 — `Style Lock Block` (50–60 từ):** Chất liệu thật + cấu trúc bố cục + 1 hướng sáng + 2–3 khuyết điểm thủ công + bảng màu thương hiệu (`[primary brand color]` & `[secondary accent]`) + chất liệu chữ hòa nền.
2. **Mảnh 2 — `Subject & Vietnamese Copy` (50–100 từ):** Mô tả 1–3 vật thể/khung cảnh cốt lõi (đúng luật 0 người chụp thật / 0 3D CGI) + nguyên văn tiêu đề & dòng phụ trong ngoặc kép `""` (100% đúng chính tả và dấu tiếng Việt) + mệnh đề chừa góc trống cho logo chính thức nếu cần.

Ghi rõ tỷ lệ khung hình, nguồn DNA, bảng màu và danh sách ảnh tham chiếu (nếu có) ngay phía trên khối ` ```text `.

### Bước 4 — Kiểm Duyệt Cổng 8/8 Anti-Slop
Trước khi bàn giao `MASTER_PROMPTS.md`, tự chấm đủ **8/8 tiêu chí + Test thu nhỏ 100px** tại [`guides/anti_slop.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/anti_slop.md).

### Bước 5 — Vòng Phản Hồi & Sửa Ảnh Trả Về (`LOCAL_REPAIR` / `REBUILD`)
Khi bạn mang ảnh nháp tạo trên Google Flow quay lại:
- Mở soi ảnh thật qua **`read_file`**, kiểm tra đủ 6 tiêu chí *Post-Render Visual Audit*.
- Chẩn đoán gọn tối đa 3 lỗi chính → nêu nguyên nhân trong prompt → chọn `LOCAL_REPAIR` hoặc `REBUILD` → xuất **đúng 1 prompt đầy đủ đã vá**.

---

## 3. Quy Trình Đồng Bộ Carousel 4 Khung Trên Google Flow

Giải pháp triệt để khi nội dung có nhiều ý (không nhồi 4–5 dòng bullet vào 1 tấm poster):
1. **Chia cốt truyện 4 khung ngắn gọn (mỗi khung chỉ 1 ý chính + 1 tiêu đề ngắn):**
   - `Khung 1 (Hook):` Câu hỏi / nghịch lý / hình ảnh dừng ngón tay cái.
   - `Khung 2 (Thực trạng / Vấn đề):` Điểm mù hoặc câu chuyện đời thực.
   - `Khung 3 (Cơ chế / Giải pháp):` Cách hoạt động trực quan bằng vật thể/biểu đồ thủ công.
   - `Khung 4 (Thông điệp chốt & Logo):` Lời kết ấm áp, chừa vùng đặt logo thương hiệu.
2. **Khóa chặt `Style Lock Block`:** Giữ **nguyên văn 100% cùng một đoạn Style Lock Block (50–60 từ)** và cùng bảng màu ở cả 4 prompt — chỉ thay phần mô tả cảnh vật và chữ của từng khung.
3. **Kỹ thuật khóa đồng bộ thực tế trên Google Flow (Nano Banana 3):**
   - **Bước A:** Chỉ sinh **Khung 1** trước, soi kỹ chất liệu/màu sắc/font chữ cho tới khi ưng ý tuyệt đối.
   - **Bước B:** Tải ảnh **Khung 1 đã chốt** lên Google Flow làm **ảnh tham chiếu (*Reference Image*)** cho Khung 2, Khung 3 và Khung 4 (kèm nguyên văn Style Lock Block + câu nhắc giữ đồng bộ chất liệu giấy, nét vẽ và typography từ ảnh Khung 1). Cách này giúp cả 4 ảnh nhìn như do cùng một họa sĩ vẽ trên cùng một tập giấy.

---

## 4. Thông Số Kỹ Thuật Nano Banana 3 (`image-generator` & `gemini-nano-banana-3`)

Áp dụng khi chạy ở chế độ `DIRECT_IMAGE` / `HYBRID` hoặc cần tính năng chuyên sâu qua `gemini-api` CLI / `google-genai >= 3.8.0` (`v1beta`):

| Nhu cầu chuyên sâu | Lệnh `gemini-api` CLI (`-m gemini-nano-banana-3`) | Lưu ý kỹ thuật để tránh lỗi API |
| :--- | :--- | :--- |
| **Ảnh 4K / 8K & 1–14 ảnh tham chiếu** | `gemini-api image "<prompt>" -m gemini-nano-banana-3 -i ref1.jpg -i ref2.png --image-size 4K --aspect-ratio 3:4 --out "jobs/<PROJECT>/samples/render.png"` | `8K` dùng trên `v1beta`; bỏ `max_output_tokens`; timeout `>= 300s` cho `4K`/`8K`, SVG hoặc tách lớp. |
| **Nền trong suốt RGBA PNG** | `gemini-api image "<prompt>" -m gemini-nano-banana-3 --background transparent --output-mime-type image/png --image-size 2K --out "jobs/<PROJECT>/samples/asset.png"` | Không ghép `background="transparent"` với `image/jpeg` (API trả lỗi `400`). |
| **Tách 3–6 lớp PNG đồng bộ** | `google-genai >= 3.8.0` (`v1beta`): `background="auto"`, `mime_type="image/png"`, khớp `aspect_ratio`, `thinking_level="high"`, nhắc model không crop/căn giữa lại. | Lớp 0 là nền opaque, các lớp 1..N là vật thể/chữ RGBA PNG trong suốt đúng tọa độ gốc. |
| **Poster SVG có `<text>` chỉnh được** | `gemini-api image "<prompt>" -m gemini-nano-banana-3 --task svg_layering --thinking-level high --out "jobs/<PROJECT>/samples/poster.svg"` | Chạy single-turn (không `previous_interaction_id`, không tools); `thinking_level` nhận `"medium"` hoặc `"high"`. |
| **Sửa cục bộ bằng mặt nạ (`--mask`)** | `gemini-api image "<edit_prompt>" -m gemini-nano-banana-3 -i "jobs/<PROJECT>/samples/v1.png" --mask "jobs/<PROJECT>/samples/mask.png" --out "jobs/<PROJECT>/samples/v2.png"` | Mask PNG lossless cùng kích thước ảnh gốc: vùng trắng (`> 127`) sửa, vùng đen giữ nguyên 100%. |
| **Nâng độ phân giải (`upscale`)** | `gemini-api image -m gemini-nano-banana-3 -i "jobs/<PROJECT>/samples/v1.png" --task upscale --image-size 4K --out "jobs/<PROJECT>/samples/v1_4k.png"` | Truyền 1–14 ảnh đầu vào, **không** truyền text prompt và bỏ `aspect_ratio`; lên `8K` cần ảnh nguồn `>= 2K`. |

---

## 5. Cấu Trúc Thư Mục Dự Án Chuẩn & Bàn Giao

```text
jobs/<PROJECT_NAME>/
├── brief.md              # Định dạng, khán giả, màu thương hiệu & copy tối giản
├── MASTER_PROMPTS.md     # Prompt gọn 100–160 từ (Single hoặc Carousel 4 khung) đạt 8/8 Anti-Slop
├── assets/               # Logo chính thức, tài liệu thương hiệu (nếu có)
├── refs/                 # Ảnh tham chiếu riêng của dự án (nếu có)
└── samples/              # Ảnh chạy thử / bản chốt đã soi qua read_file
```

Luôn trả link clickable dùng dấu `/`: `[Tên file](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/jobs/<PROJECT_NAME>/<ten_file>)`.
