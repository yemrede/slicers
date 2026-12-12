cd "$(dirname "$0")"; mkdir -p clean
C(){ ffmpeg -v error -ss $2 -i $1 -t $3 -an -vf "${4}scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
L=src/levels.mp4; B=../son/src/best.mp4; W=../son/src/swamp.mp4
Z="crop=1920:960:0:60,"
C $L 40 4.5 "$Z" a1
C $L 232 2.5 "$Z" a2
C $L 244 3 "$Z" b1
C $B 30 3.5 "crop=1280:640:0:40," b2
C $L 104 4.5 "$Z" c1
C $L 300 4 "$Z" d1
C $L 352 2.5 "$Z" d2
C $L 67 3 "$Z" d3
C $W 96 3.2 "$Z" e1
C $W 112 2.6 "$Z" e2
C $B 150 4 "crop=1280:640:0:40," f1
C $B 165 3.5 "crop=1280:640:0:40," f2
C $B 263 2.5 "crop=1280:640:0:40," g1
C $B 585 3.5 "crop=1280:640:0:40," g2
C $L 280 4.8 "$Z" h1
