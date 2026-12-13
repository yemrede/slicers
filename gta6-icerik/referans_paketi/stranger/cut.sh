C(){ ffmpeg -v error -ss $2 -i src/$1.mp4 -t $3 -an -vf "${4}scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
B="eq=brightness=0.06:gamma=1.35:saturation=1.1,"
C s2 96 3 "crop=960:540:780:330,$B" x0
C s2 5 3 "" x1
C s2 9 3.5 "" x2
C s2 15 3 "$B" x3
C s2 44 3 "$B" x4
C s2 74 3.5 "$B" x5
C s2 70 3 "crop=1050:590:480:220,$B" x6
C s2 22 3 "$B" x7
C s1 45 4 "eq=brightness=0.04:gamma=1.2," x8
C s1 57 3 "$B" x9
C s2 107 3 "$B" x10
C s2 98 4 "$B" x11
C s2 238 3.5 "$B" x12
C s2 124 3 "$B" x13
C s2 258 3 "$B" x14
