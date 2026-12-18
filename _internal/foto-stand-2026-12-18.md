# Foto-Stand 18.12.2026 (Übergabe)

Interne Notiz. Nicht veröffentlichen.

## Wo die Bilder herkommen

`_internal/bildquellen-zuordnung.md` ist das Register: pro Bild eine Zeile mit Quelle, Lizenz und Hinweis. Abschnitte: Wikimedia Commons, Luxreisen (Erlaubnis des Inhabers liegt vor), Eigene Aufnahme (Fotos der Inhaberin), Eigenes YouTube-Video, OFFEN – Herkunft nicht belegt.

`_internal/provenienz-audit-2026-12-17.md` ist die ältere Bestandsaufnahme dazu.

## Stand

- 399 Seiten, 220 Titelflächen.
- 149 Titelflächen aus belegten Quellen, 68 aus Dateien im Abschnitt OFFEN, 2 aus Dateien, die im Register ganz fehlen.
- 73 Dateien stehen insgesamt unter OFFEN.

Am 18.12.2026 nachgetragen: 16 Dateien im Abschnitt OFFEN waren Ausschnitte oder Kopien bereits belegter
Commons-Fotos. Sie stehen jetzt im Abschnitt „Ausschnitte und Kopien belegter Originale“ und erben die
Lizenz des Originals; 13 Titelflächen sind dadurch belegt. Grundlage: `_internal/foto-abgleich.py`
(Bildvergleich, Korrelation >= 0,927 auf dem überlappenden Bereich, jedes Paar am Kontaktabzug gesichtet).
Der Abgleich hat außerdem gezeigt: `images/ozirea-island-hurghada/ozirea-hero.jpg` ist ein Ausschnitt von
`ozirea-island-hurghada.jpg` aus dem Luxreisen-Abschnitt, also kein eigenes Foto. Bleibt vorerst in OFFEN.

Ebenfalls am 18.12.2026: `images/quad-makadi-bay/quad-makadi-bay-gruppe-1200.jpg` stand in keiner Zeile des
Registers, obwohl der 2,5:1-Ausschnitt davon seit 17.12. als eigenes Foto der Inhaberin eingetragen ist.
Die Originaldatei ist jetzt im Abschnitt Eigene Aufnahme nachgetragen (Bildvergleich 0,990), damit sind
fünf Titelflächen belegt. Es fehlen noch zwei Dateien ohne Registerzeile: `katamaran-el-gouna/hero.webp`
(das jpg dazu steht unter OFFEN) und `privater-schnorchelausflug-speedboat/hero.jpg` (keine Geschwisterdatei).

- Alle Seiten: keine fehlende Bilddatei, keine Titelfläche ohne alt-Text, kein doppeltes og:image, keine deutschen alt-Texte auf fremdsprachigen Seiten.

Prüfen mit:

```
python3 _internal/foto-check.py
```

## Regeln, die gelten

1. Eigene Fotos der Inhaberin zuerst, dann freie Lizenzen (Wikimedia, Unsplash, Pexels), Lizenz immer auf der Dateiseite selbst geprüft.
2. Nie ein Foto von einer Konkurrenzseite und nie von einem fremden Konto. Auf Facebook und Instagram wird derzeit gar nicht zugegriffen: die Inhaberin hat beide am 17.12.2026 um 23:57 gesperrt, auch lesend.
3. Ein Foto muss den Ort und die Aktivität der Seite wirklich zeigen. Lieber die Fläche leer lassen und die Lücke melden, als etwas Passendes vorzutäuschen.
4. Ein Ausflug ist eine Seite über alle Sprachen. Änderungen an den Zwillingen im selben Commit.
5. Keine neue Verwendung für eine Datei aus OFFEN, solange die Herkunft nicht geklärt ist.

## Offen

1. **89 Dateien unter OFFEN.** Die Inhaberin wurde gefragt, ob die Fotos von ihr sind. Ihre Antwort entscheidet: ihre Fotos werden im Register als eigene Aufnahme mit Datum eingetragen, fremde werden in einem Commit von allen Seiten entfernt, Homepage-Share-Bild eingeschlossen, und die entstehenden Lücken werden gemeldet.
2. **Marsa-Alam-Seiten ohne Foto.** Mehrere Tagesausflüge und die mehrtägigen Touren haben keine Titelfläche, weil es kein Foto gibt, das den Ort zeigt. Warten auf Fotos der Inhaberin.
3. **Dolphin House** braucht ein Delfin-Foto von ihr. Kein Schildkröten- und kein Leihfoto. Die Nahaufnahme einer Schildkröte liegt ungenutzt unter `images/marsa-alam-eigene-fotos/`.
4. **Private-Boot-Seiten.** Die Gruppenboot-Fotos mit Passagieren wurden bewusst entfernt. Solange keine eigenen Bootsfotos vorliegen, bleibt die Fläche leer.
5. **Katamaran El Gouna** hat kein Katamaran-Foto; die Seite zeigt die Lagune von El Gouna.

## Belegt und im Einsatz

- Titelfläche des Marsa-Alam-Hubs (de + ro): eigenes Foto der Inhaberin, zwei Schildkröten, von ihr am 17.12.2026 direkt geschickt. Ausschnitt 2,5:1.
- White Island: fünf Dateien, von der Inhaberin am 17.12.2026 schriftlich als ihre bestätigt (Chat-Referenz `chatevent-01MA2QZ7BE0000000000000000`).
- Mahmya, Quad Makadi Bay, Umm ad-Dalfa: eigene Fotos aus ihren Collagen.
- Nilkreuzfahrt, Pyramiden, Karnak, Klöster, Ballon, Dugong, El Gouna, Sakkara: freie Lizenzen, im Register einzeln belegt.

## Veröffentlichen

GitHub Pages baut nach einem Push in ein bis zwei Minuten. Immer vorher `git fetch` und `git rebase`, andere Agenten pushen laufend.

```
# 1. temporären Deploy Key anlegen (GitHub → Settings → Deploy keys → Add deploy key,
#    Titel "instinct photos", Key unten, "Allow write access" an)
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIJAaLPRjkVXp9tg8UM7t5SknWOUkafy2vCNXx/uWp13x instinct photos 2026-12-17

# 2. pushen
export GIT_SSH_COMMAND="ssh -i $HOME/.ssh/id_photos -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"
git fetch -q git@github.com:pyramidenreisen24/pyramidenreisen.eu.git main && git rebase -q FETCH_HEAD
git push -q git@github.com:pyramidenreisen24/pyramidenreisen.eu.git HEAD:refs/heads/main

# 3. Key sofort wieder löschen und prüfen, dass er weg ist.
#    Die Anzahl der Keys schwankt, weil andere Agenten ihre eigenen anlegen und löschen:
#    nach Namen prüfen, nicht nach Anzahl. Fremde Keys nicht anfassen.
```
