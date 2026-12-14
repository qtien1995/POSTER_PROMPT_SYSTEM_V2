# Thư Mục Dự Án (`jobs/` — V10.0)

Mỗi dự án được lưu gọn trong một thư mục riêng `jobs/<PROJECT_NAME>/` theo cấu trúc chuẩn:

```text
jobs/<PROJECT_NAME>/
├── brief.md              # Định dạng (Single / Carousel 4 khung), màu thương hiệu & copy tối giản
├── MASTER_PROMPTS.md     # Prompt gọn 100–160 từ (đạt 8/8 Anti-Slop Gate) cho Google Flow
├── assets/               # Logo chính thức, tài liệu thương hiệu (nếu có)
├── refs/                 # Ảnh tham chiếu riêng của dự án (nếu có)
└── samples/              # Ảnh chạy thử & bản chốt đã soi qua read_file
```

Không để file rời rạc ở thư mục gốc `jobs/` hay gốc workspace; không tạo bản sao trùng song song (`*_with_logo`, `*_final_v2`).
