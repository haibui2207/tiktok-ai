# TikTok Affiliate Brain Repository (`Affiliate_Brain`)

Kho Git này quản lý toàn bộ **"Bộ não"** của dự án video **TikTok Shop Affiliate / Review sản phẩm** theo phong cách **3D Ball hiện đại khớp ngữ cảnh + ảnh/video sản phẩm thực tế + phụ đề karaoke khóa giọng thật**.

Toàn bộ file media nặng (ảnh sản phẩm, Ball tách nền, voice, SFX, video thành phẩm) được lưu trực tiếp cục bộ trong từng thư mục `Affiliate_Videos/AFF_<Ten_SP>/` và kho dùng chung `Assets_Library/`.

## Cấu trúc thư mục
- **`Guidelines_&_Style/`**: Quy chuẩn sản xuất affiliate & kỹ thuật dùng chung:
  - `product_review_az_standard.md` — Quy trình review sản phẩm từ A–Z (trích xuất link → `thong-tin-san-pham.txt` → **bắt buộc hỏi duyệt kịch bản trước khi render** → xuất video → dọn sạch file tạm/build).
  - `affiliate_format_rotation_standard.md` — 7 style xoay vòng chống chán (**Style 2 — 2 Ball đối thoại** làm chủ lực).
  - `video_folder_and_archival_standard.md` — Quy tắc lưu trữ tài nguyên từng video.
  - `tiktok_word_filter_standard.md` — Bộ lọc từ cấm / hạn chế hiển thị TikTok.
  - `animation_and_choreography_standard.md`, `audio_sfx_mix.md`, `sfx_master_library.md`, `thumbnail_standard.md`, `hook_bank.md`.
- **`Affiliate_Product_Bank/`**: Danh sách sản phẩm tiềm năng, link TikTok Shop gốc, góc khai thác & lịch xoay vòng style.
- **`Affiliate_Videos/`**: Mỗi video/sản phẩm là 1 thư mục `AFF_<Ten_SP>/` (sao chép từ `_TEMPLATE_Affiliate/`):
  - Video thành phẩm (`AFF_<Ten_SP>_FINAL_1080x1920.mp4`) đặt **ngay ngoài cùng**.
  - `thong-tin-san-pham.txt`, `script.md`, `prompts.md`, `qc_checklist.md`.
  - `assets/` (`scenes/`, `balls/`, `overlays/`) và `audio/` (`voice/`, `sfx/`).
- **`Assets_Library/`**: Kho `SFX/` sạch bản quyền và `Shared_Assets/` dùng lại.
- **`Production_Logs/`**: Log tiến độ, log chống trùng lặp sản phẩm/style.
- **`Archive/Lich_Su_Cu/`**: Lưu trữ an toàn dữ liệu lịch sử cũ (`001/`, `Balls_Co_Dai/`).

## Quy ước đặt tên
- Thư mục video affiliate: `AFF_<Ten_SP_Ngan>/`
- Video thành phẩm: `AFF_<Ten_SP_Ngan>_FINAL_1080x1920.mp4` (hoặc `_V1_`, `_V2_` nếu so sánh nhiều bản demo)
- Thông tin sản phẩm: `thong-tin-san-pham.txt` (luôn giữ nguyên link TikTok Shop gốc)
- Git remote hiện tại: `git@github.com:haibui2207/tiktok-ai.git` (nên đổi tên trên GitHub thành **`tiktok-affiliate-ai`** hoặc **`tiktok-affiliate-brain`** để đồng bộ hoàn toàn).
