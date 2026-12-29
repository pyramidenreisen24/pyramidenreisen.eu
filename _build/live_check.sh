#!/usr/bin/env bash
# Live-Prüfung aller hreflang-Ziele. Ausgabe: Statuscodes gezaehlt, jede
# Nicht-200-Adresse einzeln.
set -u
LISTE="${1:-/tmp/live_urls.txt}"
AUS="${2:-/tmp/live_status.txt}"

: > "$AUS"
cat "$LISTE" | xargs -P 12 -I{} sh -c '
  code=$(curl -s -o /dev/null -m 25 -w "%{http_code}" "{}")
  echo "$code {}" >> '"$AUS"'
'
echo "Adressen geprueft: $(wc -l < "$LISTE")"
echo "Antworten gesamt:  $(wc -l < "$AUS")"
echo "--- Verteilung:"
awk '{print $1}' "$AUS" | sort | uniq -c | sort -rn
echo "--- Nicht 200:"
awk '$1 != 200' "$AUS" | sort | head -40
echo "--- Anzahl nicht 200: $(awk '$1 != 200' "$AUS" | wc -l)"
