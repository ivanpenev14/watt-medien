#!/bin/bash
# bau2.sh NN K0  : Abspann-Datum tauschen, Kopf als Stream-Kopie bis Keyframe K0, Schluss neu kodiert
S=/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad; A=$S/abspann; O=$A/neu3; R=/home/user/watt-medien
n=$1; K0=$2; F=$R/video${n}_final_1440p.mp4; cd $A
N=$(ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames -of csv=p=0 $F)
N0=$(ffprobe -v error -select_streams v:0 -show_entries packet=pts_time,flags -of csv=p=0 $F | awk -F, -v k=$K0 '{ if ($1==k && $2 ~ /K/) {print NR-1; exit} }')
echo "V$n Frames $N, Kopf $N0"
ffmpeg -v error -y -i $F -map 0:v -c:v copy -frames:v $N0 -an $O/v${n}_kopf.mp4 < /dev/null
ffmpeg -v error -ss $K0 -i $F -map 0:v -fps_mode passthrough -f rawvideo -pix_fmt yuv420p - < /dev/null | python3 patch_ohne.py k/media/images/karte/K${n}${3}_ManimCE_v0.22.0.png k/media/images/karte/K${n}Ohne_ManimCE_v0.22.0.png 2> $O/v${n}_patch.log | \
  ffmpeg -v error -y -f rawvideo -pix_fmt yuv420p -s 2560x1440 -r 60 -i - -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -profile:v high -level 5.1 -g 250 -video_track_timescale 15360 -an $O/v${n}_schluss.mp4
cat $O/v${n}_patch.log; echo
printf "file '%s'\n" $O/v${n}_kopf.mp4 $O/v${n}_schluss.mp4 > $O/v${n}_list.txt
ffmpeg -v error -y -f concat -safe 0 -i $O/v${n}_list.txt -c copy -video_track_timescale 15360 $O/v${n}_bild.mp4 < /dev/null
ffmpeg -v error -y -i $O/v${n}_bild.mp4 -i $F -map 0:v -map 1:a -c copy -movflags +faststart $O/video${n}_final_1440p.mp4 < /dev/null
cnt() { ffprobe -v error -select_streams v:0 -show_entries packet=pts_time -of csv=p=0 $1 | wc -l; }
echo "Kopf $(cnt $O/v${n}_kopf.mp4) Schluss $(cnt $O/v${n}_schluss.mp4) Neu $(cnt $O/video${n}_final_1440p.mp4) Soll $N"
ffprobe -v error -select_streams v:0 -show_entries packet=pts_time -of csv=p=0 $O/video${n}_final_1440p.mp4 | sort -n | awk 'NR>1{d=$1-p; if (d<0.0166||d>0.0168) {c++; if (c<4) print "  Sprung bei", p, d}} {p=$1} END{print "pts-Sprünge:", c+0, "letzter pts", p}'
ffprobe -v error -show_entries stream=codec_type,duration,start_time -of csv=p=0 $O/video${n}_final_1440p.mp4 | tr '\n' ' '; echo
ffmpeg -v error -i $O/video${n}_final_1440p.mp4 -f null - < /dev/null 2>&1 | head -3; echo "=== BAU $n FERTIG"
