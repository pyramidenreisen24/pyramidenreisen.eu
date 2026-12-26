from PIL import Image, ImageDraw, ImageFont

def mark(size, bg='white'):
    im = Image.new('RGB', (size, size), bg)
    d = ImageDraw.Draw(im)
    r = size * 0.36
    cx = cy = size / 2
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(30, 136, 199))
    d.ellipse([cx - r * 0.9, cy - r * 0.9, cx - r * 0.1, cy - r * 0.1], fill=(63, 179, 232))
    w = max(1, int(size * 0.045))
    d.ellipse([cx - r * 0.5, cy - r, cx + r * 0.5, cy + r], outline=(255, 255, 255), width=w)
    d.ellipse([cx - r, cy - r * 0.5, cx + r, cy + r * 0.5], outline=(255, 255, 255), width=w)
    d.arc([cx - r * 1.2, cy - r * 1.2, cx + r * 1.2, cy + r * 1.2], 140, 250,
          fill=(247, 148, 30), width=max(2, int(size * 0.075)))
    return im

for s, name in [(16, 'favicon-16.png'), (32, 'favicon-32.png'), (48, 'favicon-48.png'),
                (96, 'favicon-96.png'), (192, 'favicon-192.png'), (180, 'apple-touch-icon.png')]:
    mark(s).save('icons/' + name)
mark(64).save('favicon.ico', sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])

og = Image.new('RGB', (1200, 630), 'white')
og.paste(mark(280), (70, 175))
d = ImageDraw.Draw(og)
f1 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 62)
f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 30)
d.text((400, 250), 'Pyramiden Reisen EU', font=f1, fill=(11, 58, 90))
d.text((402, 340), 'Hurghada und Marsa Alam', font=f2, fill=(30, 136, 199))
d.text((402, 385), 'Deutschsprachige Betreuung. Ohne Anzahlung.', font=f2, fill=(70, 100, 125))
og.save('images/brand/og-card.png', optimize=True)
print('neu geschrieben')
