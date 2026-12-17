# Quy chuan Voice, BGM & Cong thuc Mix Audio

## 1. Danh sach 10 Giong Nam de Test & Chot 1 Giong Co dinh
- **Nhom AI Quoc te (Doc muot ten rieng nuoc ngoai):**
  1. `Tung Dang (ElevenLabs)` - Bac, tram am, vang, ro chu.
  2. `Xuan Luong (ElevenLabs)` - Bac, trung nien, chuan tin tuc/tai lieu.
  3. `Huy Le (ElevenLabs)` - Bac, diem tinh, sac net, chuyen nghiep.
  4. `Tuan (ElevenLabs)` - Trung nien, ke chuyen tin cay.
  5. `Bob (ElevenLabs)` - Bac, tram sau, hop tap bi an/bi kich.
- **Nhom AI Viet Nam (Chuan thanh dieu thuan Viet / Han-Viet, chi phi toi uu):**
  6. `Manh Dung (Vbee)` - Bac, nghiem tuc, dut khoat (day toc do 1.1x–1.15x).
  7. `Anh Khoi (Vbee)` - Bac, tram am, ke su co hon (day toc do 1.15x).
  8. `Thanh Long (Vbee)` - Bac, phong cach Podcast hien dai.
  9. `Minh Quan (Viettel AI)` / `Minh Quang (FPT.AI)` - Nam mien Nam, ro rang, gan gui.
  10. `NamMinhNeural (Azure / Edge TTS)` - Nhanh, gon, khong luyen lay thua.

### Bai Test Chuan (20 giay — Dan vao cac giong de so sanh)
> "Nam 216 truoc Cong nguyen, tai canh dong Cannae. Voi chi 50.000 quan trong tay, Hannibal van quyet dinh doi dau truc dien voi 86.000 tinh binh La Ma. Mot doi hinh vong cung ky la duoc dung len. Va chi trong dung 1 ngay, de che hung manh nhat Dia Trung Hai nhan lay that bai tham khoc nhat lich su."

- **Giọng đã chốt cho kênh:** `Achird (Gemini TTS, vi-VN)` | Tốc độ: `~1.0x–1.05x` (nhịp đều ~19s/đoạn test)
- **Style prompt cố định (dán nguyên văn khi tạo voice mọi tập):** `Young Southern Vietnamese male narrator (giọng miền Nam Sài Gòn rõ nét), friendly everyday voice, light mid-range pitch, NOT deep, smooth engaging pace.`

## 2. Nhac nen (BGM) & Ban quyen
Luu 4 playlist sach ban quyen (Epidemic Sound / Artlist / Pixabay / Suno Commercial) de dang cheo TikTok + Shorts + Reels khong bi tat tieng:
1. `BGM_01_Ancient_Epic`: Trong tran, dan day don dap (Mua 1–2).
2. `BGM_02_Mystery_Strategy`: Nhip deu, cang thang, trinh tham (Moi mua).
3. `BGM_03_Tragic_Disaster`: Bi trang, tram lang (Tham hoa, sup do).
4. `BGM_04_Modern_Pulse`: Nhip dien tu nhe, nhanh (Mua 3–5).

## 3. Cong thuc Mix Audio & SFX (Mastering)
- **Master Output:** `-14 LUFS` den `-12 LUFS`, True Peak tran `-1.0 dB`.
- **Track 1 (Voiceover):** `-6 dB` den `-3 dB` | High-pass filter cat duoi `80 Hz` | Compressor `3:1`.
- **Track 2 (SFX):** `-14 dB` den `-10 dB` | **KHONG** de dinh SFX de len am tiet dau cua tu khoa. Dat `Whoosh` truoc cau `0.15s`, dat `Boom` sau khi dut cau.
- **Track 3 (BGM):** `-24 dB` den `-18 dB` | Bat **Sidechain Auto-Ducking** giam them `4–6 dB` khi Voice noi.
- **Track 4 (Ambience):** `-32 dB` den `-28 dB`.

## 4. Luật Chống Ồn (Anti-Clutter — Bảo vệ giọng `Achird`)
Vì định dạng 3 lớp có sự kiện Overlay mới mỗi **1.5–3 giây**, bắt buộc tuân thủ:
- **Tối đa `2` lớp SFX trùng cùng 1 thời điểm** (vd: 1 lớp chuyển động `Whoosh` + 1 lớp điểm nhấn `Boom/Pop`). Không chồng 3–4 tiếng cùng lúc.
- **Tầng âm lượng phụ cho Overlay lặp nhiều:** Các tiếng `Pop` (`MAP_14`), `Tick` (`TIME_01/02`), `Draw` (`MAP_03`) kéo xuống **`-18 dB` đến `-16 dB`** để không lấn giọng nam trẻ miền Nam `Achird`.
- **Không cắt ngang từ khóa:** Luôn đặt `Whoosh` trước câu `0.15s`, đặt `Boom` sau khi dứt câu hoặc vào khoảng nghỉ.
- **Kho SFX cục bộ sạch bản quyền:** Lưu trực tiếp tại `Assets_Library/SFX/` (xem `Assets_Library/SFX/README_SFX_License.md`).
