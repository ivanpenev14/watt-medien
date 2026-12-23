#!/bin/bash
# final.sh [brummpegel]: Schnitt -> Brummen (100 Hz, Szene 1 und 8) + Tonfix in EINEM Schritt -> Final
# Die Prüfungen (qualitaet, lieferungscheck) laufen danach getrennt.
set -e
S=/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad
PEGEL=${1:-0.0035}
R=$S/v21/media/videos/video21_transformator/1440p60
O=$S/v21/schnitt
mkdir -p $O/arbeit
bash $S/kanal/werkzeuge/schnitt.sh $R $S/kanal/video21/stimme $O/video21_roh.mp4 $O/arbeit
# Szenenstarts aus den geschnittenen Teilen
python3 - <<EOF > $O/starts.txt
import subprocess
t = 0.0
for i in range(1, 9):
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0", "$O/arbeit/t%02d.mp4" % i]).split()[0])
    print(f"{i} {t:.3f} {d:.3f}")
    t += d
print(f"9 {t:.3f} 0")
EOF
cat $O/starts.txt
s8=$(awk '$1==8{print $2}' $O/starts.txt)
vd=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 $O/video21_roh.mp4)
a8=$(python3 -c "print($s8+18.7)"); e8=$(python3 -c "print($s8+63.4)")
python3 $S/v21/brumm.py $O/brumm.wav $vd $PEGEL 0.3:20.4:1.5:1.2 $a8:$e8:1.5:1.5
ffmpeg -v error -y -i $O/video21_roh.mp4 -i $O/brumm.wav -filter_complex \
  "[0:a]aresample=48000[s];[s][1:a]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.79:attack=3:release=40:level=false,apad=whole_dur=$vd,atrim=0:$vd[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -ar 48000 -b:a 160k -movflags +faststart $O/video21_final_1440p.mp4
ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 $O/video21_final_1440p.mp4 | tr '\n' ' '; echo
cp $O/video21_final_1440p.mp4 $S/kanal/video21/video21_final_1440p.mp4
md5sum $S/kanal/video21/video21_final_1440p.mp4
echo FERTIG
