cd "$(dirname "$0")"
C(){ ffmpeg -v error -ss $2 -i src/$1.mp4 -t $3 -an -vf "${4},scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
B="crop=1600:900:160:90"   # removes creator banner/logo at top
C saw1 36.0 1.8 "$B" a1
C saw1 10.5 1.6 "$B" a2
C saw1 75.0 2.8 "$B" a3
C saw1 3.2 3.2 "crop=1440:810:240:100" b1
C saw1 15.0 1.8 "$B" b2
C saw1 26.6 2.4 "$B" c1
C saw1 37.0 2.3 "$B" c2
C saw1 45.0 1.4 "$B" d1
C saw1 55.0 1.6 "$B" d2
C saw1 62.5 2.0 "$B" e1
C saw1 57.0 1.9 "$B" e2
C saw1 160.0 1.6 "$B" f1
C saw1 190.0 2.0 "$B" f2
C saw1 202.0 1.6 "$B" g1
C saw1 425.0 1.7 "$B" g2
C saw1 375.6 2.4 "$B" h1
C saw1 449.8 1.9 "$B" h2
C saw1 52.5 3.2 "$B" i1
C saw1 487.0 3.4 "$B" j1
