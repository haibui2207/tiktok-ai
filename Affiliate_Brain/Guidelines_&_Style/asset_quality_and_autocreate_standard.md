# Tiêu chuẩn Tự Động Tạo Assets & Cấm "Làm Đại" Từng Phân Cảnh

## 1. Quy tắc Tự Động Mở Rộng Kho Assets (Auto-Create Permission)
Khi biên soạn hoặc dựng bất kỳ tập nào (`Ep_XX`), nếu gặp **thiếu hoặc không tìm thấy** asset phù hợp trong `Assets_Library/Shared_Assets/` hoặc `Assets_Library/SFX/`:
- **TỰ ĐỘNG CHO PHÉP tạo/tải bổ sung ngay** (Empireball mới, biểu cảm mới, Sprite khí tài đúng thời đại, nền Map 3D đúng địa lý, hoặc file SFX đúng ngữ cảnh).
- Lưu file mới đúng quy chuẩn thư mục cục bộ:
  - Ball: `Assets_Library/Shared_Assets/Balls/Ball_<Phe>_<bieucam>.png`
  - Sprite: `Assets_Library/Shared_Assets/Sprites/Sprite_<Ten>.png`
  - Overlay: `Assets_Library/Shared_Assets/Overlays/OVL_<Ten>.png`
  - SFX: `Assets_Library/SFX/<MA>_<ten>.wav` (hoặc `.mp3`, ghi rõ nguồn/bản quyền trong `README_SFX_License.md`)
- **Bắt buộc cập nhật ngay** bảng chỉ mục trong `Assets_Library/reusable_assets_index.md` (hoặc `sfx_master_library.md`) để tập sau dùng lại.

## 2. Quy tắc BẮT BUỘC Khớp Ngữ Cảnh — CẤM Làm Đại / Chọn Đại / Ghép Đại
Mỗi phân cảnh (`S01`, `S02`, ...) trong `script.md` và bản dựng video cuối **BẮT BUỘC khớp đúng ngữ cảnh lời thoại** ở cả 3 yếu tố:

1. **Hình ảnh (Map + Ball + Hiệu ứng):**
   - **Đúng phe & đúng thời đại:** KHÔNG lấy `Ball_Rome` thay cho `Ball_Sparta`, KHÔNG dùng xe tăng hiện đại cho trận cổ đại, KHÔNG dùng nền bản đồ châu Âu cho trận ở châu Á.
   - **Đúng biểu cảm với thoại:** Thoại đang nói về *sốc / mắc bẫy / hoang mang* → bắt buộc dùng `_shocked` / `_sad`, **CẤM** để nguyên `_neutral` hoặc `_smug` cho xong chuyện.
   - **Đúng hiệu ứng với dữ kiện:** Nói khoảng cách → đường đứt nét; nói bao vây → mũi tên/vòng vây; nói thời hạn → vòng đếm ngược; nói số liệu → thẻ `OVL_Stat_Badge`.
2. **Âm thanh SFX:**
   - **Đúng thời đại & tính chất sự kiện:** Trận cổ đại dùng `ANC_*` (kiếm, khiên, tù và, ngựa, voi) — **CẤM** ghép đại tiếng nổ/súng hiện đại (`MOD_*`).
   - **Đúng cảm xúc:** Cảnh tổn thất/bi kịch dùng tông trầm/nghiêm túc — **CẤM** dùng SFX hài hước (`CHR_04` trượt té).
3. **Hard Gate trước khi chuyển sang `[6-QC_Done]`:**
   - Nếu còn bất kỳ phân cảnh nào dùng asset "tạm bợ / na ná / lệch ngữ cảnh", **DỪNG XUẤT BẢN** — tự động tạo đúng asset thiếu rồi thay thế xong mới được đánh dấu đạt QC.

## 4. 3 Chốt chặn Chống Sai Cờ / Sai Quốc gia (Zero Extra Ball)
1. **Nguyên tắc `Zero Extra Ball`:** Trong mỗi phân cảnh (`S01..SXX`), **CHỈ hiển thị Ball của quốc gia/phe được nhắc trực tiếp trong lời thoại** (hoặc phe đối lập trực tiếp trong thế trận). **CẤM** thả thêm Ball không liên quan để "trang trí cho đỡ trống" (vd: đang nói về Pháp thì tuyệt đối không xuất hiện `Ball_USA`).
2. **Đối chiếu 1-1 từng cảnh (`S01..SXX`):** Trước khi xuất video, bắt buộc rà bảng khớp **`[Quốc gia/phe trong thoại]` ↔ `[Tên file Ball hiển thị]`** trên từng cảnh một, không kiểm tra gộp cả tập.
3. **Khóa bố cục & duyệt mắt cờ mới:** Khi tạo `Ball_*` mới bằng AI, prompt bắt buộc ghi rõ **hình dạng + thứ tự màu cờ** (tránh AI nhầm các cờ giống màu như Pháp / Hà Lan / Nga hoặc tự vẽ thêm chi tiết cờ Mỹ). Mọi file mới phải được **duyệt mắt đúng cờ 100%** trước khi lưu vào `Assets_Library/Shared_Assets/Balls/`.
