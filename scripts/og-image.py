"""Génère public/og-image.png (1200x630) pour les cartes de partage social."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG = (2, 6, 23)
CARD = (15, 23, 42)

img = Image.new("RGB", (W, H), BG)
draw = ImageDraw.Draw(img)

# Grille de points discrète
for x in range(0, W, 40):
    for y in range(0, H, 40):
        draw.ellipse([x, y, x + 2, y + 2], fill=(30, 41, 59))

# Dégradé indigo -> violet -> cyan
stops = [(0.0, (99, 102, 241)), (0.55, (168, 85, 247)), (1.0, (34, 211, 238))]


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient_rect(box):
    x0, y0, x1, y1 = box
    for x in range(x0, x1):
        t = (x - x0) / max(1, x1 - x0 - 1)
        for i in range(len(stops) - 1):
            if stops[i][0] <= t <= stops[i + 1][0]:
                local = (t - stops[i][0]) / (stops[i + 1][0] - stops[i][0])
                color = lerp(stops[i][1], stops[i + 1][1], local)
                break
        draw.line([(x, y0), (x, y1)], fill=color)


FONT_DIR = "C:/Windows/Fonts"
font_bold = ImageFont.truetype(f"{FONT_DIR}/segoeuib.ttf", 72)
font_title = ImageFont.truetype(f"{FONT_DIR}/segoeuib.ttf", 54)
font_sub = ImageFont.truetype(f"{FONT_DIR}/segoeui.ttf", 34)
font_mono = ImageFont.truetype(f"{FONT_DIR}/consola.ttf", 26)

# Carte centrale
margin = 60
draw.rounded_rectangle(
    [margin, margin, W - margin, H - margin], radius=28, fill=CARD,
    outline=(51, 65, 85), width=2,
)

# Barre de dégradé en haut de la carte
gradient_rect([margin + 40, margin + 46, W - margin - 40, margin + 52])

X = margin + 60
y = margin + 110

draw.text((X, y), "THOMAS THOUVENIN", font=font_bold, fill=(226, 232, 240))
y += 92
draw.text((X, y), "Data Science & Ingénierie IA", font=font_title, fill=(148, 163, 184))
y += 78

# Ligne dégradée sous le titre
gradient_rect([X, y, X + 520, y + 6])
y += 40

lines = [
    "Agents LLM · MLOps · NLP — projets en production,",
    "résultats mesurés, démos live.",
]
for line in lines:
    draw.text((X, y), line, font=font_sub, fill=(203, 213, 225))
    y += 44

draw.text((X, H - margin - 70), "mrsaltyx.github.io", font=font_mono, fill=(34, 211, 238))

img.save("public/og-image.png", optimize=True)
print("ok ->", img.size)
