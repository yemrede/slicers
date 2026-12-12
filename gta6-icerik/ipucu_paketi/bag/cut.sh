cd "$(dirname "$0")"; mkdir -p clean
C(){ ffmpeg -v error -ss $2 -i $1 -t $3 -an -vf "${4}scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
L=../src/load1.mp4; M=../src/load2.mp4
Z="crop=1920:960:0:60,"
C $L 16.3 3.2 "$Z" l0
C $L 20.8 3.2 "$Z" l1
C $L 7 3.5 "$Z" l2
C $L 18 3.5 "$Z" l3
C $L 12 3.5 "$Z" l4
C $L 37.5 3.5 "$Z" l5
C $L 30 3.5 "$Z" l6
C $L 15 3.5 "$Z" l7
C $M 13.5 3.5 "$Z" l8
C $L 39 3.5 "$Z" l9
C $L 34.5 4.5 "$Z" l10
