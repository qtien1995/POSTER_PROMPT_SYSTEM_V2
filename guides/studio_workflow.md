# STUDIO WORKFLOW — 2 NHỊP CHỐT, CAROUSEL CHỐNG LẶP KHUÔN & GOOGLE FLOW (`guides/studio_workflow.md` · V11)

Quy trình vận hành chuẩn của **Visual DNA Studio V11** (mặc định **`PROMPT_ONLY`** dán trực tiếp vào **Google Flow / Nano Banana 3** kèm file Logo + ảnh DNA mẫu).

---

## 1. Quy Trình Giao Tiếp 2 Nhịp Chốt

| Nhịp | Việc AI làm trước khi hỏi | Quyết định bạn chốt |
| :--- | :--- | :--- |
| **Nhịp 1 · Nội dung & Caption** | Tiếp nhận ý tưởng, PDF/brochure, ảnh hoặc URL → nghiên cứu sâu số liệu thật → nếu là Bảo hiểm Nhân thọ thì tải [`industries/life_insurance/playbook.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/industries/life_insurance/playbook.md) → lên dàn ý chữ Việt "vừa đủ" (35–65 từ/khung), chọn ẩn dụ thị giác mới và phác thảo Caption đi kèm. | Duyệt nội dung, con số và góc tiếp cận. |
| **Nhịp 2 · Chọn Phong Cách Sáng Tạo & Định Dạng** | Đề xuất **3 phương án thật sự độc bản** — **khác nhau ở cả 3 tầng: Ý niệm ẩn dụ · Cấu trúc bố cục · Chất liệu/Trường phái** (không đóng khung ngành nào chỉ hợp họ nào; khai thác linh hoạt cả 39 công thức kể cả mỹ thuật thủ công như Sơn mài, Khắc đồng, Thủy mặc, Art Deco cho Tài chính/Bảo hiểm). Bắt buộc soi trực tiếp ảnh DNA qua `read_file` trước khi gắn Reference #2; chỉ kéo Reference #2 khi ảnh DNA thực sự cộng hưởng, còn lại chạy thẳng công thức chuẩn kèm Reference #1 (Logo hãng) để giữ trọn tính sáng tạo. | Chọn **1 phương án** (hoặc **xuất cả 3 bản độc lập**) + chốt định dạng. |

- **Quy tắc khi chọn "Mỗi phong cách 1 cái":**
  - Ảnh đơn → xuất đủ **3 prompt hoàn chỉnh** (mỗi họ 1 bản).
  - Bộ 4 ảnh → xuất **3 prompt Khung 1 (`01/04`)** để bạn chạy thử trên Google Flow trước, chốt phong cách thắng cuộc rồi mới viết tiếp Khung 2–4 đồng bộ.
- **Ngoại lệ *Fast-Track*:** Nếu bạn đã nêu rõ cả Nội dung + Phong cách/DNA + Định dạng ngay tin nhắn đầu, thực thi thẳng không hỏi lặp.

---

## 2. Cấu Trúc Bộ 4 Ảnh Chống Lặp Khuôn (*Anti-Photocopy 2×2 Rhythm*)

Một lỗi phổ biến ở bản cũ là cả 4 khung `1:1` dùng y hệt 1 khuôn (vòm + ruy-băng + 3 hộp), khiến lưới 2×2 trên Facebook nhìn như 4 bản photocopy. Trong V11, **bộ 4 ảnh giữ đồng bộ chất liệu & bảng màu nhưng BẮT BUỘC thay đổi nhịp bố cục**:

| Khung | Vai trò | Mật độ chữ | Nhịp bố cục (để lưới 2×2 sinh động) |
| :---: | :--- | :---: | :--- |
| **`01/04`** | **Bìa kéo mắt (*Hero Hook*)** | Tối Giản (`20–40 từ VN`) | **Khác biệt hẳn Khung 2–4:** Chủ thể lớn giàu khoảng thở hoặc chữ cỡ đại + 1 con số neo duy nhất — nhiệm vụ khiến người lướt dừng lại. |
| **`02/04`** | **Lập luận / Trụ cột #1** | Cân Bằng (`35–65 từ VN`) | Bố cục 2 vùng (trên/dưới hoặc trái/phải) với 1 ẩn dụ vật thể mang nhãn *Diegetic* + tối đa 2–3 gạch ý chốt `→`. |
| **`03/04`** | **Bài toán / Trụ cột #2** | Cân Bằng (`35–65 từ VN`) | Đảo nhịp so với Khung 2 (vd: đổi sang thước đo, cán cân đối chứng hoặc mặt cắt 2 tầng) — giữ nguyên bảng màu & font. |
| **`04/04`** | **Tóm tắt / Chốt giá trị** | Thông Số gọn (`45–75 từ VN`) | Lưới tóm gọn 3 điểm đắt giá nhất (cột Swiss, 3 hàng ngang sạch hoặc 3 thẻ gọn) + câu chốt mềm. Chi tiết đẩy xuống **Caption Facebook**. |

---

## 3. Bộ File Đính Kèm Chuẩn Khi Dán Vào Google Flow

Ngay đầu mỗi prompt trong `MASTER_PROMPTS.md`, luôn ghi rõ bảng đính kèm 2–3 file để bạn kéo thả trong 5 giây:
1. **Reference Image #1 (Logo):** `library/brands/<brand>/logo_flow_whitebg.png` — khóa bằng nguyên văn **Logo Lock Phrase** trong `brand.md`.
2. **Reference Image #2 (Tùy chọn — chỉ đính kèm khi ảnh DNA khớp chủ đề & bố cục):** `library/dna/images/<slug>.<ext>` (ảnh người thật làm đã soi bằng `read_file` xác nhận ăn nhập khí chất). Nếu làm Poster thông số dọc `9:16` mà kho DNA chưa có ảnh neo khớp bố cục, **bỏ qua Reference #2** để tránh Google Flow bị nhiễm chủ thể lạ, chỉ kéo Reference #1 (Logo) + mô tả công thức chuẩn từ `guides/styles.md`.
3. **Reference Image #3 (Chỉ cho Khung `02/04 → 04/04`):** Ảnh **Khung `01/04` đã chốt** để khóa đồng bộ màu, chất liệu giấy/phim và kiểu chữ xuyên suốt cả bộ 4 khung.

---

## 4. Cấu Trúc Dự Án Chuẩn (`jobs/<PROJECT_NAME>/`)

```text
jobs/<PROJECT_NAME>/
├── brief.md              # Số liệu xác thực, bảng màu/brand kit tham chiếu, dàn ý chữ Việt & Caption Facebook
├── MASTER_PROMPTS.md     # Prompt chuẩn Flow (đạt 8/8 Quality Gate) + hướng dẫn kéo thả ảnh tham chiếu + Caption
└── samples/              # Ảnh chạy thử / bản chốt đã soi qua read_file (nếu có)
```
*(Không sao chép logo vào từng thư mục job nữa — luôn trỏ thẳng về `library/brands/<brand>/`.)*

---

## 5. Chế Độ Sinh Ảnh Trực Tiếp (`DIRECT_IMAGE` / Nano Banana 3)
Chỉ kích hoạt khi người dùng yêu cầu rõ (*"tạo ảnh thử"*, *"render mẫu"*):
- Dùng `image-generator` (truyền đường dẫn logo và ảnh DNA mẫu trực tiếp) hoặc `gemini-api image -m gemini-nano-banana-3 -i <ref1> -i <ref2> --image-size 2K --aspect-ratio 4:5`.
- Luôn mở ảnh đầu ra kiểm chứng bằng `read_file` theo checklist 5 điểm tại [`guides/quality_gate.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/guides/quality_gate.md).
