# Log Vấn đề & Vá Quy trình

| Mã lỗi | Tập | Phân nhóm | Mô tả vấn đề | Nguyên nhân gốc | Xử lý tức thời | Cập nhật vào Guidelines |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `ISS-000` | Mẫu | `AI Visual` | AI vẽ lính La Mã sai thời kỳ | Prompt thiếu từ khóa giáp cổ đại | Thêm từ khóa phụ kiện theo mùa | Đã chuẩn hóa trong `character_bible.md` |
| `ISS-001` | Hệ thống | `Pipeline` | Cách tạo 1 ảnh gộp người + chữ + bản đồ khó đồng nhất và dễ lỗi chữ tiếng Việt | Không tách lớp theo chuẩn video mẫu 3D Map + Countryball | Chuyển toàn bộ workflow sang **3 lớp tách rời** (Base Map 3D + Empireball/Sprite + Motion Overlay) + bỏ outro dài | Đã cập nhật `README.md`, `character_bible.md`, `prompt_templates.md`, `tone_and_format.md`, `script_template.md`, `Assets_Library/` |
