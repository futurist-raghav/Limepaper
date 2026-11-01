"""Generate a high-end 30-second commercial product showcase video (1080p, 30fps) for Limepaper featuring photorealistic AI demonstrations."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np

HERE = Path(__file__).parent
OUTPUT_VIDEO = HERE / "Limepaper_Product_Showcase_30s.mp4"

WIDTH, HEIGHT = 1920, 1080
FPS = 30
TOTAL_FRAMES = 30 * FPS  # 900 frames

# Fonts
FONT_PATH = "/System/Library/Fonts/Supplemental/Arial.ttf"
try:
    font_kicker = ImageFont.truetype(FONT_PATH, 24)
    font_title = ImageFont.truetype(FONT_PATH, 42)
    font_body = ImageFont.truetype(FONT_PATH, 26)
    font_badge = ImageFont.truetype(FONT_PATH, 20)
    font_header = ImageFont.truetype(FONT_PATH, 22)
except Exception:
    font_kicker = ImageFont.load_default()
    font_title = ImageFont.load_default()
    font_body = ImageFont.load_default()
    font_badge = ImageFont.load_default()
    font_header = ImageFont.load_default()

# Colors
C_BG_TOP = (250, 247, 242)
C_BG_BOT = (235, 228, 214)
C_INK = (44, 51, 59)
C_RUST = (181, 98, 58)
C_SLATE = (91, 100, 112)
C_CARD_BORDER = (216, 208, 192)
C_GREEN = (46, 125, 50)
C_GREEN_BG = (232, 245, 233)
C_RUST_BG = (253, 238, 233)

def create_gradient_bg():
    base = Image.new("RGB", (WIDTH, HEIGHT))
    draw = ImageDraw.Draw(base)
    for y in range(HEIGHT):
        r = int(C_BG_TOP[0] + (C_BG_BOT[0] - C_BG_TOP[0]) * (y / HEIGHT))
        g = int(C_BG_TOP[1] + (C_BG_BOT[1] - C_BG_TOP[1]) * (y / HEIGHT))
        b = int(C_BG_TOP[2] + (C_BG_BOT[2] - C_BG_TOP[2]) * (y / HEIGHT))
        draw.line([(0, y), (WIDTH, y)], fill=(r, g, b))
    return base

BASE_BG = create_gradient_bg()

# Load Images
IMG_WATERPROOF_AI = Image.open(HERE / "limepaper_waterproof_ai_demo.jpg").convert("RGB")
IMG_PACKAGING_AI = Image.open(HERE / "limepaper_packaging_ai_showcase.jpg").convert("RGB")
IMG_SHEET = Image.open(HERE.parent / "docs" / "images" / "skus" / "sheet-stock.png").convert("RGBA")
IMG_LABEL = Image.open(HERE.parent / "docs" / "images" / "skus" / "label-tag.png").convert("RGBA")

SCENES = [
    {
        "start": 0, "end": 180,
        "kicker": "MATERIAL SPECIFICATION • RAW MINERAL SUBSTRATE",
        "title": "300 GSM Tree-Free Stone Paper Substrate",
        "body": "≈80% Rajasthan Marble Slurry Waste (CaCO₃) + ≈18% Recyclable HDPE Resin.\n100% Water-Free Papermaking • Zero Trees • Zero Toxic Effluent.",
        "badges": [("TREE-FREE", C_GREEN, C_GREEN_BG), ("ZERO PROCESS WATER", C_GREEN, C_GREEN_BG), ("300 GSM MATTE", C_RUST, C_RUST_BG)],
        "mode": "sku", "img": IMG_SHEET
    },
    {
        "start": 180, "end": 360,
        "kicker": "AI-RENDERED PROTOTYPE TEST • HYDROPHOBIC SURFACE",
        "title": "100% Waterproof & Hydrophobic Barrier Demonstration",
        "body": "Water Poured in Continuous Flow: Zero Water Absorption, Zero Swelling, Zero Warping.\nHigh Tensile Mineral Strength Prevents Fiber Tearing and Transit Degradation.",
        "badges": [("100% WATERPROOF", C_RUST, C_RUST_BG), ("HYDROPHOBIC PEARLS", C_RUST, C_RUST_BG), ("RECYCLABLE HDPE", C_GREEN, C_GREEN_BG)],
        "mode": "hero_banner", "img": IMG_WATERPROOF_AI
    },
    {
        "start": 360, "end": 540,
        "kicker": "AI-RENDERED PACKAGING SUITE • CONVERTED PRODUCTS",
        "title": "Custom Embossed Rigid Boxes, Bags & Courier Mailers",
        "body": "Precision Folding Cartons for Luxury FMCG, Cosmetics & Electronics Packaging.\nWaterproof Courier Mailers with Tamper-Evident Self-Adhesive Seals.",
        "badges": [("PLASTIC ALTERNATIVE", C_GREEN, C_GREEN_BG), ("RIGID CARTON BOXES", C_RUST, C_RUST_BG), ("LUXURY CARRY BAGS", C_INK, C_BG_BOT)],
        "mode": "hero_banner", "img": IMG_PACKAGING_AI
    },
    {
        "start": 540, "end": 720,
        "kicker": "COMMERCIAL PRINTING & CONVERSION SPECS",
        "title": "High Fold Endurance & Precision Machine Creasing",
        "body": "Tested with Offset, UV, Screen and Flexographic Inks without Bleeding.\nSmooth Score-Lines Run Seamlessly on Automated Converting Lines.",
        "badges": [("OFFSET & UV READY", C_INK, C_BG_BOT), ("TEAR-RESISTANT", C_RUST, C_RUST_BG), ("SMOOTH MINERAL FINISH", C_GREEN, C_GREEN_BG)],
        "mode": "sku", "img": IMG_SHEET
    },
    {
        "start": 720, "end": 900,
        "kicker": "INDUSTRIAL LOGISTICS & FACTORY VISION",
        "title": "Packaging from Stone. Made for Earth.",
        "body": "Weatherproof Industrial Tags & Barcode Labels for Outdoor Logistics.\nEmpirical ₹1.5L Testing Directly Blueprints Rajasthan's First Stone-Paper Plant.",
        "badges": [("KISHANGARH, RAJASTHAN", C_RUST, C_RUST_BG), ("TEAM ID: KT-2450", C_GREEN, C_GREEN_BG), ("LIMEPAPER.IN", C_INK, C_BG_BOT)],
        "mode": "sku", "img": IMG_LABEL
    }
]

def render_frame(f_idx):
    frame = BASE_BG.copy()
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (255, 255, 255, 0))
    draw_ov = ImageDraw.Draw(overlay)

    # 1. Top Header Bar
    draw_ov.rounded_rectangle([60, 32, WIDTH - 60, 88], radius=12, fill=(255, 255, 255, 235), outline=C_CARD_BORDER, width=1)
    draw_ov.text((90, 44), "LIMEPAPER  •  PRODUCT SKU & PROPERTY SHOWCASE", fill=C_INK, font=font_header)
    draw_ov.text((WIDTH - 360, 44), "TEAM ID: KT-2450  |  IDEATHON", fill=C_RUST, font=font_header)

    # Progress bar at very top
    prog_w = int((f_idx / TOTAL_FRAMES) * (WIDTH - 120))
    draw_ov.rounded_rectangle([60, 98, 60 + prog_w, 102], radius=2, fill=C_RUST)

    # Find current scene
    cur_sc = SCENES[-1]
    for sc in SCENES:
        if sc["start"] <= f_idx < sc["end"]:
            cur_sc = sc
            break

    sc_dur = cur_sc["end"] - cur_sc["start"]
    sc_prog = (f_idx - cur_sc["start"]) / sc_dur

    fade_len = 12
    local_f = f_idx - cur_sc["start"]
    if local_f < fade_len:
        alpha = local_f / fade_len
    elif local_f > sc_dur - fade_len:
        alpha = (sc_dur - local_f) / fade_len
    else:
        alpha = 1.0

    zoom = 1.0 + 0.035 * sc_prog

    # 2. Render Visual Content
    center_y = 415
    if cur_sc["mode"] == "hero_banner":
        # Full width rounded hero banner for the AI generated photorealistic image
        hero_im = cur_sc["img"]
        box_w = 1800
        box_h = 580
        
        # Calculate crop with zoom
        crop_w = int(hero_im.width / zoom)
        crop_h = int(crop_w * (box_h / box_w))
        crop_x = (hero_im.width - crop_w) // 2
        crop_y = (hero_im.height - crop_h) // 2
        
        cropped = hero_im.crop((crop_x, crop_y, crop_x + crop_w, crop_y + crop_h))
        hero_res = cropped.resize((box_w, box_h), Image.Resampling.LANCZOS)
        
        # Rounded mask for hero banner
        mask = Image.new("L", (box_w, box_h), 0)
        draw_mask = ImageDraw.Draw(mask)
        draw_mask.rounded_rectangle([0, 0, box_w, box_h], radius=16, fill=int(255 * alpha))
        
        # Shadow underneath
        draw_ov.rounded_rectangle([58, 120, 60 + box_w + 2, 122 + box_h + 2], radius=18, fill=(0, 0, 0, int(25 * alpha)))
        overlay.paste(hero_res, (60, 122), mask)

    elif cur_sc["mode"] == "sku" and cur_sc["img"]:
        im = cur_sc["img"]
        target_w = int(580 * zoom)
        aspect = im.height / im.width
        target_h = int(target_w * aspect)
        im_resized = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
        
        # Shadow
        draw_ov.ellipse([WIDTH//2 - 250, center_y + target_h//2 - 20, WIDTH//2 + 250, center_y + target_h//2 + 30], fill=(0, 0, 0, int(35 * alpha)))
        
        px = (WIDTH - target_w) // 2
        py = center_y - target_h // 2
        if alpha < 1.0:
            im_fade = im_resized.copy()
            im_fade.putalpha(Image.eval(im_fade.split()[3], lambda v: int(v * alpha)))
            overlay.paste(im_fade, (px, py), im_fade)
        else:
            overlay.paste(im_resized, (px, py), im_resized)

    # 3. Lower Third Information Card
    card_top = 740
    card_bot = 1010
    draw_ov.rounded_rectangle([60, card_top, WIDTH - 60, card_bot], radius=16, fill=(255, 255, 255, int(246 * alpha)), outline=C_CARD_BORDER, width=1)
    
    # Left accent bar
    draw_ov.rounded_rectangle([60, card_top, 74, card_bot], radius=6, fill=C_RUST)

    # Kicker
    draw_ov.text((100, card_top + 22), cur_sc["kicker"], fill=C_RUST, font=font_kicker)
    
    # Title
    draw_ov.text((100, card_top + 58), cur_sc["title"], fill=C_INK, font=font_title)

    # Body
    b_lines = cur_sc["body"].split("\n")
    draw_ov.text((100, card_top + 120), b_lines[0], fill=C_INK, font=font_body)
    if len(b_lines) > 1:
        draw_ov.text((100, card_top + 160), b_lines[1], fill=C_SLATE, font=font_body)

    # Badges on right side
    bx = WIDTH - 100
    for txt, text_col, bg_col in reversed(cur_sc["badges"]):
        badge_w = len(txt) * 12 + 28
        bx -= badge_w
        draw_ov.rounded_rectangle([bx, card_top + 26, bx + badge_w, card_top + 64], radius=19, fill=bg_col, outline=C_CARD_BORDER, width=1)
        draw_ov.text((bx + 14, card_top + 34), txt, fill=text_col, font=font_badge)
        bx -= 16

    # Composite overlay onto base frame
    final_frame = Image.alpha_composite(frame.convert("RGBA"), overlay).convert("RGB")
    return np.array(final_frame)

print(f"Generating enhanced commercial video: {WIDTH}x{HEIGHT}, {FPS}fps, {TOTAL_FRAMES} frames (~30s)...")

ffmpeg_cmd = [
    "/opt/homebrew/bin/ffmpeg",
    "-y",
    "-f", "rawvideo",
    "-vcodec", "rawvideo",
    "-s", f"{WIDTH}x{HEIGHT}",
    "-pix_fmt", "rgb24",
    "-r", str(FPS),
    "-i", "-",
    "-c:v", "libx264",
    "-pix_fmt", "yuv420p",
    "-preset", "fast",
    "-crf", "18",
    str(OUTPUT_VIDEO)
]

proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)

for f in range(TOTAL_FRAMES):
    frame_bytes = render_frame(f).tobytes()
    proc.stdin.write(frame_bytes)
    if (f + 1) % 150 == 0:
        print(f"Rendered {f + 1}/{TOTAL_FRAMES} frames ({int((f+1)/FPS)}s / 30s)...")

proc.stdin.close()
proc.wait()
print(f"Successfully generated enhanced commercial video at: {OUTPUT_VIDEO}")
