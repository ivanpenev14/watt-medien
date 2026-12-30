#!/bin/bash
# shorts_kette.sh a|b : baut die drei Fassungen eines Shorts (Video 22), tonfix, qualitaet
k=$1
cd /tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/kanal
for v in youtube tiktok instagram; do
  echo "=== short22-$k $v $(date +%T)"
  nice -n 5 python3 werkzeuge/make_short2.py video22/shorts/cfg/short22-${k}_${v}.json 2>&1 | grep -v "^\s*$" | tail -4
done
echo "=== Tonfix $(date +%T)"
for f in video22/shorts/video22_short22-${k}_*.mp4; do bash werkzeuge/tonfix.sh $f; done
echo "=== Qualitaet $(date +%T)"
for f in video22/shorts/video22_short22-${k}_*.mp4; do echo "--- $f"; nice -n 5 python3 werkzeuge/qualitaet.py $f short 2>&1 | tail -6; done
echo "=== FERTIG $k $(date +%T)"
