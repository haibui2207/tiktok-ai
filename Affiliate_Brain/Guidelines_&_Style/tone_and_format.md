# Tone, Format, Lịch Đăng, Phụ đề, Export & An toàn Nền tảng

## 1. Cấu trúc nhịp kể & Quy tắc Chia Phần (60–90 giây / tập)
- **Thời lượng mục tiêu:** Vừa phải, gọn nhịp (**60–90 giây/tập**). Nếu câu chuyện dài hoặc nhiều bước ngoặt, **chủ động tách thành nhiều phần (`Phần 1`, `Phần 2`, `Phần 3`)** thay vì nén quá dài.
- **Nhịp kể 1 tập:**
  1. **Hook (0s–5s):** Dùng công thức từ [hook_bank.md](hook_bank.md) (mốc thời gian chính xác + địa điểm + tín hiệu đột ngột + con số sốc). Cấm chào hỏi.
  2. **Bối cảnh & Thế trận (5s–20s):** Bản đồ 3D toàn cảnh, đặt 2 phe (Empireball + số quân/địa hình/mốc thời gian) lên bàn cân.
  3. **Bước ngoặt & Diễn biến (20s–72s):**
     - Mỗi **nền bản đồ 3D (Lớp 1)** giữ **6–10 giây** (zoom/pan chậm).
     - Bên trong mỗi nền map, **cứ 1.5–3 giây có 1 sự kiện overlay mới** (mũi tên chạy, khí tài bay/trượt, ball nảy/đổi biểu cảm, chớp nổ, thẻ số liệu bật lên).
  4. **Hệ quả & Dư chấn (72s–84s):** Zoom ra toàn cảnh, hiện con số thiệt hại/kết cục.
  5. **Câu hỏi chốt mở — Không dùng outro dài (84s–90s):**
     - Tập đơn / phần cuối: Cắt thẳng ở câu hỏi đối lập hoặc giả thiết (vd: *"Nhầm lẫn hay phép thử? Bạn nghĩ sao?"*).
     - Tập giữa chuỗi (`Phần 1 / Phần 2`): Chốt bằng cliffhanger ngắn dẫn sang phần sau (vd: *"Phần 2 sẽ lên sóng lúc [19h tối / 11h trưa] — bạn nghĩ họ trả đũa thế nào?"*).

## 2. Lịch Đăng & Quy tắc BẮT BUỘC Chuỗi Liền Kề (Multi-Part)
- **Tần suất:** **2 tập / ngày** vào khung giờ cao điểm:
  - **Ca sáng (Trưa):** **~11:00**
  - **Ca chiều (Tối):** **~19:00**
- **Quy tắc BẮT BUỘC — Không xen kẽ video khác giữa các Phần:**
  - Vì lưới 3 cột của TikTok hiển thị theo thứ tự **ngày/giờ đăng (mới nhất nằm trước)**, mọi chuỗi nhiều phần (`A1 → A2 → A3`) **BẮT BUỘC phải được lên lịch và Public ở các slot liền kề liên tiếp nhau**.
  - **ĐÚNG:** `A1 (11:00 Ngày 1)` → `A2 (19:00 Ngày 1)` → `A3 (11:00 Ngày 2)` → `B (19:00 Ngày 2)`
  - **CẤM:** `A1` → `B` → `A2` → `A3` *(kể cả video đăng nhanh, video test, hoặc video khác lịch).*
- **Hard Gate trước khi Public Phần 1:** Toàn bộ các phần của chuỗi (`A1`, `A2`, `A3`) phải đạt **`[6-QC_Done]`** (đã render video, thumbnail, caption sạch) **TRƯỚC khi bấm đăng/lên lịch `A1`**, để tránh việc Phần 2/3 trễ tiến độ buộc phải chèn video `B` vào giữa.
- **Quy tắc đặt tên đồng bộ:** Ghi rõ **`Phần 1` / `Phần 2` / `Phần 3`** (hoặc `Part 1/2/3`) ở cả **Description** lẫn **Thumbnail** (dùng chung 1 ảnh bìa gốc, chỉ đổi số phần).

## 3. Quy chuẩn Phụ đề Karaoke (Dynamic Subtitles)
- **Vị trí:** Căn giữa, cách đáy màn hình **~15–20%** (trên vùng caption TikTok, không che trung tâm bản đồ).
- **Kiểu chữ thống nhất:** Sans-serif in đậm (Montserrat ExtraBold / Inter Black / Be Vietnam Pro Black), chữ **TRẮNG**, viền đen mảnh/bóng đổ nhẹ.
- **Hiệu ứng nổi bật:** Hộp chữ nhật **ĐỎ (`#E52B2B`)** chạy highlight theo từng từ/cụm ngắn đúng nhịp giọng đọc.
- **Màu nhãn HUD (khác phụ đề):**
  - Nhãn địa danh trên map: Chữ trắng in hoa, viền đen.
  - Thẻ số liệu / cảnh báo nguy hiểm: Nền đỏ sẫm hoặc cam.
  - Thẻ trích dẫn / mốc thời gian: Chữ vàng kem (`#F5C542`).

## 4. Vùng an toàn UI & Thông số Export
- **Độ phân giải:** `1080 × 1920` (9:16), `30 fps`, Codec `H.264 (.mp4)`, Bitrate `12–16 Mbps`.
- **Safe Zone TikTok/Reels/Shorts:** Tránh đặt nhãn địa danh quan trọng hoặc thẻ số liệu ở:
  - Cạnh phải `140 px` (cột nút tim / comment / share).
  - Phía trên `160 px` (thanh tìm kiếm / Following).
  - Phía dưới `300 px` (caption / tên kênh / nhạc nền).
- **Gắn nhãn nội dung AI:** Bắt buộc bật cờ **"Nội dung do AI tạo"** khi đăng TikTok / Reels / YouTube Shorts (nếu dùng ảnh/giọng AI).

## 5. Công thức Description & Comment Ghim
- **Dòng 1 (Từ khóa + Phần + Mở tò mò):** `[Tên sự kiện + Năm] (Phần 1/2) — [1 câu tóm tắt cú twist gây tò mò nhất].` *(bỏ `(Phần X)` nếu là tập đơn)*.
- **Dòng 2 (Bối cảnh):** `1 câu ngắn về hệ quả lớn nhất của sự kiện.`
- **Dòng 3 (Kéo bình luận / dẫn phần tiếp):** `[Câu hỏi mở A hay B]? 👇` *(hoặc nhắc đón xem Phần tiếp theo lúc 11h/19h)*.
- **Hashtag (4–5 tag):** `#lichsu #lichsuthegioi #bando3d #kienthucthuvi #[tag_tap]`
- **Comment ghim:** Đăng xong 1 phút tự ghim 1 bình luận bổ sung chi tiết bên lề thú vị + hỏi ý kiến người xem (hoặc gắn link/nhắc giờ đăng Phần tiếp theo).

## 6. Lọc Từ Cấm TikTok (Voice / Lời thoại / Description)
Áp dụng đầy đủ 4 mức độ rủi ro (Đỏ / Cam / Vàng / Xanh) và từ điển chuyển đổi tại **[tiktok_word_filter_standard.md](tiktok_word_filter_standard.md)** (một nguồn chuẩn duy nhất cho cả Voice TTS, phụ đề OCR, Description và Comment ghim).

## 7. Điểm Checkpoint Tối ưu KPI
- Rà soát sau **Tập 5, Tập 15, Tập 30**:
  - `3s Hold Rate < 65%` -> Đổi biến thể Hook trong `hook_bank.md`.
  - `Completion Rate < 25%` -> Cắt gọn về 60–75s hoặc tách thêm Phần, tăng mật độ overlay mỗi 1.5–2s.
  - `Save / Comment thấp` -> Kiểm tra lại độ sắc của câu hỏi chốt cuối video.
