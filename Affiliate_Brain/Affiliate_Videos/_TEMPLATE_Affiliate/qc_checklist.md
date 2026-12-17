# QC Checklist — `[Ep_XX]` `[Tên Sự Kiện]`

## 1. Kiểm chứng Sử liệu (2 nguồn độc lập)
- [ ] Mốc năm & sự kiện đã đối chiếu 2 nguồn (Britannica / World History Encyclopedia / tài liệu chính thống)
  - Nguồn 1: `[link / tên tài liệu]`
  - Nguồn 2: `[link / tên tài liệu]`
- [ ] Số liệu tranh cãi (quân số / thương vong) đã dùng cụm rào an toàn (*"Theo sử liệu..." / "ước tính khoảng..."*)

## 2. Kịch bản, TTS & Phụ đề
- [ ] Đã kiểm tra `dedup_log.md` (không trùng nhân vật/quốc gia 3–4 tập liền)
- [ ] Đã lọc **Voice + Lời thoại + Phụ đề + Description/Hashtag** theo `tiktok_word_filter_standard.md` (không có từ mức Đỏ/Cam, không lách bằng ký tự rác)
- [ ] Đã kiểm tra phát âm tên riêng theo `pronunciation_dict.md`
- [ ] Phụ đề karaoke trắng đậm + highlight đỏ từng từ, nằm đúng Safe Zone (cách đáy ~15–20%, né phải 140px)
- [ ] Kết video cắt gọn ở câu hỏi mở (hoặc ghi rõ nếu đang A/B test outro)

## 3. Hình ảnh, Overlay & Âm thanh
- [ ] **Zero Extra Ball:** mỗi cảnh chỉ có đúng Ball của quốc gia/phe được nhắc trong thoại (không có Ball thừa/trang trí sai ngữ cảnh)
- [ ] **Soi 1-1 từng cảnh (`S01..SXX`):** đã đối chiếu `[Quốc gia/phe trong thoại]` ↔ `[Tên file Ball hiển thị]` từng cảnh một
- [ ] **Duyệt cờ & bố cục:** mọi `Ball_*` mới đã khóa thứ tự màu cờ và kiểm mắt đúng 100%; không có chữ AI lỗi, máu me hay biểu tượng nhạy cảm
- [ ] **Khớp ngữ cảnh 100% (CẤM làm đại):** mọi phân cảnh đúng Ball/biểu cảm/Map/hiệu ứng/SFX theo thoại (`asset_quality_and_autocreate_standard.md`) — thiếu asset thì tự động tạo mới trước khi xuất
- [ ] Cứ 1.5–3s có 1 chuyển động overlay/nhãn/SFX mới; tối đa **2 lớp SFX trùng thời điểm** (pop/tick phụ `-18` đến `-16 dB`)
- [ ] Master Audio đạt `-14` đến `-12 LUFS`, True Peak `<= -1.0 dB`
- [ ] BGM đã bật Sidechain Auto-Ducking dưới giọng đọc

## 4. Export & Xuất bản
- [ ] Export `1080×1920`, `30 fps`, `H.264 (.mp4)`, lưu local: `Episodes/Ep_XX/EpXX_FINAL_1080x1920.mp4`
- [ ] Thumbnail `EpXX_THUMB_1080x1920.png` đạt `thumbnail_standard.md` (chữ rõ ở cỡ lưới 120px, né vùng `Pinned` trên trái & `▷ views` 22% dưới trái; nếu nhiều phần thì giữ nguyên mẫu chỉ đổi `PHẦN 1/2/3`)
- [ ] Lên lịch đúng ca giờ cao điểm (**~11:00 trưa** hoặc **~19:00 tối**) — 2 tập/ngày
- [ ] **Nếu là chuỗi nhiều phần (A1–A2–A3):** toàn bộ các phần đã đạt `[6-QC_Done]` và xếp **liền kề tuyệt đối** trên lịch đăng (KHÔNG có video `B` xen giữa)
- [ ] Bật gắn nhãn **"Nội dung do AI tạo"** khi đăng TikTok / Reels / Shorts
- [ ] Đã chuẩn bị Caption (ghi rõ `Phần X` nếu có) + 4–5 hashtag + Comment ghim sau khi đăng 1 phút
- [ ] Đã cập nhật trạng thái tập trong `Production_Logs/progress_log.md`
