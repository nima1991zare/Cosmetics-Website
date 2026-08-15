"""Generate fama.ico from the FAMA flower logo design (pink petals)."""
from PIL import Image, ImageDraw
import math

S = 1024  # supersampled canvas
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)

cx, cy = S / 2, S / 2

# Background circle (blush)
d.ellipse([16, 16, S - 16, S - 16], fill=(253, 242, 248, 255), outline=(251, 207, 232, 255), width=18)

def petal(angle_deg, rx, ry, dist, color):
    """Draw a petal (rotated ellipse) at angle around center."""
    a = math.radians(angle_deg)
    px = cx + dist * math.sin(a)
    py = cy - dist * math.cos(a)
    p = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    pd = ImageDraw.Draw(p)
    pd.ellipse([cx - rx, cy - ry - dist, cx + rx, cy + ry - dist], fill=color)
    p = p.rotate(-angle_deg, center=(cx, cy), resample=Image.BICUBIC)
    img.alpha_composite(p)

# 5 petals: top one deep pink, sides light pink, bottom two mid pink
petal(0,   130, 190, 205, (236, 72, 153, 255))    # top - primary pink
petal(72,  125, 175, 195, (249, 168, 212, 255))   # upper right - light
petal(144, 120, 165, 190, (219, 39, 119, 235))    # lower right - deep
petal(216, 120, 165, 190, (219, 39, 119, 235))    # lower left - deep
petal(288, 125, 175, 195, (249, 168, 212, 255))   # upper left - light

# Center
d.ellipse([cx - 78, cy - 78, cx + 78, cy + 78], fill=(131, 24, 67, 255))
d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=(253, 242, 248, 255))

img = img.resize((256, 256), Image.LANCZOS)
img.save(r"assets\img\fama.ico", sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
print("fama.ico created")
