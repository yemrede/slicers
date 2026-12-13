C(){ ffmpeg -v error -ss $2 -i src/$1.mp4 -t $3 -an -vf "crop=1080:608:0:$4,scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
C c1 33 4.5 740 k0
C c1 8 3.5 640 k1
C c2 10 3 1020 k2
C c2 11.6 3 1150 k3
C c1 19 5 600 k4
C c2 14 3 1150 k5
C c5 11 5 780 k6
C c2 18.4 2.6 850 k7
C c2 16.6 1.6 1150 k8
C c5 25.8 3.5 780 k9
C c1 30.5 2.7 450 k10
C c5 29 4.5 780 k11
C c2 2 4.5 700 k12
C c5 3.5 3 780 k13
C c1 0 3 600 k14
