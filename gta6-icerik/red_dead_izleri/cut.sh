cd "$(dirname "$0")"
C(){ ffmpeg -v error -ss $2 -i src/$1.mp4 -t $3 -an -vf "${4:-crop=1920:960:0:0},scale=1920:1080,setsar=1,fps=30" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
C chi 69 4.2 "crop=1280:720:360:240,eq=brightness=0.07:contrast=1.2:saturation=1.2" a1
C hat 3.8 2.7 "" a2
C chi 9.0 1.6 "" c1
C chi 56.2 1.0 "" c2
C chi 73.4 3.4 "crop=1280:720:360:240,eq=brightness=0.07:contrast=1.2:saturation=1.2" c3
C flaco 24.5 2.4 "" d1
C flaco 31 2.6 "crop=1440:810:240:120" e1
C flaco 183 3.2 "crop=1480:833:0:120" f1
C flaco 50 3.2 "crop=1600:900:160:90" g1
C hat 56 2.2 "" h1
C hat 61.6 1.1 "" h2
C hat 72.2 2.2 "" i1
C hat 80.2 1.6 "" j1
C hat 95.0 4.0 "" j2
