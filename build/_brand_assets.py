import math
import os

from PIL import Image, ImageDraw, ImageFont

# ---------------- SVG-Lockup ----------------
SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 100" role="img" aria-label="Pyramiden Reisen EU">
<defs>
<linearGradient id="kugel" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#3fb3e8"/><stop offset="0.55" stop-color="#1e88c7"/><stop offset="1" stop-color="#0b5f9e"/>
</linearGradient>
<linearGradient id="orbit" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#ffb347"/><stop offset="1" stop-color="#f7941e"/>
</linearGradient>
</defs>
<circle cx="50" cy="50" r="40" fill="url(#kugel)"/>
<path d="M50 10c-14 10-14 70 0 80" fill="none" stroke="#ffffff" stroke-opacity="0.55" stroke-width="2.4"/>
<path d="M50 10c14 10 14 70 0 80" fill="none" stroke="#ffffff" stroke-opacity="0.35" stroke-width="2.4"/>
<path d="M10 50h80" fill="none" stroke="#ffffff" stroke-opacity="0.45" stroke-width="2.4"/>
<path d="M14 30c22 8 50 8 72 0" fill="none" stroke="#ffffff" stroke-opacity="0.3" stroke-width="2"/>
<path d="M14 70c22-8 50-8 72 0" fill="none" stroke="#ffffff" stroke-opacity="0.3" stroke-width="2"/>
<path d="M12 66c-8-16 2-38 20-48 14-8 32-8 46 0" fill="none" stroke="url(#orbit)" stroke-width="7" stroke-linecap="round"/>
<text x="106" y="60" font-family="Arial,Helvetica,sans-serif" font-size="34" font-weight="700" letter-spacing="-0.6" fill="#0b3a5a">Pyramiden Reisen <tspan fill="#1e88c7">EU</tspan></text>
</svg>
'''
open('images/brand/pyramiden-reisen-eu.svg', 'w', encoding='utf-8').write(SVG)
print('SVG geschrieben')

# ---------------- Favicon / Icons per PIL ----------------
def mark(size):
    im = Image.new('RGB', (size, size), 'white')
    d = ImageDraw.Draw(im)
    r = size * 0.40
    cx = cy = size / 2
    # Kugel
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(30, 136, 199))
    d.ellipse([cx - r, cy - r, cx + r * 0.1, cy + r * 0.2], fill=(63, 179, 232))
    # Meridiane
    d.arc([cx - r, cy - r, cx + r, cy + r], 250, 290, fill=(255, 255, 255), width=max(1, size // 32))
    d.arc([cx - r * 0.55, cy - r, cx + r * 0.55, cy + r], 0, 360, fill=(255, 255, 255), width=max(1, size // 40))
    d.line([cx - r, cy, cx + r, cy], fill=(255, 255, 255), width=max(1, size // 40))
    # Orbit
    d.arc([cx - r * 1.15, cy - r * 1.15, cx + r * 1.15, cy + r * 1.15], 150, 260, fill=(247, 148, 30), width=max(2, size // 18))
    return im

for s, name in [(16, 'favicon-16.png'), (32, 'favicon-32.png'), (48, 'favicon-48.png'),
                (96, 'favicon-96.png'), (192, 'favicon-192.png'), (180, 'apple-touch-icon.png')]:
    mark(s).save('icons/' + name)
mark(64).save('favicon.ico', sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
print('Icons geschrieben')

# ---------------- OG-Karte ----------------
og = Image.new('RGB', (1200, 630), 'white')
d = ImageDraw.Draw(og)
m = mark(300)
og.paste(m, (80, 165))
try:
    f1 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 78)
    f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 34)
except OSError:
    f1 = f2 = ImageFont.load_default()
d.text((430, 240), 'Pyramiden Reisen EU', font=f1, fill=(11, 58, 90))
d.text((432, 345), 'Hurghada und Marsa Alam', font=f2, fill=(30, 136, 199))
d.text((432, 395), 'Deutschsprachige Betreuung. Ohne Anzahlung.', font=f2, fill=(70, 100, 125))
og.save('images/brand/og-card.png', optimize=True)
print('OG-Karte geschrieben')
