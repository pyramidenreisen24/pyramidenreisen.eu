import base64, io
from PIL import Image, ImageDraw, ImageFont

SRC = 'images/brand/tuennes-reisen.png'
im = Image.open(SRC).convert('RGBA')
# Bildmarke = Globus mit Flugzeug, ohne den alten Schriftzug
mark_img = im.crop((0, 0, 178, 211))
# weissen Rand wegschneiden, aber Flugzeug behalten
bbox = mark_img.getbbox()
mark_img = mark_img.crop(bbox)
mark_img.save('images/brand/logo-mark-tuennes.png')

buf = io.BytesIO()
mark_img.save(buf, format='PNG', optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode()

mw, mh = mark_img.size
# Lockup-Geometrie
H = 120.0
mark_h = 112.0
mark_w = mark_h * mw / mh
text_x = mark_w + 18
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {int(text_x+300)} {int(H)}" role="img" aria-label="Tünnes Reisen by Pyramiden Reisen">
<image x="0" y="4" width="{mark_w:.1f}" height="{mark_h:.1f}" href="data:image/png;base64,{b64}"/>
<text x="{text_x:.1f}" y="60" font-family="Arial,Helvetica,sans-serif" font-size="46" font-weight="700" letter-spacing="-1" fill="#0b3a5a">Tünnes Reisen</text>
<text x="{text_x+2:.1f}" y="96" font-family="Arial,Helvetica,sans-serif" font-size="24" font-weight="400" fill="#1e88c7">by Pyramiden Reisen</text>
</svg>
'''
open('images/brand/tuennes-reisen-lockup.svg', 'w', encoding='utf-8').write(svg)

# Favicons aus derselben Bildmarke
def fav(size):
    box = Image.new('RGBA', (size, size), (255, 255, 255, 255))
    w = int(size * 0.92)
    h = int(w * mh / mw)
    m = mark_img.resize((w, h), Image.LANCZOS)
    box.paste(m, ((size - w) // 2, (size - h) // 2), m)
    return box.convert('RGB')

for s, name in [(16, 'favicon-16.png'), (32, 'favicon-32.png'), (48, 'favicon-48.png'),
                (96, 'favicon-96.png'), (192, 'favicon-192.png'), (512, 'favicon-512.png'),
                (180, 'apple-touch-icon.png')]:
    fav(s).save('icons/' + name)
fav(64).save('favicon.ico', sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])

# OG-Karte
og = Image.new('RGB', (1200, 630), 'white')
d = ImageDraw.Draw(og)
big = mark_img.copy()
bw = 300
bh = int(bw * mh / mw)
big = big.resize((bw, bh), Image.LANCZOS)
og.paste(big, (80, (630 - bh) // 2 - 20), big)
f1 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 64)
f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 34)
d.text((430, 240), 'Tünnes Reisen', font=f1, fill=(11, 58, 90))
d.text((432, 325), 'by Pyramiden Reisen', font=f2, fill=(30, 136, 199))
d.text((432, 375), 'Hurghada und Marsa Alam', font=f2, fill=(70, 100, 125))
og.save('images/brand/og-card.png', optimize=True)
print('Lockup, Icons, OG neu. Marke:', mw, 'x', mh)
