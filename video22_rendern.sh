#!/bin/bash
# rendern.sh Szene01 [Szene02 ...] : 2560x1440, 60 fps, eigener Medienordner S/v22/media, höchstens 2 gleichzeitig
S=/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad
cd $S/kanal/video22
eine() {
  sz=$1
  WATT_CUES=stimme/cues.json nice -n 5 /root/watt-venv/bin/manim -r 2560,1440 --fps 60 --disable_caching --media_dir $S/v22/media video22_magnetfeld.py $sz > $S/v22/rend_$sz.log 2>&1
  echo "EXIT $sz $?" >> $S/v22/rend_$sz.log
}
export -f eine; export S
printf "%s\n" "$@" | xargs -P 2 -I{} bash -c 'eine {}'
for sz in "$@"; do tail -1 $S/v22/rend_$sz.log; grep -E "länger als dauer|laenger als dauer|Error|Traceback|KLACK" $S/v22/rend_$sz.log | head -5; done
echo FERTIG
