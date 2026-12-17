# Chỉ mục Tài nguyên Dùng lại (`Assets_Library`)

Toàn bộ file ảnh PNG tách nền và template Motion Overlay lưu trực tiếp tại **`Assets_Library/Shared_Assets/`** trên máy cục bộ. Cập nhật bảng này mỗi khi tạo thêm Ball, Sprite hoặc Overlay mới để dùng lại xuyên suốt 100 tập.

## 1. Bộ Empireball / Countryball (`Assets_Library/Shared_Assets/Balls/`)
Quy ước đặt tên: `Ball_<TenPhe>_<bieucam>.png` (nền xanh `#00FF00` tách nền sạch trong CapCut/AE bằng Chroma Key).

| Mã Phe | Tên / Thời đại | Phụ kiện nhận diện | Biểu cảm đã có | Mùa sử dụng | Trạng thái |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Ball_Rome` | Cộng hòa / Đế chế La Mã | Mũ đồng mào lông đỏ (`galea`) | `neutral`, `shocked`, `angry`, `sad`, `attack`, `flee`, `confident`, `trapped` | Mùa 1 | `Đã tạo (8 tư thế)` |
| `Ball_Carthage` | Carthage (Hannibal) | Huy hiệu tím/vàng, vòng đồng | `smug`, `angry`, `shocked`, `attack`, `commander`, `taunt`, `ponder` | Mùa 1 | `Đã tạo (7 tư thế)` |
| `Ball_Sparta` | Sparta (Hy Lạp cổ) | Mũ Corinthian đỏ | - | Mùa 1 | `Chưa tạo` |
| `Ball_Persia` | Ba Tư cổ đại | Vương miện vàng cách điệu | - | Mùa 1 | `Chưa tạo` |
| `Ball_Macedon` | Macedonia (Alexander) | Mũ sắt, huy hiệu mặt trời | - | Mùa 1 | `Chưa tạo` |
| `Ball_Han` | Nhà Hán (Trung Hoa) | Huy hiệu đen/đỏ cổ | - | Mùa 1 | `Chưa tạo` |
| `Ball_DaiViet` | Đại Việt | Huy hiệu vàng/đỏ / mũ sắt cổ | - | Mùa 2, 3 | `Chưa tạo` |
| `Ball_Mongol` | Đế chế Mông Cổ | Mũ sắt viền lông | - | Mùa 2 | `Chưa tạo` |

## 2. Bộ Sprite Khí tài & Đơn vị (`Assets_Library/Shared_Assets/Sprites/`)
Quy ước đặt tên: `Sprite_<Ten>.png` (nền xanh `#00FF00`, góc 45°).

- **Đã tạo (Mùa 1 — Cổ đại):**
  - `Sprite_Legion_Block.png` (khối bộ binh La Mã)
  - `Sprite_Cavalry_Block.png` (đội kỵ binh cổ đại)
  - `Sprite_War_Elephant.png` (voi chiến Carthage)
- **Chưa tạo (sẽ bổ sung khi tới tập tương ứng):**
  - Mùa 1: `Sprite_Trireme_Ship`, `Sprite_Catapult`, `Sprite_Arrows_Volley`
  - Mùa 2 (Trung cổ): `Sprite_Knight_Block`, `Sprite_Horse_Archer`, `Sprite_Trebuchet`, `Sprite_Longship`, `Sprite_Cannon_Early`
  - Mùa 3 (Cận đại): `Sprite_Galleon_Ship`, `Sprite_Musket_Line`, `Sprite_Steam_Train`
  - Mùa 4–5 (Hiện đại): `Sprite_Tank`, `Sprite_Fighter_Jet`, `Sprite_Missile`, `Sprite_UAV`, `Sprite_Radar_Tower`, `Sprite_Submarine`, `Sprite_SAM_Battery`

## 3. Bộ Template Motion Overlay (`Assets_Library/Shared_Assets/Overlays/`)
PNG nền trong suốt (`RGBA`) kéo thả trực tiếp vào CapCut / Premiere / AE:

- **Đã tạo:**
  - `OVL_Radar_Pulse.png` — vòng radar đỏ phát sáng đồng tâm
  - `OVL_Stat_Badge_Red.png` — thẻ số liệu nền đỏ nhấn vàng
  - `OVL_Stat_Badge_Gold.png` — thẻ số liệu nền tối viền vàng
  - `OVL_Quote_Card.png` — hộp trích dẫn tối viền vàng
  - `OVL_Countdown_Ring.png` — vòng tròn đếm ngược thời gian
  - `OVL_Route_Arrow_Red.png` — mũi tên đứt nét đỏ phát sáng
  - `OVL_Route_Arrow_Gold.png` — mũi tên đứt nét vàng phát sáng
- **Chưa tạo (preset động dựng 1 lần trên app):** `OVL_Blast_Flash`, `OVL_Sub_Karaoke`
