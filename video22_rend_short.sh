#!/bin/bash
# rend_short.sh [ql|voll]: Short-Szene ShortDurchflutung; eigener Medienordner S/v22/media_shorts (nie S/v22/media)
S=/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad
cd $S/kanal/video22
if [ "$1" = "ql" ]; then Q="-ql"; else Q="-r 2560,1440 --fps 60"; fi
WATT_CUES=stimme_shorts/cues_shorts.json nice -n 5 /root/watt-venv/bin/manim $Q --disable_caching --media_dir $S/v22/media_shorts video22_shorts.py ShortDurchflutung > $S/v22/rend_ShortDurchflutung_$1.log 2>&1
echo "EXIT ShortDurchflutung $?"
grep -E "laenger als dauer|länger als dauer|Error|Traceback" $S/v22/rend_ShortDurchflutung_$1.log | head -5
tail -3 $S/v22/rend_ShortDurchflutung_$1.log | cut -c1-200
echo FERTIG
