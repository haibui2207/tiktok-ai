# Prompts — Tai Nghe A12 PRO MAX ULTRA (Style 2)

## 1. Hình ảnh sản phẩm thật (KHÔNG dùng AI tạo ảnh sản phẩm)
Tải trực tiếp từ CDN TikTok Shop (`ibyteimg.com`) theo đúng liên kết `1732168649627306182`:
- `assets/scenes/01_hero.webp` — Ảnh tổng thể A12 Pro Max Ultra + màn LCD + 2 ốp mèo 4D
- `assets/scenes/02_lcd.webp` — Graphic pin 5–7h & bảo vệ chip sạc
- `assets/scenes/03_ai_translate.webp` — Graphic tính năng báo thức / chế độ / AI dịch 134 ngôn ngữ
- `assets/scenes/04_features.webp` — Ảnh chụp thật hộp tai nghe LCD trên bàn cùng 2 ốp mèo 4D
- `assets/scenes/08_case_black_cat.webp` — Biến thể tai nghe + ốp 4D mèo đen
- `assets/scenes/09_case_orange_cat.webp` — Biến thể tai nghe + ốp 4D mèo cam

## 2. Prompt nhân vật 3D Countryball (nền chroma-key `#00FF00`)
- **`skeptic_question.png`:** Ball xám đá + sọc ngang hổ phách + đáy than chì, kính tròn gọng tối, mắt nheo nghi ngờ + dấu `?` nổi.
- **`skeptic_amazed.png`:** Edit từ `skeptic_question` — bỏ dấu `?`, mắt mở to lấp lánh hào hứng + 2 tia sáng vàng nhỏ.
- **`tech_smug.png`:** Ball trắng mờ + sọc ngang LCD xanh cyan phát sáng + đáy đen obsidian, 2 tai nghe trắng gắn bên hông, mắt cười tự tin + hộp sạc LCD nổi.
- **`tech_cart.png`:** Edit từ `tech_smug` — bỏ hộp sạc, mắt cười ấm áp + khiên tích xanh cyan (bảo hành) + icon giỏ hàng cam nhỏ.

## 3. Hậu kỳ Chroma-Key & Compositing
- Despill viền xanh, cắt bỏ vùng watermark góc dưới phải trước khi key.
- Chuyển động `ease_out_cubic`, nảy `pose_pop` (~0.24s) mỗi khi đổi pose.
- Ken Burns zoom nhẹ `4.5%` bên trong thẻ vuông bo góc `820×820` (`radius=38`).
- Phụ đề karaoke đồng bộ `ffmpeg -af silencedetect=noise=-32dB:d=0.18`.
- SFX trộn bằng `adelay` + `amix`: `CHR_01_huh_pop.wav`, `MAP_12_whoosh.wav`, `MAP_14_pop.wav`, `MAP_18_ding.wav`.
