import math
from PIL import Image, ImageDraw, ImageFont

# Canvas setup
size = 800
img = Image.new("RGBA", (size, size), (255, 255, 255, 0))
draw = ImageDraw.Draw(img)

cx, cy = size // 2, size // 2
r_outer = 380
r_white = 345
r_inner = 250

# Outer olive green ring
draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], fill=(110, 127, 24, 255))

# White ring
draw.ellipse([cx - r_white, cy - r_white, cx + r_white, cy + r_white], fill=(255, 255, 255, 255))

# Inner light sage circle
draw.ellipse([cx - r_inner, cy - r_inner, cx + r_inner, cy + r_inner], fill=(219, 228, 198, 255))

# Try loading a serif font
try:
    font_top = ImageFont.truetype("/System/Library/Fonts/Times.ttc", 44)
    font_bottom = ImageFont.truetype("/System/Library/Fonts/Times.ttc", 32)
except Exception:
    font_top = font_bottom = ImageFont.load_default()

# Function to draw curved text
def draw_curved_text(text, radius, start_angle, end_angle, font, fill=(40, 40, 40, 255), is_top=True):
    n = len(text)
    angle_step = (end_angle - start_angle) / max(n - 1, 1)
    for i, char in enumerate(text):
        angle = start_angle + i * angle_step
        rad = math.radians(angle)
        
        # Position on circle
        x = cx + radius * math.cos(rad)
        y = cy + radius * math.sin(rad)
        
        # Render single character to temporary image
        char_img = Image.new("RGBA", (100, 100), (0, 0, 0, 0))
        char_draw = ImageDraw.Draw(char_img)
        char_draw.text((30, 30), char, font=font, fill=fill)
        
        # Rotation angle
        rot = angle + (90 if is_top else -90)
        rotated_char = char_img.rotate(-rot, expand=True, resample=Image.BICUBIC)
        
        # Paste centered
        w, h = rotated_char.size
        img.paste(rotated_char, (int(x - w / 2), int(y - h / 2)), rotated_char)

# Draw Top Text: MORINGA HOUSE
draw_curved_text("MORINGA HOUSE", (r_white + r_inner) / 2, -140, -40, font_top, is_top=True)

# Draw Bottom Text: BE HEALTHY, CHOOSE MORINGA
draw_curved_text("BE HEALTHY, CHOOSE MORINGA", (r_white + r_inner) / 2, 140, 40, font_bottom, is_top=False)

# Center Graphic: Bowl, Leaf, Drumsticks
# 1. Bowl (Terracotta)
bowl_x, bowl_y = cx - 70, cy + 10
draw.ellipse([bowl_x - 80, bowl_y - 30, bowl_x + 80, bowl_y + 40], fill=(184, 95, 63, 255))
draw.ellipse([bowl_x - 75, bowl_y - 35, bowl_x + 75, bowl_y + 15], fill=(140, 60, 32, 255))
# Green powder in bowl
draw.ellipse([bowl_x - 70, bowl_y - 30, bowl_x + 70, bowl_y + 10], fill=(93, 179, 40, 255))
draw.chord([bowl_x - 65, bowl_y - 45, bowl_x + 65, bowl_y + 10], 0, 180, fill=(113, 205, 52, 255))

# 2. Leaf Sprig (Top Right of Center)
leaf_center_x, leaf_center_y = cx + 50, cy - 60
for offset_x, offset_y, rx, ry in [
    (0, 0, 20, 28), (30, -20, 18, 25), (-25, 20, 18, 25), 
    (20, -40, 16, 22), (-15, -10, 16, 22), (40, -60, 14, 20)
]:
    draw.ellipse([
        leaf_center_x + offset_x - rx, leaf_center_y + offset_y - ry,
        leaf_center_x + offset_x + rx, leaf_center_y + offset_y + ry
    ], fill=(78, 171, 30, 255))

# 3. Three Drumsticks (Bottom Right of Center)
for i, y_off in enumerate([20, 50, 80]):
    px, py = cx + 10, cy + y_off
    # Pod bar
    draw.rounded_rectangle([px, py, px + 160, py + 24], radius=12, fill=(104, 170, 37, 255))
    # Cut end circle
    draw.ellipse([px - 8, py, px + 16, py + 24], fill=(225, 240, 196, 255), outline=(104, 170, 37, 255), width=2)
    draw.ellipse([px + 1, py + 9, px + 7, py + 15], fill=(116, 176, 50, 255))

# Save image as PNG
img.save("/Users/shreyasat/.gemini/antigravity/scratch/moringa-growth-hub/logo.png")
print("logo.png successfully generated!")
