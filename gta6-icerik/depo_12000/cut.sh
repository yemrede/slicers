cd "$(dirname "$0")"
C(){ ffmpeg -v error -ss $2 -i src/$1.mp4 -t $3 -an -vf "${4:-crop=1600:900:320:0},scale=1920:1080,setsar=1,fps=30" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
C all 35.0 4.3 "" a1
C run 4.0 2.4 "" b1
C run 12.0 2.4 "" b2
C run 20.5 2.6 "crop=1440:810:480:0" c1
C run 64.0 3.3 "" d1
C run 96.0 3.3 "" d2
C run 120.0 2.5 "" e1
C run 130.0 2.4 "crop=1440:810:480:0" e2
C run 137.5 2.6 "crop=1440:810:480:0" f1
C all 188.5 2.6 "crop=1440:810:480:0" g1
C run 194.5 2.3 "" g2
C all 216.5 2.4 "" h1
C run 78.5 2.3 "" h2
C run 162.0 2.7 "" i1
C run 170.5 3.2 "" j1
