cd "$(dirname "$0")"; mkdir -p clean
C(){ ffmpeg -v error -ss $2 -i $1 -t $3 -an -vf "${4}scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
N=src/nosurr.mp4; B=src/best.mp4; W=src/swamp.mp4
Z="crop=1920:960:0:60,"; Y="crop=1280:640:0:40,"
C $W 204 2.6 "$Z" a1
C $W 223 2.6 "$Z" a2
C $N 133 3.5 "$Z" b1
C $N 168 2.2 "$Z" b2
C $N 210 2.2 "$Z" b3
C $B 180 4.5 "$Y" c1
C $N 152 2.2 "$Z" c2
C $W 96 2 "$Z" d1
C $W 113 2 "$Z" d2
C $W 126 3 "$Z" e1
C $W 168 2.5 "$Z" e2
C $W 226 3.8 "$Z" e3
C $B 150 4.2 "$Y" f1
C $B 255 3.5 "$Y" f2
C $B 266 2 "$Y" f3
C $B 585 3.5 "$Y" f4
C $B 600 3 "$Y" g1
