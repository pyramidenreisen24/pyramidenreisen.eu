#!/usr/bin/env python3
"""Prueft eine gebaute polnische Seite: deutsche Reste, Pflichtbloecke, JSON-LD."""
import json, re, sys

f, de = sys.argv[1], sys.argv[2]
s = open(f, encoding='utf-8').read()
txt = re.sub(r'<(script|style)\b.*?</\1>', '', s, flags=re.S)
txt = re.sub(r'<[^>]+>', ' ', txt)
txt = re.sub(r'\s+', ' ', txt)
DE = ("der ", "die ", "das ", "und ", "mit ", "für ", "Sie ", "Ihnen", "inklusive", "Abholung",
      "Zahlung", "Preis", "Stunde", "Kinder", "Insel", "Boot", "Strand", "Frage", "Antwort",
      "nicht", "auch", "wird", "können", "wir ", "unser", "Ihre ", "kostenlos", "Stornierung")
reste = [w for w in DE if w in txt]
print("deutsche Reste:", reste)
print("hreflang:", sorted(set(re.findall(r'hreflang="([a-z-]+)"', s))))
print("canonical:", re.findall(r'<link rel="canonical" href="([^"]+)"', s))
print("noindex:", 'noindex' in s)
print("langbar:", 'tr-langbar' in s, "| Instagram:", 'tr-social-instagram' in s, "| Footer-Alt:", 'tr-langs' in s)
print("wa:", set(re.findall(r'wa\.me/(\d+)', s)))
bad = 0
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
    try: json.loads(m.group(1))
    except Exception as e: bad += 1; print("  JSON-LD kaputt:", e)
print("JSON-LD:", "ok" if not bad else f"{bad} kaputt")
print("preis data:", re.findall(r'data-preis="([^"]*)"', s)[:5])
print("groesse:", len(s))
