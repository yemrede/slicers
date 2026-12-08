cd "$(dirname "$0")"
C(){ ffmpeg -v error -ss $2 -i src/$1.mp4 -t $3 -an -vf "${4:-crop=1600:900:320:0},scale=1920:1080,setsar=1,fps=30" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
N="crop=1600:900:320:0,eq=brightness=0.08:contrast=1.15:saturation=1.2"
P="crop=1440:810:400:60"
C m 17.0 4.7 "crop=1280:720:320:180,eq=brightness=0.06:contrast=1.1" a1
C l 9.5 2.2 "$P" b1
C l 16.0 2.3 "$P" b2
C m 37.0 2.2 "$N" c1
C m 51.0 2.3 "$N" c2
C j 31.0 3.5 "crop=1600:900:320:0" d1
C j 36.0 3.6 "crop=560:315:1360:690,scale=1360:765,pad=1920:1080:280:157:color=0x1a1424" d2
C g 29.0 3.3 "" e1
C g 80.0 3.4 "" e2
C m 44.0 2.1 "$N" f1
C g 103.0 4.3 "crop=480:270:1440:780,scale=1360:765,pad=1920:1080:280:157:color=0x1a1424" g1
C m 62.0 4.5 "crop=560:315:1340:730,eq=brightness=0.06,scale=1360:765,pad=1920:1080:280:157:color=0x1a1424" g2
C l 22.5 2.1 "$P" h1
C l 47.0 2.4 "crop=1600:900:160:90" h2
C g 38.0 3.4 "" i1
