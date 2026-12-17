import os
import json
import math
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# Paths
WORKDIR = "/working_dir/c_06b17f63b935506c"
IMG_DIR = os.path.join(WORKDIR, "user_uploaded_files/ttl=63d/tool_generated")
RAW_DIR = os.path.join(WORKDIR, "artifacts/danycase_build/raw")
SFX_DIR = os.path.join(WORKDIR, "artifacts/danycase_build/sfx")
OUT_DIR = os.path.join(WORKDIR, "artifacts/danycase_build/out")
os.makedirs(OUT_DIR, exist_ok=True)

W, H = 1080, 1920
FPS = 30

# Fonts (confirmed installed with full Vietnamese glyph support)
FONT_BOLD = "/usr/share/fonts/truetype/remy-style-packs/PlusJakartaSans-Bold.ttf"
FONT_MED = "/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf"
if not os.path.exists(FONT_BOLD):
    FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
if not os.path.exists(FONT_MED):
    FONT_MED = FONT_BOLD

# Ball image references (100% consistent horizontal V1 & 2-character V2)
BALL_FILES = {
    # Concept 1 (single minimalist Ball - horizontal charcoal / white / navy)
    "c1_annoyed": "watermarked_img_14369798901231941559.png",
    "c1_amazed": "watermarked_img_7806963874204135045.png",
    "c1_inspect": "watermarked_img_6120633916328461724.png",
    "c1_colors": "watermarked_img_16632160488210225029.png",
    "c1_cart": "watermarked_img_12413145568599972988.png",
    # Concept 2 (dialogue pair: MessyDesk vs CleanSetup)
    "c2_messy_tired": "watermarked_img_6945082129113046398.png",
    "c2_messy_amazed": "watermarked_img_13101802856885489718.png",
    "c2_clean_smug": "watermarked_img_8504057590719941915.png",
    "c2_clean_colors": "watermarked_img_13395784292711579710.png",
}

def chroma_key_ball(path, size=540):
    """Remove pure bright green background with soft despill and trim corner watermark."""
    im = Image.open(path).convert("RGBA")
    arr = np.array(im, dtype=np.float32)
    h, w, _ = arr.shape
    # Erase small bottom-right Gemini sparkle area (pure green replacement before keying)
    arr[int(h * 0.80):, int(w * 0.80):, :3] = [0, 255, 0]

    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
    # Green dominance metric
    max_rb = np.maximum(r, b)
    green_excess = g - max_rb

    # Smooth alpha ramp
    alpha = np.clip(1.0 - (green_excess - 35.0) / 55.0, 0.0, 1.0)
    # Despill edges
    spill_mask = green_excess > 15.0
    g_despilled = np.where(spill_mask, np.minimum(g, max_rb + 15.0), g)

    out = np.zeros_like(arr, dtype=np.uint8)
    out[:, :, 0] = np.clip(r, 0, 255).astype(np.uint8)
    out[:, :, 1] = np.clip(g_despilled, 0, 255).astype(np.uint8)
    out[:, :, 2] = np.clip(b, 0, 255).astype(np.uint8)
    out[:, :, 3] = np.clip(alpha * 255.0, 0, 255).astype(np.uint8)

    keyed = Image.fromarray(out, mode="RGBA")
    # Tight crop to visible alpha bounding box
    bbox = keyed.getbbox()
    if bbox:
        pad = 12
        x0 = max(0, bbox[0] - pad)
        y0 = max(0, bbox[1] - pad)
        x1 = min(w, bbox[2] + pad)
        y1 = min(h, bbox[3] + pad)
        keyed = keyed.crop((x0, y0, x1, y1))

    # Resize maintaining aspect ratio so max dim = size
    keyed.thumbnail((size, size), Image.Resampling.LANCZOS)
    return keyed

def crop_product_image(filename, crop_box_frac, target_w=960, target_h=720, radius=36):
    """Crop clean product photo from iOS screenshot and frame with rounded corners + border."""
    im = Image.open(os.path.join(RAW_DIR, filename)).convert("RGBA")
    w, h = im.size
    x0, y0, x1, y1 = crop_box_frac
    cropped = im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
    # Cover resize
    cw, ch = cropped.size
    scale = max(target_w / cw, target_h / ch)
    nw, nh = int(cw * scale), int(ch * scale)
    resized = cropped.resize((nw, nh), Image.Resampling.LANCZOS)
    left = (nw - target_w) // 2
    top = (nh - target_h) // 2
    card = resized.crop((left, top, left + target_w, top + target_h))

    mask = Image.new("L", (target_w, target_h), 0)
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle([0, 0, target_w, target_h], radius=radius, fill=255)
    out = Image.new("RGBA", (target_w, target_h), (0, 0, 0, 0))
    out.paste(card, (0, 0), mask)
    return out

def make_bg():
    """Modern dark navy-charcoal minimalist gradient background with subtle soft glow."""
    bg = Image.new("RGBA", (W, H), (14, 18, 28, 255))
    arr = np.zeros((H, W, 4), dtype=np.uint8)
    y = np.linspace(0, 1, H)[:, None]
    # Vertical gradient: deep slate-navy top -> slightly warmer charcoal bottom
    arr[:, :, 0] = (14 + 14 * (1 - y) + 6 * y).astype(np.uint8)
    arr[:, :, 1] = (18 + 18 * (1 - y) + 8 * y).astype(np.uint8)
    arr[:, :, 2] = (30 + 28 * (1 - y) + 12 * y).astype(np.uint8)
    arr[:, :, 3] = 255
    bg = Image.fromarray(arr, mode="RGBA")
    # Subtle soft blue-gray halo behind product card
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([120, 260, 960, 1080], fill=(70, 98, 145, 42))
    glow = glow.filter(ImageFilter.GaussianBlur(95))
    bg = Image.alpha_composite(bg, glow)
    return bg

def ease_out_cubic(t):
    t = max(0.0, min(1.0, t))
    return 1.0 - (1.0 - t) ** 3

def pose_pop_scale(elapsed):
    """Subtle ~0.22s squash-pop bounce when changing Ball pose."""
    if elapsed < 0 or elapsed > 0.24:
        return 1.0
    p = elapsed / 0.24
    return 1.0 + 0.14 * math.sin(p * math.pi) * (1.0 - p * 0.4)

def wrap_lines(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], []
    for w in words:
        test = " ".join(cur + [w])
        if draw.textlength(test, font=font) <= max_w or not cur:
            cur.append(w)
        else:
            lines.append(" ".join(cur))
            cur = [w]
    if cur:
        lines.append(" ".join(cur))
    return lines

def draw_karaoke_box(draw, text, t_start, t_end, t_now, font, y_center=1560, accent=(255, 198, 66, 255), speaker_label=None, speaker_color=(120, 195, 255, 255)):
    if not text:
        return
    words = text.split()
    # Word weights proportional to char length + digits
    weights = [max(1.0, len(w) * 0.8 + (1.5 if any(c.isdigit() for c in w) else 0.0)) for w in words]
    total_w = sum(weights)
    prog = max(0.0, min(0.9999, (t_now - t_start) / max(0.05, t_end - t_start)))
    cum = 0.0
    active_idx = len(words) - 1
    for i, wt in enumerate(weights):
        cum += wt / total_w
        if prog <= cum:
            active_idx = i
            break

    max_line_w = 910
    # Split into lines preserving word index
    lines = []
    cur_line = []
    cur_text = ""
    for i, w in enumerate(words):
        cand = (cur_text + " " + w).strip()
        if draw.textlength(cand, font=font) <= max_line_w or not cur_line:
            cur_line.append((i, w))
            cur_text = cand
        else:
            lines.append(cur_line)
            cur_line = [(i, w)]
            cur_text = w
    if cur_line:
        lines.append(cur_line)

    line_h = 66
    pad_x, pad_y = 32, 22
    box_w = min(980, max(draw.textlength(" ".join(w for _, w in ln), font=font) for ln in lines) + pad_x * 2)
    box_h = len(lines) * line_h + pad_y * 2
    x0 = (W - box_w) // 2
    y0 = y_center - box_h // 2

    # Dark translucent pill container
    draw.rounded_rectangle([x0, y0, x0 + box_w, y0 + box_h], radius=26, fill=(10, 14, 24, 218), outline=(255, 255, 255, 38), width=2)

    if speaker_label:
        sf = ImageFont.truetype(FONT_BOLD, 28)
        sw = draw.textlength(speaker_label, font=sf) + 28
        sx = x0 + 24
        sy = y0 - 24
        draw.rounded_rectangle([sx, sy, sx + sw, sy + 40], radius=16, fill=speaker_color)
        draw.text((sx + 14, sy + 4), speaker_label, font=sf, fill=(14, 18, 28, 255))

    for li, ln in enumerate(lines):
        full_txt = " ".join(w for _, w in ln)
        lw = draw.textlength(full_txt, font=font)
        cx = (W - lw) // 2
        cy = y0 + pad_y + li * line_h + 4
        for wi, w in ln:
            ww = draw.textlength(w, font=font)
            if wi == active_idx:
                draw.rounded_rectangle([cx - 8, cy - 4, cx + ww + 8, cy + 52], radius=12, fill=accent)
                draw.text((cx, cy), w, font=font, fill=(18, 22, 32, 255))
            else:
                color = (255, 255, 255, 255) if wi < active_idx else (210, 218, 232, 235)
                draw.text((cx, cy), w, font=font, fill=color)
            cx += ww + draw.textlength(" ", font=font)

def draw_badge(draw, text, x_center, y_top, font, bg_fill=(255, 198, 66, 255), text_fill=(14, 18, 28, 255)):
    tw = draw.textlength(text, font=font)
    pw, ph = tw + 48, 56
    x0 = x_center - pw // 2
    draw.rounded_rectangle([x0, y_top, x0 + pw, y_top + ph], radius=28, fill=bg_fill)
    draw.text((x0 + 24, y_top + 10), text, font=font, fill=text_fill)

def mix_audio(vo_path, sfx_events, total_dur, out_wav):
    """Mix Vietnamese VO with timed subtle SFX cues using ffmpeg adelay + amix."""
    inputs = ["-i", vo_path]
    filter_parts = [f"[0:a]volume=1.0,apad=pad_dur={total_dur:.2f}[vo]"]
    labels = ["[vo]"]
    for idx, (sfx_file, t_sec, vol) in enumerate(sfx_events, start=1):
        sfx_path = os.path.join(SFX_DIR, sfx_file)
        if not os.path.exists(sfx_path):
            continue
        inputs.extend(["-i", sfx_path])
        delay_ms = int(t_sec * 1000)
        lbl = f"[s{idx}]"
        filter_parts.append(f"[{idx}:a]volume={vol},adelay={delay_ms}|{delay_ms}{lbl}")
        labels.append(lbl)
    amix = f"{''.join(labels)}amix=inputs={len(labels)}:duration=first:dropout_transition=0:normalize=0,atrim=0:{total_dur:.2f}[aout]"
    filter_parts.append(amix)
    cmd = ["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filter_parts), "-map", "[aout]", "-ac", "2", "-ar", "44100", out_wav]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def render_video(tag, duration, vo_wav, scenes, subs, sfx_events, ball_cache, product_cache, bg_base, mode="v1"):
    total_frames = int(math.ceil(duration * FPS))
    mixed_wav = os.path.join(OUT_DIR, f"{tag}_mixed.wav")
    mix_audio(vo_wav, sfx_events, duration, mixed_wav)

    out_mp4 = os.path.join(OUT_DIR, f"Demo_Affiliate_Danycase_{tag}_FINAL_1080x1920.mp4")
    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-",
        "-i", mixed_wav,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest",
        "-movflags", "+faststart",
        out_mp4
    ]
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)

    f_title = ImageFont.truetype(FONT_BOLD, 34)
    f_tag = ImageFont.truetype(FONT_BOLD, 28)
    f_sub = ImageFont.truetype(FONT_BOLD, 44)
    f_cta = ImageFont.truetype(FONT_BOLD, 34)

    for fi in range(total_frames):
        t = fi / FPS
        frame = bg_base.copy()
        draw = ImageDraw.Draw(frame, "RGBA")

        # Find current scene
        sc = scenes[-1]
        for s in scenes:
            if s["start"] <= t < s["end"]:
                sc = s
                break
        st = t - sc["start"]
        sdur = max(0.01, sc["end"] - sc["start"])
        prog = min(1.0, st / sdur)

        # 1. Top header bar
        header_label = "DANYCASE · LÓT BÀN NỈ 3MM" if mode == "v1" else "SO SÁNH SETUP · DANYCASE 3MM"
        draw_badge(draw, header_label, W // 2, 108, f_title, bg_fill=(38, 48, 70, 255), text_fill=(242, 246, 255, 255))
        if sc.get("chip"):
            draw_badge(draw, sc["chip"], W // 2, 182, f_tag, bg_fill=sc.get("chip_bg", (255, 198, 66, 255)), text_fill=(14, 18, 28, 255))

        # 2. Product Card with gentle Ken Burns zoom
        card_img = product_cache[sc["img"]]
        zoom = 1.0 + 0.05 * ease_out_cubic(prog)
        cw, ch = card_img.size
        zw, zh = int(cw * zoom), int(ch * zoom)
        zcard = card_img.resize((zw, zh), Image.Resampling.BILINEAR)
        # Keep card inside rounded 960x720 window
        left, top = (zw - cw) // 2, (zh - ch) // 2
        zcard = zcard.crop((left, top, left + cw, top + ch))
        card_x = (W - cw) // 2
        card_y = 268
        # Card soft drop shadow
        draw.rounded_rectangle([card_x + 8, card_y + 16, card_x + cw + 8, card_y + ch + 16], radius=38, fill=(0, 0, 0, 95))
        frame.paste(zcard, (card_x, card_y), zcard)
        draw.rounded_rectangle([card_x, card_y, card_x + cw, card_y + ch], radius=36, outline=(255, 255, 255, 55), width=3)

        # 3. Animated Ball(s) with smooth choreography + pose_pop
        for b in sc["balls"]:
            pose_img = ball_cache[b["pose"]]
            move_p = ease_out_cubic(min(1.0, st / 0.45))
            bx = b["x0"] + (b["x1"] - b["x0"]) * move_p
            by = b["y0"] + (b["y1"] - b["y0"]) * move_p
            # Gentle idle float + optional micro shake
            by += math.sin(t * 4.2 + b.get("phase", 0.0)) * 7.0
            if b.get("shake"):
                bx += math.sin(t * 36.0) * 6.0 * max(0.0, 1.0 - st / 1.4)
            scale = b.get("scale", 1.0) * pose_pop_scale(st)
            if scale != 1.0:
                bw, bh = int(pose_img.width * scale), int(pose_img.height * scale)
                pimg = pose_img.resize((max(1, bw), max(1, bh)), Image.Resampling.BILINEAR)
            else:
                pimg = pose_img
            # Soft shadow under ball
            sw = int(pimg.width * 0.56)
            sh = 28
            draw.ellipse([int(bx - sw / 2), int(by + pimg.height * 0.36), int(bx + sw / 2), int(by + pimg.height * 0.36 + sh)], fill=(0, 0, 0, 72))
            frame.paste(pimg, (int(bx - pimg.width / 2), int(by - pimg.height / 2)), pimg)

        # 4. Optional CTA pill near bottom
        if sc.get("cta"):
            pulse = 1.0 + 0.04 * math.sin(t * 7.0)
            cta_y = 1710 - int((pulse - 1.0) * 90)
            draw_badge(draw, "XEM GIỎ HÀNG BÊN DƯỚI »", W // 2, cta_y, f_cta, bg_fill=(255, 118, 48, 255), text_fill=(255, 255, 255, 255))

        # 5. Voice-locked Karaoke Subtitle
        cur_sub = None
        for sb in subs:
            if sb["start"] <= t <= sb["end"] + 0.12:
                cur_sub = sb
                break
        if cur_sub:
            draw_karaoke_box(
                draw,
                cur_sub["text"],
                cur_sub["start"],
                cur_sub["end"],
                t,
                f_sub,
                y_center=1555,
                accent=cur_sub.get("accent", (255, 198, 66, 255)),
                speaker_label=cur_sub.get("speaker"),
                speaker_color=cur_sub.get("speaker_color", (120, 195, 255, 255)),
            )

        proc.stdin.write(frame.convert("RGB").tobytes())

    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg failed for {tag}")
    print(f"RENDERED {out_mp4} ({os.path.getsize(out_mp4)/1024/1024:.2f} MB)")

def main():
    print("Preparing background, product crops & chroma-keyed Balls...")
    bg_base = make_bg()
    product_cache = {
        "hero": crop_product_image("IMG_9660.PNG", (0.0, 0.25, 1.0, 0.72)),
        "texture": crop_product_image("IMG_9661.PNG", (0.0, 0.26, 1.0, 0.76)),
        "colors": crop_product_image("IMG_9662.PNG", (0.0, 0.31, 1.0, 0.74)),
        "dots": crop_product_image("IMG_9663.PNG", (0.0, 0.26, 1.0, 0.76)),
        "felt3mm": crop_product_image("IMG_9668.PNG", (0.02, 0.26, 0.98, 0.60)),
    }
    ball_cache = {k: chroma_key_ball(os.path.join(IMG_DIR, v), size=490) for k, v in BALL_FILES.items()}
    print("Balls keyed:", list(ball_cache.keys()))

    # ========== V1: 1 Main Minimalist Ball ==========
    v1_dur = 21.74
    v1_scenes = [
        {"start": 0.00, "end": 3.56, "img": "texture", "chip": "TRƯỢT CHUỘT · LẠNH TAY?", "chip_bg": (122, 184, 255, 255),
         "balls": [{"pose": "c1_annoyed", "x0": 320, "x1": 540, "y0": 1245, "y1": 1225, "scale": 0.98, "shake": True}]},
        {"start": 3.56, "end": 5.93, "img": "hero", "chip": "ĐỔI SANG DANYCASE", "chip_bg": (255, 198, 66, 255),
         "balls": [{"pose": "c1_amazed", "x0": 540, "x1": 540, "y0": 1255, "y1": 1215, "scale": 1.02}]},
        {"start": 5.93, "end": 10.81, "img": "felt3mm", "chip": "MẶT NỈ DÀY 3MM · ÊM TAY", "chip_bg": (255, 198, 66, 255),
         "balls": [{"pose": "c1_amazed", "x0": 540, "x1": 560, "y0": 1215, "y1": 1225, "scale": 1.0}]},
        {"start": 10.81, "end": 15.22, "img": "dots", "chip": "CHẤM BI CHỐNG TRƯỢT", "chip_bg": (118, 224, 178, 255),
         "balls": [{"pose": "c1_inspect", "x0": 680, "x1": 540, "y0": 1225, "y1": 1215, "scale": 1.02}]},
        {"start": 15.22, "end": 18.27, "img": "colors", "chip": "3 TÔNG: XÁM SÁNG · XÁM · XÁM ĐEN", "chip_bg": (224, 232, 248, 255),
         "balls": [{"pose": "c1_colors", "x0": 380, "x1": 540, "y0": 1220, "y1": 1220, "scale": 0.98}]},
        {"start": 18.27, "end": 21.74, "img": "hero", "chip": "NÂNG CẤP GÓC LÀM VIỆC", "chip_bg": (255, 118, 48, 255), "cta": True,
         "balls": [{"pose": "c1_cart", "x0": 540, "x1": 540, "y0": 1230, "y1": 1210, "scale": 1.02}]},
    ]
    v1_subs = [
        {"start": 0.00, "end": 1.32, "text": "Ngồi làm việc lâu mà tay lạnh ngắt,"},
        {"start": 1.67, "end": 3.15, "text": "chuột cứ trượt trên mặt bàn trơn bóng hả?"},
        {"start": 3.56, "end": 5.62, "text": "Đổi qua tấm lót bàn nỉ DANYCASE này là khác hẳn liền."},
        {"start": 5.93, "end": 8.22, "text": "Bề mặt nỉ dày 3mm siêu mềm, mịn,"},
        {"start": 8.45, "end": 10.37, "text": "êm cổ tay và không còn lạnh tay nữa."},
        {"start": 10.81, "end": 12.99, "text": "Lật mặt dưới lên nè, dày đặc hạt chấm bi chống trượt,"},
        {"start": 13.20, "end": 14.90, "text": "bám chắc mặt bàn xê dịch không nổi."},
        {"start": 15.22, "end": 17.94, "text": "Có đủ 3 tông dễ phối: xám sáng, xám và xám đen."},
        {"start": 18.27, "end": 19.45, "text": "Gọn gàng hẳn góc làm việc luôn,"},
        {"start": 19.71, "end": 21.74, "text": "bấm giỏ hàng bên dưới xem kích thước hợp bàn bạn nha."},
    ]
    v1_sfx = [
        ("CHR_01_huh_pop.wav", 0.15, 0.35),
        ("MAP_12_whoosh.wav", 3.52, 0.32),
        ("MAP_14_pop.wav", 5.90, 0.30),
        ("MAP_12_whoosh.wav", 10.75, 0.30),
        ("MAP_14_pop.wav", 15.18, 0.30),
        ("MAP_18_ding.wav", 19.65, 0.35),
    ]

    # ========== V2: 2 Contrasting Balls in Dialogue ==========
    v2_dur = 29.21
    v2_scenes = [
        {"start": 0.00, "end": 3.49, "img": "texture", "chip": "GÓC BÀN CŨ · RỐI & LẠNH", "chip_bg": (222, 182, 146, 255),
         "balls": [
             {"pose": "c2_messy_tired", "x0": 180, "x1": 310, "y0": 1235, "y1": 1215, "scale": 0.88, "shake": True},
             {"pose": "c2_clean_smug", "x0": 920, "x1": 790, "y0": 1245, "y1": 1240, "scale": 0.72, "phase": 1.6},
         ]},
        {"start": 3.49, "end": 5.62, "img": "hero", "chip": "GIẢI PHÁP: DANYCASE 3MM", "chip_bg": (122, 196, 255, 255),
         "balls": [
             {"pose": "c2_messy_tired", "x0": 310, "x1": 270, "y0": 1215, "y1": 1240, "scale": 0.74},
             {"pose": "c2_clean_smug", "x0": 790, "x1": 740, "y0": 1240, "y1": 1205, "scale": 0.90, "phase": 1.6},
         ]},
        {"start": 5.62, "end": 8.67, "img": "felt3mm", "chip": "NỈ CÓ MỎNG KHÔNG?", "chip_bg": (222, 182, 146, 255),
         "balls": [
             {"pose": "c2_messy_tired", "x0": 270, "x1": 330, "y0": 1240, "y1": 1210, "scale": 0.86},
             {"pose": "c2_clean_smug", "x0": 740, "x1": 780, "y0": 1205, "y1": 1240, "scale": 0.74, "phase": 1.6},
         ]},
        {"start": 8.67, "end": 12.83, "img": "felt3mm", "chip": "DÀY 3MM · SIÊU MỀM MỊN", "chip_bg": (255, 198, 66, 255),
         "balls": [
             {"pose": "c2_messy_tired", "x0": 330, "x1": 280, "y0": 1210, "y1": 1240, "scale": 0.74},
             {"pose": "c2_clean_smug", "x0": 780, "x1": 740, "y0": 1240, "y1": 1205, "scale": 0.90, "phase": 1.6},
         ]},
        {"start": 12.83, "end": 15.11, "img": "dots", "chip": "CÓ BỊ TRƯỢT KHÔNG?", "chip_bg": (222, 182, 146, 255),
         "balls": [
             {"pose": "c2_messy_tired", "x0": 280, "x1": 325, "y0": 1240, "y1": 1215, "scale": 0.86},
             {"pose": "c2_clean_smug", "x0": 740, "x1": 775, "y0": 1205, "y1": 1240, "scale": 0.74, "phase": 1.6},
         ]},
        {"start": 15.11, "end": 18.57, "img": "dots", "chip": "CHẤM BI CHỐNG TRƯỢT", "chip_bg": (118, 224, 178, 255),
         "balls": [
             {"pose": "c2_messy_tired", "x0": 325, "x1": 270, "y0": 1215, "y1": 1240, "scale": 0.72},
             {"pose": "c2_clean_smug", "x0": 775, "x1": 730, "y0": 1240, "y1": 1205, "scale": 0.90, "phase": 1.6},
         ]},
        {"start": 18.57, "end": 24.31, "img": "colors", "chip": "3 MÀU: XÁM SÁNG · XÁM · XÁM ĐEN", "chip_bg": (224, 232, 248, 255),
         "balls": [
             {"pose": "c2_messy_amazed", "x0": 270, "x1": 285, "y0": 1240, "y1": 1225, "scale": 0.78},
             {"pose": "c2_clean_colors", "x0": 730, "x1": 725, "y0": 1205, "y1": 1205, "scale": 0.92, "phase": 1.6},
         ]},
        {"start": 24.31, "end": 26.94, "img": "hero", "chip": "CHỐT ĐƠN LIỀN!", "chip_bg": (255, 198, 66, 255),
         "balls": [
             {"pose": "c2_messy_amazed", "x0": 285, "x1": 340, "y0": 1225, "y1": 1195, "scale": 0.92},
             {"pose": "c2_clean_colors", "x0": 725, "x1": 770, "y0": 1205, "y1": 1235, "scale": 0.78, "phase": 1.6},
         ]},
        {"start": 26.94, "end": 29.21, "img": "hero", "chip": "CHỌN SIZE CHUẨN NGAY", "chip_bg": (255, 118, 48, 255), "cta": True,
         "balls": [
             {"pose": "c2_messy_amazed", "x0": 340, "x1": 300, "y0": 1195, "y1": 1230, "scale": 0.78},
             {"pose": "c2_clean_smug", "x0": 770, "x1": 740, "y0": 1235, "y1": 1205, "scale": 0.90, "phase": 1.6},
         ]},
    ]
    v2_subs = [
        {"start": 0.00, "end": 3.08, "speaker": "GÓC BÀN CŨ", "speaker_color": (222, 182, 146, 255), "text": "Bàn làm việc của tui vừa lạnh tay vừa trượt chuột, dây nhợ rối nùi phát chán!"},
        {"start": 3.49, "end": 4.99, "speaker": "SETUP GỌN", "speaker_color": (122, 196, 255, 255), "text": "Vậy trải ngay tấm lót bàn nỉ DANYCASE này đi."},
        {"start": 5.62, "end": 8.17, "speaker": "GÓC BÀN CŨ", "speaker_color": (222, 182, 146, 255), "text": "Ủa nỉ có mỏng dính không đó?"},
        {"start": 8.67, "end": 12.53, "speaker": "SETUP GỌN", "speaker_color": (122, 196, 255, 255), "text": "Dày 3mm siêu mềm mịn nha, tì tay êm ru, dễ cuộn gọn nữa."},
        {"start": 12.83, "end": 14.54, "speaker": "GÓC BÀN CŨ", "speaker_color": (222, 182, 146, 255), "text": "Thế có bị chạy lung tung khi rê chuột không?"},
        {"start": 15.11, "end": 18.22, "speaker": "SETUP GỌN", "speaker_color": (122, 196, 255, 255), "text": "Lật dưới xem nè, nguyên dàn hạt chấm bi chống trượt bám chặt mặt bàn."},
        {"start": 18.57, "end": 23.90, "speaker": "SETUP GỌN", "speaker_color": (122, 196, 255, 255), "text": "Có 3 màu xám sáng, xám, với xám đen cho bạn chọn."},
        {"start": 24.31, "end": 26.53, "speaker": "GÓC BÀN CŨ", "speaker_color": (222, 182, 146, 255), "text": "Đẹp xỉu luôn, chốt ngay một tấm!"},
        {"start": 26.94, "end": 29.21, "speaker": "SETUP GỌN", "speaker_color": (122, 196, 255, 255), "text": "Bấm giỏ hàng bên dưới để chọn size chuẩn cho bàn bạn nhé."},
    ]
    v2_sfx = [
        ("CHR_01_huh_pop.wav", 0.20, 0.30),
        ("MAP_12_whoosh.wav", 3.45, 0.30),
        ("MAP_14_pop.wav", 8.62, 0.28),
        ("MAP_12_whoosh.wav", 15.05, 0.30),
        ("MAP_14_pop.wav", 18.52, 0.28),
        ("MAP_18_ding.wav", 24.28, 0.35),
        ("MAP_18_ding.wav", 26.90, 0.30),
    ]

    with open(os.path.join(OUT_DIR, "timing_V1.json"), "w", encoding="utf-8") as f:
        json.dump({"duration": v1_dur, "scenes": v1_scenes, "subs": v1_subs, "sfx": v1_sfx}, f, ensure_ascii=False, indent=2)
    with open(os.path.join(OUT_DIR, "timing_V2.json"), "w", encoding="utf-8") as f:
        json.dump({"duration": v2_dur, "scenes": v2_scenes, "subs": v2_subs, "sfx": v2_sfx}, f, ensure_ascii=False, indent=2)

    render_video("V1", v1_dur, os.path.join(IMG_DIR, "Danycase_V1_VO.wav"), v1_scenes, v1_subs, v1_sfx, ball_cache, product_cache, bg_base, mode="v1")
    render_video("V2", v2_dur, os.path.join(IMG_DIR, "Danycase_V2_VO.wav"), v2_scenes, v2_subs, v2_sfx, ball_cache, product_cache, bg_base, mode="v2")

if __name__ == "__main__":
    main()
