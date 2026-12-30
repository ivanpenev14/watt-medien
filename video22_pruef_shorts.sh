#!/bin/bash
# pruef_shorts.sh a|b: Lieferungscheck (mit Hörprüfung), Dekodieren, Lautheit, md5 für die drei Fassungen eines Shorts (Video 22)
S=/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad
cd $S/kanal
for f in video22/shorts/video22_short22-$1_*.mp4; do
  echo "=== $f"
  python3 werkzeuge/lieferungscheck.py $f --kurz > $S/v22/shorts_pruef/lc_$(basename $f .mp4).log 2>&1; e=$?
  grep -v "^OK" $S/v22/shorts_pruef/lc_$(basename $f .mp4).log | tail -14
  echo "Lieferungscheck Exit $e"
  ffmpeg -v error -i $f -f null - 2>&1 | tail -2; echo "Dekodieren Exit ${PIPESTATUS[0]}"
  ffmpeg -hide_banner -nostats -i $f -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+I:|Peak:" | tail -2 | tr '\n' ' '; echo
  ffprobe -v error -show_entries format=duration -of csv=p=0 $f; ls -la $f | awk '{print $5}'; md5sum $f | cut -c1-32
done
echo FERTIG
