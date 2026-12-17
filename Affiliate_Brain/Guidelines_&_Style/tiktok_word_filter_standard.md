# Tiêu chuẩn Lọc Từ Cấm TikTok (Voice / Lời thoại / Phụ đề / Description)

TikTok quét nội dung đồng thời qua **3 lớp tự động**: **ASR** (nghe trực tiếp file Voice), **OCR** (đọc chữ phụ đề karaoke & nhãn trên video), và **Text Scan** (Description, Hashtag, Comment ghim). Chỉ cần 1 trong 3 lớp dính từ rủi ro cao — đặc biệt ở **5 giây đầu** hoặc **dòng 1 Caption** — video rất dễ bị hạn chế đề xuất.

## 1. Phân loại 4 Mức độ Rủi ro

| Mức độ | Ý nghĩa | Áp dụng cho Voice / Phụ đề / Description |
| :--- | :--- | :--- |
| **ĐỎ (Cấm)** | Vi phạm trực tiếp Tiêu chuẩn Cộng đồng | **Tuyệt đối không dùng** ở cả 3 lớp (kể cả viết tắt/lách dấu). |
| **CAM (Rủi ro cao)** | Dễ bị hạn chế phân phối / tắt kiếm tiền / gắn cờ bạo lực | **Bắt buộc đổi sang từ thay thế** trước khi thu Voice & xuất bản. |
| **VÀNG (Trung tính có điều kiện)** | Từ sử học/thời sự thật; ổn khi đặt trong ngữ cảnh khách quan | Dùng vừa phải, **tránh lặp dày đặc trong 0–5s đầu và dòng 1 Caption**. |
| **XANH (An toàn)** | Cụm kể sử / chiến thuật sạch, giữ được kịch tính | **Ưu tiên dùng** xuyên suốt Voice, Phụ đề và Description. |

## 2. Từ điển Chuyển đổi Chuẩn (Cho Voice + Lời thoại + Description)

### A. Nhóm Bạo lực & Thương vong (Mức CAM → XANH)
| Từ tránh dùng (CAM) | Thay bằng (XANH — tự nhiên khi đọc TTS) | Ghi chú |
| :--- | :--- | :--- |
| Giết sạch, tàn sát, thảm sát | Xóa sổ khỏi bàn cờ, loại khỏi vòng chiến, quét sạch sức kháng cự | Không làm mất kịch tính |
| Đổ máu, tắm máu, máu chảy thành sông | Tổn thất nặng nề, trả giá đắt, chiến trường khốc liệt | Giữ đúng giọng phim tài liệu |
| Xác chết, thi thể, phanh thây | Binh sĩ ngã xuống, dấu vết chiến trường, danh tính giả | Đặc biệt chú ý khi nói về kế nghi binh |
| Chặt đầu, đầu rơi, hành quyết dã man | Xử tử, bị loại bỏ, đặt dấu chấm hết cho số phận | Không mô tả chi tiết hình thể |
| Diệt chủng | Cuộc thanh trừng tàn khốc, bi kịch nhân đạo | Thêm ngữ cảnh lịch sử rõ ràng |
| Tra tấn dã man | Ép cung, giam giữ khắc nghiệt, trừng phạt tàn nhẫn | Tránh miêu tả kỹ thuật gây sốc |

### B. Nhóm Tự hại (Mức ĐỎ / CAM → XANH)
| Từ tránh dùng | Thay bằng (XANH) |
| :--- | :--- |
| Tự sát, tự tử, treo cổ, cắt tay | Tự chấm dứt cuộc đời, kết liễu số phận, chọn cái chết để không rơi vào tay đối thủ |

### C. Nhóm Chính trị Cực đoan & Biểu tượng Nhạy cảm (Mức CAM → XANH)
| Từ tránh dùng | Thay bằng (XANH) |
| :--- | :--- |
| Phát xít Đức, Hitler (trực diện ở Hook/Caption) | Chế độ Berlin 1940, phe Trục, nhà độc tài Berlin |
| Chữ Vạn / Swastika | *(Không vẽ trên bản đồ/Ball, không nhắc trực diện làm từ khóa)* |
| Khủng bố cực đoan (gọi tên tổ chức) | Nhóm vũ trang cực đoan, thế lực phiến loạn |

### D. Nhóm Từ Thời sự / Quân sự Trung tính (Mức VÀNG — kiểm soát mật độ)
Các từ như: *tấn công, tiêu diệt, thiệt mạng, tên lửa, phá hủy, đánh chiếm, ám sát, chiến tranh, đảo chính, nổi dậy* **vẫn dùng được** khi tường thuật sự kiện lịch sử/bản tin khách quan (như video mẫu `@trend.ai.bmt`), nhưng tuân thủ 3 nguyên tắc:
1. Không nhồi quá **2 từ mức VÀNG** trong **5 giây đầu** (Hook).
2. Luôn giữ thái độ **trung lập, khách quan** (không cổ xúy bên nào).
3. Với số liệu nhạy cảm/cổ đại tranh cãi, gắn cụm rào an toàn: *"theo sử liệu ghi nhận..."*, *"ước tính khoảng..."*, *"giới sử học cho rằng..."*.

## 3. Quy tắc Riêng cho Từng Lớp

### 3.1. Lớp Voiceover (TTS / ASR)
- Viết sẵn bản sạch ngay trong cột `Lời thoại (Bản đọc TTS)` của `script.md` — **không** thu bản có từ cấm rồi mới cắt tiếng bíp (vừa xấu nhịp vừa gãy cảm xúc).
- Tránh cố tình đọc lệch phát âm hoặc thêm âm lấp liếm kiểu `"giế*"`, `"tự *"` — máy nghe không tự nhiên và người xem khó chịu.

### 3.2. Lớp Phụ đề & Chữ trên Màn hình (OCR)
- Phụ đề karaoke **khớp 100% với bản Voice đã lọc sạch** (tránh tình trạng Voice né nhưng phụ đề hiện thẳng từ cấm).
- **Tuyệt đối không** dùng kỹ thuật chèn ký tự rác (`g.i.ế.t`, `ch3t`, `tự s*t`) — vừa dễ bị nhận diện lách luật, vừa giảm tính chuyên nghiệp của kênh.

### 3.3. Lớp Description, Hashtag & Comment Ghim
- **Dòng 1 Caption:** Không đặt từ mức CAM ngay đầu dòng. Ưu tiên mở bằng **Tên sự kiện + Năm + Cú twist chiến thuật** (vd: *"[Cannae 216 TCN] — Vì sao 50.000 quân lại bao vây ngược được 86.000 tinh binh La Mã?"*).
- **Hashtag cấm:** Không dùng các tag nhạy cảm như `#thamSat`, `#dietChung`, `#tuTu`, `#phatXit`, `#mauMe`, `#gietChoc`. Chỉ dùng tag học thuật/ngành sạch (`#lichsu #lichsuthegioi #bando3d #kienthucthuvi #[tag_su_kien]`).
- **Comment ghim:** Lọc cùng chuẩn như Description (tránh trả lời tranh cãi gay gắt hoặc kích động thù hận vùng miền/dân tộc).

## 4. Quy trình Kiểm tra 3 Bước (Trước khi Xuất bản)
1. **Lọc tại `script.md`:** Quét toàn bộ cột lời thoại TTS, ưu tiên kiểm kỹ **Hook (0–5s)** và **Câu hỏi chốt**.
2. **Lọc khi làm Phụ đề & Nhãn HUD:** Đối chiếu phụ đề karaoke khớp 100% bản Voice sạch, không sót nhãn bản đồ chứa từ mức CAM.
3. **Lọc Caption + Hashtag + Comment ghim:** Chạy checklist cuối cùng trong `qc_checklist.md` trước khi bấm lên lịch `11:00 / 19:00`.
