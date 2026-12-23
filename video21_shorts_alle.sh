#!/bin/bash
# shorts_alle.sh: beide Shorts nacheinander neu bauen, danach alle sechs Fassungen prüfen
S=/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad
bash $S/v21/shorts_kette.sh a > $S/v21/shorts_a2.log 2>&1
bash $S/v21/shorts_kette.sh b > $S/v21/shorts_b2.log 2>&1
bash $S/v21/pruef_shorts.sh > $S/v21/pruef_shorts2.log 2>&1
echo "=== ALLES FERTIG $(date +%T)"
