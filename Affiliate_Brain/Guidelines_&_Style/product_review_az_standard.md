# Tiêu chuẩn Sản xuất Video Review Sản phẩm từ A–Z (`product_review_az_standard.md`)

**Trạng thái:** BẮT BUỘC cho mọi yêu cầu review / affiliate sản phẩm từ link TikTok Shop. Tự động chạy trọn quy trình từ lúc nhận link đến khi bàn giao video sạch gọn — KHÔNG chờ người dùng nhắc lại từng bước.

---

## 1. Đầu vào
Người dùng chỉ cần gửi **link sản phẩm TikTok Shop** (có thể kèm hoặc không kèm ảnh chụp màn hình, số style mong muốn).

---

## 2. Quy trình 6 Bước từ A–Z

### Bước 1 — Tạo thư mục riêng cho sản phẩm (có prefix thứ tự `#NNN`)
Kiểm tra số `#NNN` lớn nhất hiện có trong `Affiliate_Brain/Affiliate_Videos/`, tăng lên `+1` (format 3 chữ số: `#001`, `#002`, `#003`...), rồi tạo ngay `Affiliate_Brain/Affiliate_Videos/#NNN_AFF_<Ten_SP_Ngan>/` gồm:
```text
Affiliate_Brain/Affiliate_Videos/#NNN_AFF_<Ten_SP_Ngan>/
├── AFF_<Ten_SP_Ngan>_FINAL_1080x1920.mp4      # Video thành phẩm (ĐẶT BÊN NGOÀI)
├── thong-tin-san-pham.txt                     # Link TikTok Shop + toàn bộ thông tin & nhận xét
├── script.md                                  # Kịch bản chi tiết từng cảnh + lời thoại + CTA
├── prompts.md                                 # Prompt tạo bộ Ball / cảnh đúng ngữ cảnh
├── qc_checklist.md                            # Checklist kiểm duyệt trước khi bàn giao
├── assets/
│   ├── scenes/                                # Ảnh sản phẩm cần thiết (tải từ link / ảnh chụp)
│   ├── balls/                                 # Bộ Ball hiện đại khớp ngữ cảnh sản phẩm
│   └── overlays/                              # (Nếu có) icon, swatch màu, thẻ số liệu
└── audio/
    ├── voice/                                 # File voiceover gốc (WAV/MP3)
    └── sfx/                                   # SFX đã ghép vào video
```

### Bước 2 — Trích xuất thông tin & ẢNH SẢN PHẨM THẬT (CỔNG CHẶN BẮT BUỘC #1)
- Mở/đọc dữ liệu từ link TikTok Shop, tải **các ảnh sản phẩm thật cần thiết** vào `assets/scenes/` (ưu tiên: ảnh tổng thể hero, ảnh cận chất liệu/công năng, ảnh bảng màu/phân loại, ảnh mặt dưới/chi tiết ăn tiền, ảnh kích thước).
- Ghi toàn bộ dữ liệu vào **`thong-tin-san-pham.txt`** theo mẫu chuẩn:
  - `Link TikTok Shop:` (giữ nguyên URL gốc để lấy link affiliate)
  - `Tên sản phẩm / Thương hiệu / Xuất xứ:`
  - `Phân loại (màu sắc, kích thước, phiên bản):`
  - `Giá bán / Đánh giá / Lượt bán:` (ưu tiên ảnh chụp/dữ liệu trực tiếp từ TikTok Shop, **KHÔNG** lấy số cũ từ trang theo dõi giá bên thứ ba mà không ghi rõ cảnh báo)
  - `Thông số nổi bật & công dụng chính:`
  - `Mô tả tóm tắt:`
  - `Nhận xét thực tế & góc khai thác (ưu điểm, lưu ý, nỗi đau khách hay gặp):`
- **CỔNG CHẶN ẢNH SẢN PHẨM THẬT (`NO REAL IMAGE = FULL STOP`):**
  - Nếu **KHÔNG** có ảnh sản phẩm thật (chưa tải được từ link và người dùng chưa cung cấp vào `assets/scenes/`): **DỪNG TOÀN BỘ** — **CẤM** viết kịch bản, **CẤM** tạo ảnh Ball, **CẤM** tạo voiceover, **CẤM** dựng ảnh hay render video.
  - **TUYỆT ĐỐI CẤM** tự ý vẽ/tạo ảnh sản phẩm ảo bằng AI để thay thế ảnh thật. Mọi ảnh sản phẩm trong video bắt buộc do trợ lý tải từ nguồn thật hoặc do người dùng cung cấp.
  - Báo ngắn gọn lý do chưa lấy được ảnh/thông tin và chờ người dùng thả ảnh thật vào `assets/scenes/` rồi mới đi tiếp sang Bước 3.

### Bước 3 — Đề xuất Kịch bản & CỔNG XÁC NHẬN BẮT BUỘC (`Hard Gate`)
- **KHÔNG** dùng khuôn kịch bản cố định của video trước. Dựa trên dữ liệu thật trong `thong-tin-san-pham.txt`, viết **2–3 phương án kịch bản khác nhau** (khác nhau về hook, góc khai thác, giọng điệu và xoay vòng style theo `affiliate_format_rotation_standard.md` — không lặp cùng 1 style quá 2 video liên tiếp).
- Lọc từ nhạy cảm TikTok theo `tiktok_word_filter_standard.md`, chỉ dùng thông số có thật trong `thong-tin-san-pham.txt`.
- **BẮT BUỘC DỪNG & HỎI LỰA CHỌN KỊCH BẢN:** Trình bày ngắn gọn từng phương án kịch bản (Style + Hook + ý chính + dự kiến số nhân vật Ball/giọng đọc) và đặt câu hỏi để người dùng **chọn/chốt 1 kịch bản** (hoặc yêu cầu chỉnh sửa).
- **CẤM** tạo/render ảnh Ball, tạo voiceover, ghép SFX hay dựng video trước khi người dùng xác nhận xong 1 kịch bản cuối cùng.
- Sau khi được duyệt, lưu kịch bản chính thức vào `script.md` và prompt tạo nhân vật tương ứng vào `prompts.md`.

### Bước 4 — Tạo bộ Ball khớp ngữ cảnh & Voiceover (Chỉ chạy sau khi đã duyệt kịch bản)
- Tạo bộ Ball 3D hiện đại nền xanh `#00FF00` (Chroma Key), phụ kiện/màu sắc/cử chỉ khớp đúng kịch bản đã chốt (lưu tại `assets/balls/`). **CẤM** tái sử dụng Ball cổ đại (La Mã / Carthage) lệch ngữ cảnh.
- Tạo voice tiếng Việt tự nhiên (1 giọng hoặc 2 giọng đối thoại tùy kịch bản đã duyệt), lưu tại `audio/voice/`.
- Sao chép SFX phù hợp từ `Assets_Library/SFX/` vào `audio/sfx/`.

### Bước 5 — Dựng & Kiểm duyệt Video (`QC`)
- Cắt sạch thanh trạng thái/UI điện thoại khỏi ảnh sản phẩm trong `assets/scenes/`.
- Tách nền xanh Ball sạch viền, bỏ watermark góc ảnh.
- Chạy `ffmpeg -af silencedetect=noise=-32dB:d=0.18` trên voice thật để khóa mốc phụ đề karaoke + đồng bộ chuyển động `ease_out_cubic`, `pose_pop` và SFX.
- Xuất video thành phẩm **`Review_<Ten_SP_Ngan>_FINAL_1080x1920.mp4`** (1080×1920, 30fps, H.264/AAC) đặt **ngay ngoài cùng** thư mục sản phẩm.
- Trích xuất khung hình kiểm tra chữ tiếng Việt, độ tương phản, viền xanh và bố cục an toàn TikTok; đánh dấu hoàn tất vào `qc_checklist.md`.

### Bước 6 — Dọn dẹp bắt buộc (Xóa file rác, file tạm, quá trình build)
Sau khi video thành phẩm đã qua QC và mở chạy ổn định, **BẮT BUỘC XÓA** toàn bộ file trung gian không cần thiết:
- Xóa thư mục tạm / quá trình build (`build/`, `tmp/`, `cache/`, `__pycache__/`)
- Xóa file âm thanh trung gian (`*_mixed.wav`), ảnh kiểm tra lỗi (`qa_*.jpg`, `frame_*.png`), ảnh tải trùng/thừa/không dùng đến, log render tạm.
- **GIỮ LẠI** đầy đủ bộ thành phẩm sạch gọn để dùng lại khi cần:
  - `Review_<Ten_SP_Ngan>_FINAL_1080x1920.mp4`
  - `thong-tin-san-pham.txt`
  - `script.md`, `prompts.md`, `qc_checklist.md`
  - `assets/` (`scenes/`, `balls/`, `overlays/`)
  - `audio/` (`voice/`, `sfx/`)
