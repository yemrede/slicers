#!/bin/bash
# Kapaklı sürüm: 0,1 sn kapak karesi + video. Kullanım: kapakli.sh video.mp4 kapak.jpg cikti.mp4
set -e
ffmpeg -y -loglevel error -loop 1 -framerate 30 -t 0.1 -i "$2" -f lavfi -t 0.1 -i anullsrc=r=44100:cl=stereo -i "$1" -filter_complex \
"[0:v]scale=1080:1920,setsar=1,format=yuv420p[k];[2:v]fps=30,setsar=1,format=yuv420p[v];[2:a]aresample=44100,aformat=channel_layouts=stereo[a];[k][1:a][v][a]concat=n=2:v=1:a=1[vo][ao]" \
-map "[vo]" -map "[ao]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 256k -movflags +faststart "$3"
