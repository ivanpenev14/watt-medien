#!/bin/bash
# pruef_shorts.sh: Lieferungscheck (mit Hörprüfung), Dekodieren, Lautheit für alle sechs Short-Fassungen
S=/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad
cd $S/kanal
for f in video21/shorts/short21-*.mp4; do
  echo "=== $f"
  python3 werkzeuge/lieferungscheck.py $f --kurz 2>&1 | grep -v "^OK" | tail -14
  echo "Lieferungscheck Exit ${PIPESTATUS[0]}"
  ffmpeg -v error -i $f -f null - 2>&1 | tail -2; echo "Dekodieren Exit $?"
  ffmpeg -hide_banner -nostats -i $f -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+I:|Peak:" | tail -2 | tr '\n' ' '; echo
  ls -la $f | awk '{print $5}'; md5sum $f | cut -c1-32
done
echo FERTIG
