#!/bin/bash
# pruef_final.sh [n]: Prüfungen am Final (Dekodieren, qualitaet lang, lieferungscheck mit Hörprüfung), Protokolle mit Nummer n
S=/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad
N=${1:-1}
cd $S/kanal
F=video22/video22_final_1440p.mp4
echo "=== dekodieren $(date +%T)"; ffmpeg -v error -i $F -f null - 2>&1 | tail -3; echo "Dekodieren Exit ${PIPESTATUS[0]}"
echo "=== qualitaet $(date +%T)"; nice -n 5 python3 werkzeuge/qualitaet.py $F lang > $S/v22/qualitaet$N.log 2>&1; echo "Exit $?"; cat $S/v22/qualitaet$N.log
echo "=== lieferungscheck $(date +%T)"; python3 werkzeuge/lieferungscheck.py $F > $S/v22/lieferung$N.log 2>&1; echo "Exit $?"; cat $S/v22/lieferung$N.log
ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 $F | tr '\n' ' '; ls -la $F; md5sum $F
echo "=== FERTIG $(date +%T)"
