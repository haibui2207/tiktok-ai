# QC Checklist — `#001` Trận Cannae (2/8/216 TCN)

## 1. Kiểm chứng Sử liệu (2 nguồn độc lập — ĐÃ XÁC MINH)
- [x] Mốc năm `2/8/216 TCN`, địa điểm đông nam Ý (`Apulia/Puglia`), quân số (~`80.000` La Mã theo Britannica / ~`50.000` Carthage), thương vong (`55.000` Livy – `70.000` Polybius vs ~`6.000` Carthage) và chiến thuật `double envelopment`:
  - Nguồn 1: **Encyclopaedia Britannica** — `https://www.britannica.com/event/Battle-of-Cannae`
  - Nguồn 2: **World History Encyclopedia** — `https://www.worldhistory.org/Battle_of_Cannae/` & `https://www.worldhistory.org/timeline/Battle_of_Cannae/`
- [x] Số liệu cổ đại đã dùng cụm rào an toàn (*"theo sử liệu cổ đại"*, *"khoảng"*).

## 2. Kịch bản, Voice `Achird`, Phụ đề & Lọc từ cấm
- [x] Đã qua `dedup_log.md` (`PASS` — tập mở màn `#001`)
- [x] Đã lọc **Voice + Lời thoại + Phụ đề + Description/Hashtag** theo `tiktok_word_filter_standard.md` (không có từ mức Đỏ/Cam)
- [x] Voiceover thật `001_VO_Achird.wav` dùng đúng giọng **`Achird` (`vi-VN`, nam trẻ miền Nam Sài Gòn)**, `64.21s`
- [x] Phụ đề karaoke chữ trắng đậm + highlight đỏ từng từ ở vùng an toàn (~20% từ đáy)
- [x] Kết video cắt thẳng ở câu hỏi mở (không outro dài)

## 3. Hình ảnh, `Zero Extra Ball` & Âm thanh
- [x] **Zero Extra Ball & soi 1-1 (`S01..S07`):** chỉ dùng `Ball_Rome` và `Ball_Carthage` đúng từng cảnh, không có Ball thừa/sai phe
- [x] **Duyệt huy hiệu/màu cờ:** `Ball_Rome` (đỏ/đại bàng vàng/mũ mào đỏ) và `Ball_Carthage` (tím/trăng khuyết vàng/vòng đồng) khớp 100%
- [x] **Anti-Clutter SFX:** tối đa 2 lớp SFX trùng thời điểm, pop/tick phụ `-17 dB`, chuẩn hóa **`-14 LUFS`** (`TP -1.0 dB`) bằng `ffmpeg loudnorm`
- [ ] **Duyệt tay cuối cùng của bạn trước khi đăng:** nghe lại `001_FINAL_1080x1920.mp4` xem nhịp phụ đề & phát âm tên riêng (`Can-nê`, `Ha-ni-ban`, `Ca-ta-giơ`) đã ưng 100% chưa (nếu muốn thêm BGM nền thì lồng thêm ở `-24 dB` sidechain).

## 4. Export & Xuất bản
- [x] Export `1080×1920`, `30 fps`, `H.264 (.mp4)` → `Episodes/001/001_FINAL_1080x1920.mp4` (`15.1 MB`)
- [x] Thumbnail `Episodes/001/001_THUMB_1080x1920.png` đạt `thumbnail_standard.md` (stamp `TẬP #001` góc phải trên, pill `50.000 VS 80.000+` né vùng `▷ views` 22% dưới)
- [ ] Lên lịch đăng đúng ca giờ cao điểm (**~11:00 trưa** hoặc **~19:00 tối**)
- [ ] Bật gắn nhãn **"Nội dung do AI tạo"** khi đăng TikTok / Reels / Shorts
- [ ] Ghim comment sau khi đăng 1 phút & cập nhật trạng thái `[7-Published]` trong `Production_Logs/progress_log.md`
