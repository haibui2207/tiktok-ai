# Character Bible — 3D Empireball / Countryball + 3D Relief Map

## 1. Kiến trúc 3 lớp (Bắt buộc cho 100 tập)
Thay vì bắt AI vẽ cả người, chữ tiếng Việt và bản đồ trong cùng 1 ảnh, mọi video được lắp từ **3 lớp tách rời**:
1. **Lớp 1 — Nền bản đồ 3D (Base Map / Diorama):** Địa hình nổi 3D góc nhìn trên xuống hoặc 45°, tô màu ranh giới theo phe, đường biên phát sáng. **KHÔNG vẽ chữ, KHÔNG vẽ nhân vật dính cứng vào nền.**
2. **Lớp 2 — Empireball / Countryball & Sprite khí tài:** Quả cầu 3D bóng nhẹ in cờ/huy hiệu phe + mắt hoạt hình biểu cảm + tối đa 1 phụ kiện thời đại. Xuất tách nền (PNG trong suốt) để đặt đúng vị trí, nảy, rung, trượt hoặc đổ mồ hôi.
3. **Lớp 3 — Motion Graphics & HUD (CapCut / After Effects):** Nhãn địa danh tiếng Việt, vòng radar/vòng vây, đường đứt nét đo khoảng cách, quỹ đạo tên/tên lửa, chớp nổ, thẻ số liệu, hộp trích dẫn, đồng hồ đếm ngược.

## 2. DNA Nhân vật (3D Empireball / Countryball)
- **Hình dáng:** Quả cầu hoàn hảo 3D (stylized glossy/satin sphere), viền màu cờ/huy hiệu sắc nét, không tay chân, không miệng.
- **Đôi mắt:** Mắt trắng viền đen rõ nét (to vừa phải), biểu cảm qua hình dạng mắt + mày nghiêng.
- **Bộ 6 biểu cảm chuẩn (lưu sẵn cho mỗi phe lớn):**
  1. `neutral` — Bình thản / quan sát
  2. `smug` — Tự tin thái quá / mưu mô (mắt nheo, nhướn 1 bên)
  3. `angry` — Phẫn nộ / quyết chiến (mắt xếch + khói/hơi nóng bốc lên)
  4. `shocked` — Sốc nặng / trợn mắt (mắt mở to + giọt mồ hôi)
  5. `sad` — Hoang mang / thất bại (mắt cụp, rưng rưng)
  6. `dead` — Gục ngã / bị xóa sổ (mắt dấu `X`, nghiêng nhẹ)
- **Mã màu lãnh thổ trên sa ban:** Phe trung tâm/tấn công ưu tiên **Đỏ sẫm / Cam nóng** hoặc **Vàng**; phe phòng thủ/đối lập dùng **Xanh dương đậm / Xanh lá** để mắt tách phe trong 0.5 giây.

## 3. Phụ kiện "Chống Lệch Thời Đại" (Gắn lên đầu Ball khi cần phân biệt)
- **Mùa 1 (Cổ đại / La Mã / Hy Lạp):** Mũ đồng mào lông đỏ (`Roman galea helmet`), vòng nguyệt quế vàng (`laurel wreath`), mũ sắt Sparta (`Corinthian helmet`).
- **Mùa 2 (Trung cổ Á/Âu):** Mũ sắt viền lông Mông Cổ (`fur-trimmed Mongol helmet`), vương miện vàng trung cổ, khăn đóng / mũ sắt Đại Việt cách điệu.
- **Mùa 3 (Cận đại / Công nghiệp):** Mũ ba sừng (`tricorn hat`), mũ Napoleon (`bicorne hat`), kính một mắt / mũ chóp cao.
- **Mùa 4–5 (Thế chiến / Lạnh / Hiện đại):** Mũ sắt M1 / mũ kê-pi quân đội, kính tròn nhỏ, tai nghe radar.

## 4. Quy tắc An toàn Hình ảnh
- KHÔNG tạo máu me, vết thương hở, thi thể chân thực trên sa ban.
- KHÔNG tạo biểu tượng chữ Vạn (Swastika) hoặc cờ cực đoan nhạy cảm — thay bằng huy hiệu màu trung tính / cách điệu.
- Với bản đồ hiện đại hoặc khu vực đang tranh chấp, chú ý kiểm tra đường biên/tên gọi phù hợp chuẩn quốc tế và chính sách nền tảng.
