#!/bin/bash
# V16 tau: Bildteile schneiden und zusammensetzen (Ton kommt aus ton_bau.py)
set -e
S=/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad
B=$S/v16/tau; O=$B/cut; R=$B/media/videos/video16_tau/1440p60; P3=$S/v16/neu/cut/p3.mp4
ENC="-c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p -r 60 -g 250 -an"
ENC16="-c:v libx264 -preset fast -crf 16 -pix_fmt yuv420p -r 60 -g 250 -an"
ss() { python3 -c "print('%.6f' % (($1 - 0.5) / 60))"; }
echo "=== Teile $(date +%T)"
cp $S/v16/blitz/cut/p1.mp4 $O/v01.mp4
ffmpeg -v error -y -i $B/media02/videos/video16_blitz/1440p60/Szene02.mp4 $ENC $O/v02.mp4
ffmpeg -v error -y -i $P3 -frames:v 6387 $ENC16 $O/v03.mp4
ffmpeg -v error -y -ss $(ss 6387) -i $P3 -i $R/Szene22.mp4 -filter_complex "[0:v]trim=end_frame=24,setpts=N/60/TB[a];[1:v]trim=end_frame=24,setpts=N/60/TB[b];[a][b]blend=all_expr='A*(1-(N+1)/25)+B*(N+1)/25'" -frames:v 24 $ENC16 $O/v04.mp4
ffmpeg -v error -y -ss $(ss 24) -i $R/Szene22.mp4 $ENC $O/v05.mp4
ffmpeg -v error -y -i $R/Szene23.mp4 $ENC $O/v06.mp4
ffmpeg -v error -y -ss $(ss 10116) -i $P3 -frames:v 2760 $ENC16 $O/v07.mp4
ffmpeg -v error -y -ss $(ss 54) -i $R/Szene25.mp4 $ENC $O/v08.mp4
ffmpeg -v error -y -ss $(ss 14358) -i $P3 $ENC16 $O/v09.mp4
ffmpeg -v error -y -i $S/v16/blitz/media/videos/video16_blitz/1440p60/Szene09.mp4 $ENC $O/v10.mp4
ffmpeg -v error -y -i $R/Szene28.mp4 -vf "tpad=stop_mode=clone:stop_duration=0.95" $ENC $O/v11.mp4
cp $O/p5.mp4 $O/v12.mp4
: > $O/list.txt
for i in 01 02 03 04 05 06 07 08 09 10 11 12; do
  n=$(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 $O/v$i.mp4); echo "v$i $n"
  echo "file '$O/v$i.mp4'" >> $O/list.txt
done
ffmpeg -v error -y -f concat -safe 0 -i $O/list.txt -c copy $O/video_nur.mp4
echo "gesamt $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 $O/video_nur.mp4)"
echo "=== FERTIG $(date +%T)"
