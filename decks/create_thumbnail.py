"""Create a high-impact 1920x1080 YouTube & Pitch Video Thumbnail for Limepaper."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
BG_IMAGE_PATH = Path("/Users/raghav/.gemini/antigravity-ide/brain/0b15ac86-f462-46a0-8393-6d963b9ca408/limepaper_pitch_thumbnail_1790286861716.jpg")
OUTPUT_PNG = HERE / "thumbnail.png"
OUTPUT_JPG = HERE / "thumbnail.jpg"

WIDTH, HEIGHT = 1920, 1080

# Load base image
im = Image.open(BG_IMAGE_PATH).convert("RGBA")
if im.size != (WIDTH, HEIGHT):
    im = im.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)

# Create typography overlay
overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
draw = ImageDraw.Draw(overlay)

# Add a subtle dark vignette / gradient on the left side to make typography pop
for x in range(950):
    alpha = int(180 * (1.0 - (x / 950) ** 1.5))
    draw.line([(x, 0), (x, HEIGHT)], fill=(15, 20, 25, alpha))

# Fonts
FONT_PATH = "/System/Library/Fonts/Supplemental/Arial.ttf"
try:
    font_badge = ImageFont.truetype(FONT_PATH, 28)
    font_big = ImageFont.truetype(FONT_PATH, 105)
    font_sub = ImageFont.truetype(FONT_PATH, 42)
    font_pill = ImageFont.truetype(FONT_PATH, 24)
except Exception:
    font_badge = ImageFont.load_default()
    font_big = ImageFont.load_default()
    font_sub = ImageFont.load_default()
    font_pill = ImageFont.load_default()

# Colors
C_WHITE = (255, 255, 255, 255)
C_GOLD = (245, 175, 45, 255)
C_GREEN = (74, 222, 128, 255)
C_SLATE_BG = (35, 42, 50, 230)
C_RUST = (225, 95, 50, 255)

# 1. Top Event Badge
bx, by = 100, 120
badge_text = "KAYA IDEATHON 2026 • TEAM ID: KT-2450"
draw.rounded_rectangle([bx, by, bx + 640, by + 56], radius=28, fill=(225, 95, 50, 240))
draw.text((bx + 26, by + 12), badge_text, fill=(255, 255, 255, 255), font=font_badge)

# 2. Main High-Impact Headline
tx, ty = 100, 220
draw.text((tx, ty), "PAPER", fill=C_WHITE, font=font_big)
draw.text((tx, ty + 115), "FROM STONE", fill=C_GOLD, font=font_big)

# 3. Subheading with green highlight
draw.text((tx, ty + 265), "100% Tree-Free • Zero Water", fill=C_WHITE, font=font_sub)
draw.text((tx, ty + 325), "Hydrophobic & Tear-Resistant", fill=C_GREEN, font=font_sub)

# 4. Feature Badges at bottom
pills = [
    ("80% MARBLE SLURRY", (40, 167, 69, 240)),
    ("100% WATERPROOF", (225, 95, 50, 240)),
    ("REPLACES PLASTIC", (59, 130, 246, 240)),
    ("LIMEPAPER.IN", (30, 41, 59, 240))
]

px, py = 100, 720
for text, col in pills:
    pill_w = len(text) * 16 + 40
    draw.rounded_rectangle([px, py, px + pill_w, py + 52], radius=12, fill=col)
    draw.text((px + 20, py + 12), text, fill=(255, 255, 255, 255), font=font_pill)
    px += pill_w + 16

# 5. Bottom Trust Label
draw.text((100, 810), "Transforming Rajasthan's Industrial Slurry Hazard into Sustainable Packaging", fill=(200, 205, 215, 220), font=font_pill)

# Final Composite
final_img = Image.alpha_composite(im, overlay).convert("RGB")
final_img.save(OUTPUT_PNG, "PNG")
final_img.save(OUTPUT_JPG, "JPEG", quality=95)

print(f"Successfully generated {OUTPUT_PNG} and {OUTPUT_JPG}")
