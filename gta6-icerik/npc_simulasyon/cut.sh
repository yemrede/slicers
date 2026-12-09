cd "$(dirname "$0")"
C(){ ffmpeg -v error -ss $2 -i src/$1.mp4 -t $3 -an -vf "${4},scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
P="crop=1080:608:420:40"      # photo mode (facecam/menu removed)
G="crop=1400:788:100:260"     # gameplay (facecam top-right removed)
C tmar 419.0 3.0 "crop=1080:608:420:100" a1
C tmar 7.5 2.2 "crop=1380:776:120:160" a2
C tmar 52.0 1.5 "$G" b1
C tmar 107.0 1.6 "$G" b2
C how 60.8 2.6 "crop=1440:810:460:40" b3
C tmar 401.0 2.8 "crop=1080:608:420:0" c1
C tmar 424.0 2.4 "crop=1080:608:420:200" c2
C tmar 396.0 3.4 "crop=1080:608:420:30" d1
C tmar 413.0 2.7 "crop=1080:608:420:100" d2
C tmar 439.5 3.8 "crop=1080:608:420:180" e1
C tmar 39.0 2.6 "$G" e2
C tmar 429.5 3.7 "crop=1080:608:420:0" f1
C tmar 45.0 2.2 "crop=1600:900:160:90" g1
C tmar 48.5 2.8 "crop=800:980:560:50,scale=816:1000,pad=1920:1080:552:40:color=0x1a1424" g2
C tmar 53.5 2.6 "$G" g3
C tmar 461.0 3.6 "crop=1080:608:420:100" h1
