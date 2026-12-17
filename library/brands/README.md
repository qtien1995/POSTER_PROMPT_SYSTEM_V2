# Kho Nhận Diện Thương Hiệu (`library/brands/`)

Nguồn sự thật duy nhất về **Logo chính thức, Bảng màu chuẩn và Câu khóa Logo cho Google Flow** — chấm dứt tình trạng copy trùng file logo sang từng thư mục dự án và ngăn AI vẽ biến dạng logo.

## Quy Tắc Dùng Trên Google Flow
1. Đính kèm trực tiếp file `library/brands/<brand>/logo_flow_whitebg.png` làm **Reference Image #1** trên Google Flow *(bản nền trắng có lề an toàn tránh lỗi flatten nền trong suốt)*.
2. Copy nguyên văn **Logo Lock Phrase** trong `library/brands/<brand>/brand.md` vào đầu Mảnh 2 của prompt.
3. Dùng đúng bảng màu nhận diện (`primary` + `accent`) đã chuẩn hóa trong `brand.md` cho `Style Lock Block`.

## Danh Sách Thương Hiệu Đã Chuẩn Hóa

| Thương hiệu | Thư mục & Hồ sơ | Màu chính | File đính kèm Google Flow |
| :--- | :--- | :--- | :--- |
| **Manulife Việt Nam** *(Ưu tiên)* | [`manulife/brand.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/brands/manulife/brand.md) | `#00A758` · `#282B3E` | [`logo_flow_whitebg.png`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/brands/manulife/logo_flow_whitebg.png) |
| **AIA Việt Nam** *(Ưu tiên)* | [`aia/brand.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/brands/aia/brand.md) | `#D31145` · `#231F20` | [`logo_flow_whitebg.png`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/brands/aia/logo_flow_whitebg.png) |
| **Daiichi Life Việt Nam** *(2026)* | [`daiichi_life/brand.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/brands/daiichi_life/brand.md) | `#1746FF` · `#000064` | [`logo_flow_whitebg.png`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/brands/daiichi_life/logo_flow_whitebg.png) |
| **Generali Việt Nam** | [`generali/brand.md`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/brands/generali/brand.md) | `#C5281C` · `#1F1F1F` | [`logo_flow_whitebg.png`](file:///d:/AI/POSTER_PROMPT_SYSTEM_V2/library/brands/generali/logo_flow_whitebg.png) |

> **Mở rộng đa ngành:** Khi làm cho bất kỳ thương hiệu nào khác (F&B, bất động sản, công nghệ, thời trang, hãng bảo hiểm khác...), chỉ cần tạo `library/brands/<slug>/` theo đúng mẫu 3 file (`logo_official.png`, `logo_flow_whitebg.png`, `brand.md`).
