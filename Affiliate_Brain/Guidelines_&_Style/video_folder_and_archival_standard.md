# Tiêu chuẩn Tổ chức Thư mục & Lưu trữ Asset Từng Video (`video_folder_and_archival_standard.md`)

**Trạng thái:** BẮT BUỘC cho **mọi video sản xuất** (cả loạt tập lịch sử `001` → `100` lẫn video demo / affiliate / sản phẩm riêng như `Demo_Affiliate_*`). Tự động áp dụng ngay khi bắt đầu tạo video — KHÔNG chờ người dùng nhắc lại.

---

## 1. Nguyên tắc Cốt lõi
1. **Mỗi video = 1 thư mục riêng có prefix thứ tự `#NNN`** đặt trong `Affiliate_Brain/Affiliate_Videos/#NNN_AFF_<Ten_SP_Ngan>/` (ví dụ: `#001_AFF_Danycase_DeskMat/`, `#002_AFF_Bimcare_ChongTrom/`, `#003_AFF_TaiNghe_A12ProMax/`).
   - Trước khi tạo thư mục sản phẩm mới, **bắt buộc** kiểm tra số `#NNN` lớn nhất hiện có trong `Affiliate_Videos/` và tăng lên `+1` (format 3 chữ số: `#001`, `#002`, ..., `#010`, `#100`) để Finder/Git sắp xếp đúng thứ tự thời gian tạo, không bị xáo trộn theo alphabet.
   - Riêng thư mục mẫu giữ nguyên tên `_TEMPLATE_Affiliate/` (không đánh số `#NNN`).
2. **Video thành phẩm đặt ngay ở ngoài cùng** (thư mục gốc của video đó) để mở và đăng ngay, không giấu sâu trong thư mục con.
3. **Lưu đầy đủ toàn bộ asset & file nguồn trung gian** để lần chỉnh sửa/chạy lại sau KHÔNG bao giờ phải tạo lại từ đầu (nhất là kịch bản, prompt, voice, phụ đề mốc thời gian, script dựng).
4. **Asset dùng chung** (như bộ `Ball_*` hoặc `SFX_*` tái sử dụng được cho nhiều tập) có thể copy vào `assets/balls/` hoặc `audio/sfx/` của video để tự chứa (`self-contained`), đồng thời vẫn lưu bản gốc chuẩn trong `Assets_Library/` và cập nhật chỉ mục.

---

## 2. Cấu trúc Thư mục Chuẩn cho Mỗi Video

```text
Affiliate_Brain/Affiliate_Videos/<Ma_Video>/
├── <Ma_Video>_FINAL_1080x1920.mp4      # Video thành phẩm (ĐẶT BÊN NGOÀI)
├── <Ma_Video>_THUMB_1080x1920.png      # Thumbnail thành phẩm (ĐẶT BÊN NGOÀI, nếu có)
│
├── script.md                           # Kịch bản chi tiết từng cảnh + lời thoại + CTA (giữ lại tránh viết lại)
├── prompts.md                          # Prompt tạo ảnh nền, Ball, cảnh, thumbnail (giữ lại tái sử dụng)
├── qc_checklist.md                     # Checklist tự kiểm & trạng thái bàn giao
├── metadata.md                         # (Tùy chọn) Tiêu đề, mô tả, hashtag, link affiliate, nguồn dữ kiện
│
├── assets/                             # Toàn bộ tài nguyên hình ảnh của riêng video này
│   ├── balls/                          # Nhân vật Ball tách nền dùng trong video (đúng ngữ cảnh)
│   ├── scenes/                         # Ảnh nền bản đồ 3D, background cảnh, ảnh sản phẩm, frame minh họa
│   ├── overlays/                       # Thẻ số liệu, icon, swatch màu, ảnh phụ trợ / sticker khác
│   └── thumbnails/                     # Ảnh nền gốc thumbnail trước khi ghép chữ (nếu có)
│
├── audio/                              # Toàn bộ tài nguyên âm thanh của riêng video này
│   ├── voice/                          # File voiceover gốc & master (vd: <Ma_Video>_VO_Achird.wav)
│   └── sfx/                            # File SFX & BGM thực tế đã ghép vào video
│
└── build/                              # File kỹ thuật phục vụ dựng lại / chỉnh sửa nhanh
    ├── subtitles.srt / timing.json     # Mốc thời gian phụ đề karaoke (từ silencedetect / voice thật)
    └── render_script.py / timeline.*   # Script ffmpeg/python/project file dựng video
```

---

## 3. Quy tắc Bảo toàn Dữ liệu (Chống Tạo lại Thừa)
- **KHÔNG** xóa `script.md`, `prompts.md`, `assets/`, `audio/` hoặc `build/` sau khi đã xuất `<Ma_Video>_FINAL_1080x1920.mp4`.
- Nếu video có nhiều phương án demo (ví dụ bản 1 Ball và bản 2 Ball), đặt rõ hậu tố ngay bên ngoài thư mục gốc của video:
  - `<Ma_Video>_V1_FINAL_1080x1920.mp4`
  - `<Ma_Video>_V2_FINAL_1080x1920.mp4`
  và giữ đủ asset riêng trong `assets/balls/` (phân theo tiền tố `Concept1_...`, `Concept2_...` hoặc thư mục con rõ ràng).
- Trước khi bàn giao video, bắt buộc kiểm tra:
  1. Video thành phẩm nằm đúng ở ngoài cùng thư mục video chưa?
  2. Toàn bộ ảnh (`balls`, `scenes`, `overlays`, ảnh khác) đã nằm gọn trong `assets/` chưa?
  3. Toàn bộ file âm thanh đã nằm gọn trong `audio/voice/` và `audio/sfx/` chưa?
  4. `script.md`, `prompts.md`, `qc_checklist.md` (và file kỹ thuật/phụ đề nếu có) đã được lưu lại đầy đủ để chạy lại ngay mà không phải tạo lại chưa?
