# Bộ Prompt Mẫu 3 Lớp (3D Relief Map + Empireball + I2V)

> **Quy tắc vàng:** KHÔNG yêu cầu AI viết chữ tiếng Việt, con số, nhãn địa danh hay mũi tên số liệu trực tiếp trong prompt. Mọi chữ/số/HUD sẽ làm ở Lớp 3 (CapCut/AE).

## Negative Prompt chung (Dán vào mọi prompt ảnh/video)
> `text, letters, numbers, labels, watermark, logo, UI, speech bubble, blurry, low resolution, gore, blood, dead bodies, realistic human gore, swastika, distorted flag, extra limbs, messy clutter`

---

## LỚP 1 — Nền Bản đồ Địa hình 3D (Base Map / Diorama)

### 1A. Bản đồ Toàn cảnh / Chia phe (Top-down 45°)
> `3D satellite relief diorama map of [khu vực địa lý, vd: southern Italy plains and winding river], handcrafted matte clay and resin terrain texture, elevated mountains and tiny forest clusters, territories color-coded in [màu phe A, vd: deep blue] and [màu phe B, vd: warm golden yellow] separated by a thin glowing neon orange border line, crisp studio lighting, tilt-shift miniature depth of field, clean open surface with no text or labels, Unreal Engine 5 style --ar 9:16`

### 1B. Bản đồ Đêm / Căng thẳng / Cao trào
> `Nighttime 3D relief terrain map of [khu vực], dark moody atmosphere with warm glowing miniature city lights and road networks, deep crimson red territory vs dark amber territory divided by a glowing fiery border line, subtle rim lighting, satellite miniature tilt-shift aesthetic, dramatic contrast, no text, no labels --ar 9:16`

### 1C. Cận cảnh Sa ban / Địa điểm then chốt (Cầu, Thành lũy, Căn cứ)
> `45-degree overhead 3D miniature diorama scene of [địa điểm, vd: ancient river crossing and fortified military camp], detailed tiny trees, dirt roads, miniature wooden tents/bridges/fortresses, crisp daylight or dramatic golden-hour rim light, matte clay and plastic model texture, shallow depth of field at top and bottom edges, no text --ar 9:16`

---

## LỚP 2 — Sticker 3D Empireball / Sprite Khí tài (Tách nền)

### 2A. Empireball / Countryball 3D (Tạo trên nền phẳng để xóa nền)
> `Single 3D glossy spherical countryball mascot representing [tên phe/mô tả màu cờ đơn giản, không chữ], wearing [phụ kiện thời đại từ character_bible, vd: small Roman red-plumed bronze helmet / none], large white cartoon eyes with clean black outline showing [biểu cảm: neutral / smug / angry / shocked with sweat drop / sad / X-eyes], subtle glossy studio reflection, soft contact shadow, centered isolated on a solid pure chroma-green #00FF00 background, clean silhouette, no text --ar 1:1`

### 2B. Sprite Khí tài / Đơn vị (Top-down hoặc 3/4 để bay/trượt trên map)
> `Isolated miniature 3D toy model of [đơn vị, vd: ancient war elephant / wooden trireme galley / Roman legion shield formation / fighter jet], top-down 45-degree angle, matte plastic and brushed metal texture, crisp silhouette, centered on a solid pure chroma-green #00FF00 background, studio lighting, no text --ar 1:1`

---

## CHUYỂN ĐỘNG — Prompt Image-to-Video (I2V: Kling / Runway / Veo)

### M1. Chuyển động Nền Map (Giữ nền ổn định, không méo địa hình)
> `Slow subtle camera push-in toward the center border, gentle ambient light shimmer along the glowing territory boundary, tiny drifting cloud shadows across the terrain, keep geography, roads, and miniature buildings completely rigid and unchanged, no sudden cuts, no warping`

### M2. Chuyển động Khói / Lửa / Nước tại chỗ
> `Static locked-off overhead miniature diorama shot, subtle rising smoke wisps and soft flickering fire glow at the marked point, gentle ripples on the river water surface, preserve exact terrain geometry and structure, cinematic slow motion`

---

## Quy tắc giữ nhất quán (Consistency)
- Khi tạo chuỗi map cho **cùng 1 tập**, luôn giữ nguyên **Seed** hoặc dùng **ảnh Map tổng thể đầu tiên làm Image Reference** (strength `0.35–0.55`) để màu lãnh thổ, chất liệu đất và góc ánh sáng không bị nhảy giữa các cảnh.
- Nếu mở rộng khung hình khi zoom-out, ưu tiên tạo nền hơi rộng hơn khung (tránh lộ mép gương/mirror edge rõ ở hai cạnh trên dưới).
