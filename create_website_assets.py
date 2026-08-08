import os
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

scratch_dir = "/Users/shreyasat/.gemini/antigravity/scratch/moringa-growth-hub"

# Helper to draw rounded rectangle with gradient/fill
def create_hero_banner():
    w, h = 1200, 700
    img = Image.new("RGB", (w, h), (18, 48, 35))
    draw = ImageDraw.Draw(img)

    # Background gradient effect
    for y in range(h):
        r = int(18 + (y / h) * 15)
        g = int(48 + (y / h) * 35)
        b = int(35 + (y / h) * 20)
        draw.line([(0, y), (w, y)], fill=(r, g, b))

    # Soft glowing radial spots
    for rad in range(300, 0, -5):
        alpha = int(25 * (1 - rad / 300))
        draw.ellipse([900 - rad, 100 - rad, 900 + rad, 100 + rad], fill=(212, 175, 55, alpha))

    # Ceramic Bowl with Moringa Powder (Center Right)
    bx, by = 800, 480
    draw.ellipse([bx - 180, by - 60, bx + 180, by + 80], fill=(160, 82, 45))
    draw.ellipse([bx - 170, by - 70, bx + 170, by + 30], fill=(115, 50, 25))
    # Green Powder
    draw.ellipse([bx - 160, by - 65, bx + 160, by + 20], fill=(77, 158, 27))
    draw.ellipse([bx - 100, by - 85, bx + 100, by - 10], fill=(104, 195, 45))

    # Premium Pouch Packaging Mockup (Center Left-ish)
    px, py = 450, 220
    pw, ph = 260, 380
    # Pouch shadow
    draw.rounded_rectangle([px - 10, py + 10, px + pw + 10, py + ph + 10], radius=20, fill=(10, 25, 18))
    # Pouch body
    draw.rounded_rectangle([px, py, px + pw, py + ph], radius=16, fill=(15, 40, 28), outline=(212, 175, 55), width=3)
    # Gold header seal band
    draw.rectangle([px, py + 30, px + pw, py + 70], fill=(212, 175, 55))
    
    try:
        font_large = ImageFont.truetype("/System/Library/Fonts/Times.ttc", 36)
        font_med = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 22)
        font_small = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
    except Exception:
        font_large = font_med = font_small = ImageFont.load_default()

    draw.text((px + 30, py + 38), "MORINGA HOUSE", font=font_small, fill=(20, 20, 20))
    draw.text((px + 25, py + 110), "PURE ORGANIC", font=font_small, fill=(212, 175, 55))
    draw.text((px + 25, py + 140), "MORINGA", font=font_large, fill=(255, 255, 255))
    draw.text((px + 25, py + 185), "LEAF POWDER", font=font_large, fill=(110, 205, 50))
    draw.text((px + 25, py + 240), "100% Shade-Dried | 250g", font=font_small, fill=(200, 220, 190))
    draw.text((px + 25, py + 310), "🇮🇳 Superfood of India", font=font_small, fill=(212, 175, 55))

    # Fresh Moringa Sprigs
    for lx, ly, rot in [(250, 480, -20), (950, 300, 35), (1050, 420, -15)]:
        draw.ellipse([lx - 30, ly - 20, lx + 30, ly + 20], fill=(78, 171, 30))
        draw.ellipse([lx - 20, ly - 40, lx + 20, ly], fill=(104, 195, 45))

    img.save(os.path.join(scratch_dir, "hero.jpg"), quality=95)
    print("hero.jpg created successfully!")

def create_nursery_banner():
    w, h = 1200, 700
    img = Image.new("RGB", (w, h), (230, 238, 218))
    draw = ImageDraw.Draw(img)

    # Soft ambient greenhouse background
    for y in range(h):
        g = int(238 - (y / h) * 20)
        draw.line([(0, y), (w, y)], fill=(220, g, 205))

    # Terracotta Pot (Center)
    px, py = 600, 380
    draw.polygon([(px - 100, py + 220), (px + 100, py + 220), (px + 130, py), (px - 130, py)], fill=(195, 105, 65))
    draw.rounded_rectangle([px - 145, py - 30, px + 145, py + 10], radius=8, fill=(215, 120, 75))

    # Soil
    draw.ellipse([px - 120, py - 20, px + 120, py + 10], fill=(75, 45, 25))

    # Growing Moringa Stem & Leaves
    draw.line([(px, py - 10), (px, py - 280)], fill=(75, 140, 35), width=10)
    draw.line([(px, py - 120), (px - 120, py - 220)], fill=(75, 140, 35), width=6)
    draw.line([(px, py - 160), (px + 120, py - 260)], fill=(75, 140, 35), width=6)

    # Leaves Clusters
    leaf_positions = [
        (px, py - 290, 45, 30),
        (px - 130, py - 230, 35, 25),
        (px + 130, py - 270, 35, 25),
        (px - 80, py - 170, 30, 20),
        (px + 80, py - 210, 30, 20)
    ]
    for lx, ly, rx, ry in leaf_positions:
        draw.ellipse([lx - rx, ly - ry, lx + rx, ly + ry], fill=(104, 195, 45))
        draw.ellipse([lx - rx + 5, ly - ry + 5, lx + rx - 5, ly + ry - 5], fill=(78, 171, 30))

    # Foreground Drumsticks & Seeds
    draw.rounded_rectangle([150, 520, 420, 550], radius=15, fill=(104, 170, 37))
    draw.rounded_rectangle([180, 560, 450, 590], radius=15, fill=(84, 150, 27))
    
    # Wooden Seed Tag
    draw.rounded_rectangle([450, 480, 570, 540], radius=8, fill=(210, 170, 110), outline=(140, 95, 50), width=2)
    try:
        font_tag = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
    except Exception:
        font_tag = ImageFont.load_default()
    draw.text((460, 495), "PKM-1 SEEDS\n95% Germ.", font=font_tag, fill=(60, 40, 20))

    img.save(os.path.join(scratch_dir, "nursery.jpg"), quality=95)
    print("nursery.jpg created successfully!")

if __name__ == "__main__":
    create_hero_banner()
    create_nursery_banner()
