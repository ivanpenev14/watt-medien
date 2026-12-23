#!/bin/bash
# fuchs_kette2.sh: wie fuchs_kette.sh, aber Szene08Short ist schon gerendert (zwei manim-Läufe mit gleichen Texten im selben media-Ordner stören sich: texts/*.svg)
# TikTok-Fassung, Short 21-a, alle Prüfungen. Jede Stufe schreibt ihr eigenes Protokoll.
S=/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad
cd $S/kanal
echo "=== render $(date +%T)"
bash $S/v21/rendern.sh Szene08 > $S/v21/fk_s8.log 2>&1
tail -2 $S/v21/fk_s8.log; tail -3 $S/v21/fk_s8short.log
tail -1 $S/v21/rend_Szene08.log | grep -q "EXIT Szene08 0" || { echo "ABBRUCH render"; exit 1; }
echo "=== schnitt $(date +%T)"
CRF=22 bash $S/v21/final.sh > $S/v21/final3.log 2>&1 || { echo "ABBRUCH schnitt"; tail -5 $S/v21/final3.log; exit 1; }
tail -2 $S/v21/final3.log
F=video21/video21_final_1440p.mp4
echo "=== qualitaet $(date +%T)"; nice -n 5 python3 werkzeuge/qualitaet.py $F lang > $S/v21/qualitaet3.log 2>&1; echo "Exit $?"; tail -3 $S/v21/qualitaet3.log
echo "=== lieferungscheck $(date +%T)"; python3 werkzeuge/lieferungscheck.py $F > $S/v21/lieferung3.log 2>&1; echo "Exit $?"; grep -v "^OK" $S/v21/lieferung3.log | tail -20
echo "=== tiktok $(date +%T)"; nice -n 5 python3 werkzeuge/tiktok_lang.py 21 > $S/v21/tiktok3.log 2>&1; echo "Exit $?"; tail -2 $S/v21/tiktok3.log
T=video21/video21_tiktok_1080p.mp4
ffmpeg -v error -i $T -f null - 2>&1 | tail -3; echo "Dekodieren Exit $?"
ffmpeg -v error -i $F -f null - 2>&1 | tail -3; echo "Dekodieren Final Exit $?"
ls -la $F $T; md5sum $F $T
echo "=== short a $(date +%T)"
bash $S/v21/shorts_kette.sh a > $S/v21/shorts_a3.log 2>&1
bash $S/v21/pruef_shorts.sh > $S/v21/pruef_shorts3.log 2>&1
echo "=== ALLES FERTIG $(date +%T)"
