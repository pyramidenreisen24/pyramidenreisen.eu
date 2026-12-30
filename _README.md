# Pyramiden Reisen EU

Lizenzierter ägyptischer Reiseveranstalter in Hurghada (Lizenz Nr. 2466 des ägyptischen Ministeriums für Tourismus). Wir organisieren Tagesausflüge und mehrtägige Reisen in Hurghada und Marsa Alam für deutschsprachige Gäste aus Deutschland, Österreich, der Schweiz und dem übrigen Europa.

Website: https://pyramidenreisen.eu

## Was wir anbieten

- Tagesausflüge: Inseln und Bootstouren, Schnorcheln und Tauchen, Wüstensafaris, Kultur in Luxor und Kairo
- Mehrtägige Reisen und Nilkreuzfahrten
- Private Touren und Gruppentouren
- Abholung am Hotel in Hurghada, Makadi Bay, Sahl Hasheesh, El Gouna, Soma Bay, Safaga, El Quseir und Marsa Alam

## Wie wir arbeiten

- Keine Anzahlung: bezahlt wird vor Ort nach der Tour.
- Die Preise stehen auf der jeweiligen Tour-Seite und werden mit der Anfrage bestätigt.
- Die Anfrage läuft über WhatsApp oder E-Mail; gebucht wird nichts automatisch.
- Stornierung: mehr als 48 Stunden vor der Abholung kostenlos, 48 bis 24 Stunden vorher 50 % des Tourpreises, weniger als 24 Stunden vorher 100 %.

## Aufbau des Repositories

- Statische Seiten, eine Sprache pro Seite, jede Sprachfassung als eigene Datei; verbunden über Canonical und hreflang.
- `brand.css` und die Seiten unter `assets/` liefern Layout, Navigation und die Buchungsanfrage.
- `_build/luxor_niveau.py` ordnet den Kopf der Tourseiten (Ablauf hinter das Kopfbild, Preiszeile in die Preiskarte, CTA vor die Galerie); Probelauf ohne `--apply`, idempotent.
- Als letzter Schritt nach diesen Generatoren läuft `_build/bildnachweise_entfernen.py --apply`: es entfernt die Herkunftszeilen unter Bildern („Fotos von Gästen“, figcaption-Präfixe). Ohne `--apply` ist es ein Probelauf.
- `_build/` enthält die Generatoren: `sitemap.py` (Sitemap-Index mit einer Datei je Sprache), `reiseplaner.py` (Reiseplaner), `saison2027.py` (Saison-Seite), `qualifier.py` (die beiden Listen-Seiten), `ziele.py` und `kategorien.py` (Zählungen auf der Startseite und den Kategorie-Seiten).
- `_internal/` enthält Prüfskripte, darunter `seo/family_discount_all.py`.
- `.github/scripts/check_sitemap.py` prüft die Sitemap vor jedem Push: sie darf ein `urlset` oder ein `sitemapindex` sein, muss vollständig schließen und darf keine doppelten oder fehlenden `loc` enthalten.
