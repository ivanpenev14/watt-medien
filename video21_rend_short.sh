#!/bin/bash
# rend_short.sh: Short-Szene ShortGarten in 2560x1440, 60 fps
S=/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad
cd $S/kanal/video21
WATT_CUES=stimme_shorts/cues_shorts.json nice -n 5 /root/watt-venv/bin/manim -r 2560,1440 --fps 60 --disable_caching --media_dir $S/v21/media video21_shorts.py ShortGarten > $S/v21/rend_ShortGarten.log 2>&1
echo "EXIT ShortGarten $?"
grep -E "länger als dauer|Error|Traceback" $S/v21/rend_ShortGarten.log | head -5
echo FERTIG
