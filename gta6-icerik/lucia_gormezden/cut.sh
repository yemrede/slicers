cd "$(dirname "$0")"
C(){ ffmpeg -v error -ss $2 -i src/$1.mp4 -t $3 -an -vf "${4:-crop=1920:960:0:0},scale=1920:1080,setsar=1,fps=30" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
L="crop=1536:864:192:105,eq=brightness=0.06:contrast=1.15:saturation=1.15"
C b1 175.5 4.1 "$L" a1
C h 27.2 3.4 "crop=1600:900:160:0" a2
C h 99.5 2.9 "crop=1600:900:320:0" b1
C b1 146 2.1 "$L" c1
C b1 166.5 3.4 "$L" d1
C b1 286 1.8 "crop=1536:864:192:60" e1
C b1 304.5 1.6 "crop=1600:900:0:0" e2
C b1 188.5 4.2 "crop=1536:864:192:100" f1
C b1 134 4.2 "$L" g1
