K="crop=1600:900:160:48,"
C(){ ffmpeg -v error -ss $2 -i src/$1.mp4 -t $3 -an -vf "${4}scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
C d 52 3.0 "$K" k0
C d 18 2.0 "$K" k1
C d 62 2.4 "$K" k2
C d 0.5 2.6 "$K" k3
C d 6 2.4 "$K" k4
C d 30 2.6 "$K" k5
C d 23.5 2.8 "$K" k6
C d 66 2.6 "$K" k7
C d 57.5 2.4 "$K" k8
C d 113 2.6 "$K" k9
C d 143.5 3.6 "$K" k10
C d 76.5 3.2 "crop=960:540:620:240," k11
C d 79 2.2 "$K" k12
C d 88 2.4 "$K" k13
C d 149 5.5 "$K" k14
