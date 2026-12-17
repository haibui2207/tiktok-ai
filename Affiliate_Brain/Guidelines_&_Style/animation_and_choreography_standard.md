# Tiêu chuẩn Diễn hoạt, Cử chỉ Ball & Sa bàn Động (`animation_and_choreography_standard.md`)

**Trạng thái:** BẮT BUỘC cho toàn bộ 100 tập (`#001` → `#100`). Tự động áp dụng ngay từ khâu dựng — KHÔNG chờ người dùng nhắc lại ở từng video.

---

## 1. Chuẩn Đồng bộ Phụ đề Karaoke theo Giọng đọc thật (`Voice-Locked Subtitles`)
- **CẤM** chia đều thời lượng các đoạn phụ đề theo cảm tính hoặc theo từng khối dài 4–6 giây.
- **BẮT BUỘC** chạy `ffmpeg -af silencedetect=noise=-32dB:d=0.18` trên file voice thật (`NNN_VO_Achird.wav`) để lấy đúng mốc ngắt nghỉ của từng vế câu.
- **BẮT BUỘC** áp dụng trọng số âm tiết (`word_weight`) cho các từ dài, số năm, quân số, tên riêng nước ngoài (ví dụ `80.000`, `Hannibal`, `Carthage`, `2/8`) để khung đỏ karaoke bám sát nhịp đọc thực tế của `Achird`.

## 2. Chuẩn Sa bàn Chiến thuật Động (`Animated Tactical Formation`)
- **CẤM** đặt 1 hình bộ binh / kỵ binh tĩnh cho cả đoạn thoại dài khi lời thoại đang mô tả **đội hình, thế trận, tiến quân, lùi nhử, đánh sườn hoặc bao vây** (`> 4 giây`).
- **BẮT BUỘC** dựng sơ đồ đội hình động trực tiếp trên bản đồ nền 3D theo từng pha khớp thoại:
  - Phân biệt màu khối quân rõ ràng giữa các phe + chú thích ngắn gọn (ví dụ `CARTHAGE (50.000)` tím/vàng vs `LA MÃ (~80.000)` đỏ).
  - Các khối quân phải **di chuyển, đổi hình dáng hoặc xoay góc thực sự** theo diễn biến (dàn ngang → nhô vòng cung → lùi tạo túi → khép cánh 90° → kỵ binh vòng khóa hậu → siết vòng vây `360°` kèm mũi tên đứt nét).

## 3. Chuẩn Kho Cử chỉ Hành động cho Ball (`Rich Action & Gesture Library`)
- **CẤM** chỉ dùng lặp đi lặp lại 2–3 ảnh Ball đổi mắt/miệng đơn điệu suốt cả video.
- **BẮT BUỘC** mỗi phe chính trong một tập có **tối thiểu 4–6 tư thế hành động/cử chỉ riêng biệt** bám sát cảm xúc và hành động từng câu thoại (tự động tạo bổ sung vào `Assets_Library/Shared_Assets/Balls/` nếu còn thiếu, tuân thủ nguyên tắc `Zero Extra Ball`):
  - **Nhóm tấn công / tự tin:** `attack` (cầm vũ khí lao tới), `confident` (giơ kiếm/đao ăn mừng sớm), `commander` (cầm gậy chỉ huy + cuộn bản đồ).
  - **Nhóm tâm lý / đối đáp:** `taunt` (nhếch mép vẫy dụ đối phương), `ponder` (nhìn lên suy tư cân nhắc quyết định), `smug`, `angry`.
  - **Nhóm bị động / thua trận:** `shocked` (giật mình né lùi), `trapped` (nép sau khiên toát mồ hôi dáo dác), `flee` (bỏ chạy kèm bụi bay), `sad`.
- Khi đổi từ tư thế này sang tư thế khác trên cùng 1 Ball, **BẮT BUỘC** thêm hiệu ứng nảy chuyển dáng (`pose_pop` co giãn nhẹ ~0.2s) để chuyển động có lực và tự nhiên.

## 4. Chuẩn Vũ đạo Chuyển động (`Dynamic Choreography`)
- **CẤM** ghim cố định 2 Ball ở gần như cùng 1 tọa độ từ đầu đến cuối video.
- **BẮT BUỘC** lập đường đi riêng cho Ball theo từng nhịp câu thoại bằng nội suy mượt (`ease_out_cubic` / `ease_in_out` `lerp`):
  - **Mở đầu (Hook):** Lướt vào từ 2 mép màn hình tiến về vùng trung tâm.
  - **Đối đầu / Dàn trận:** Dồn sát khi so sánh quân số, tách gọn xuống khung dưới khi sa bàn mở ra.
  - **Giao tranh / Sập bẫy:** Phe tấn công lao tới; phe bị bẫy bật lùi kèm rung màn hình (`screen shake`) + chớp đỏ `SẬP BẪY!` / `BLAST`.
  - **Bao vây / Rút chạy:** Phe vây di chuyển vòng cung ép sát; phe bị vây rung lắc trái phải trong trạng thái `trapped` / `flee`.
  - **Hậu quả / Kết mở:** Kẻ thắng nâng cao, kẻ thua tụt thấp; ở câu hỏi kết thúc tách gọn sang 2 bên để tôn chữ câu hỏi.

## 5. Cổng Tự kiểm bắt buộc trước khi bàn giao (`Pre-Delivery Gate`)
Trước khi xuất file `NNN_FINAL_1080x1920.mp4` cuối cùng, trợ lý tự soi đủ 4 mục:
1. Phụ đề karaoke đã bám mốc `silencedetect` thật của `Achird` chưa?
2. Các đoạn thoại mô tả đội hình/di chuyển quân đã có sa bàn diễn hoạt nhiều pha chưa?
3. Mỗi phe chính đã có tối thiểu 4–6 tư thế hành động/cử chỉ khác nhau và có `pose_pop` khi đổi dáng chưa?
4. Tọa độ Ball đã thay đổi theo diễn biến từng phân cảnh (không đứng chết 1 chỗ) chưa?
