C(){ ffmpeg -v error -ss $2 -i src/$1.mp4 -t $3 -an -vf "${4}scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
B="eq=brightness=0.06:gamma=1.35:saturation=1.1,"
C f2 301 3.5 "crop=960:540:250:120," z0
C m1 925 2.5 "" z1
C m1 420 2.6 "" z2
C m1 500 2.2 "" z3
C m1 530 2.4 "" z4
C m1 640 2 "" z5
C m1 893 2.2 "" z6
C m1 881 3 "" z7
C f1 3.4 2.6 "$B" z8
C f1 7 3 "$B" z9
C f1 40 2.6 "$B" z10
C f1 57 2.4 "$B" z11
C f1 85 4 "$B" z12
C f2 145 2.4 "" z13
C f2 286 3 "" z14
C f2 301 2.5 "" z15
C f2 306 2.2 "" z16
C f2 177 3 "crop=720:405:950:180," z17
C f2 308 4 "" z18
C f1 61 2.6 "$B" y1
C f1 111.5 3 "$B" y2
