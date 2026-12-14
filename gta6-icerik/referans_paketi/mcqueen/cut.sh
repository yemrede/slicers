C(){ ffmpeg -v error -ss $2 -i src/$1.mp4 -t $3 -an -vf "${4}scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
C m1 925 4.5 "eq=brightness=-0.04:saturation=0.9,boxblur=3:1," k0
C m1 96.5 2.6 "" k1
C m1 107 2.6 "" k2
C m1 461 3.4 "" k3
C m1 455 2.4 "" k4
C m1 477 3 "" k5
C m1 640 2 "" k6
C m1 893 2.6 "" k7
C m1 721 2.4 "" k8
C m1 881 3 "" k9
C m1 896 3.5 "" k10
C m1 910 4 "" k11
C m1 925 5 "" k12
