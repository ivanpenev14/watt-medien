#!/bin/bash
# rend_s8short.sh: Szene 8 ohne Kapitelmarke (Bildquelle Short 21-a), 2560x1440, 60 fps
S=/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad
cd $S/kanal/video21
WATT_CUES=stimme_shorts/cues_szene08short.json nice -n 5 /root/watt-venv/bin/manim -r 2560,1440 --fps 60 --disable_caching --media_dir $S/v21/media video21_shorts.py Szene08Short > $S/v21/rend_Szene08Short.log 2>&1
echo "EXIT Szene08Short $?"
grep -E "laenger als dauer|länger als dauer|Error|Traceback|geschaetzte" $S/v21/rend_Szene08Short.log | head -5
ffprobe -v error -show_entries format=duration -of csv=p=0 $S/v21/media/videos/video21_shorts/1440p60/Szene08Short.mp4
echo FERTIG
