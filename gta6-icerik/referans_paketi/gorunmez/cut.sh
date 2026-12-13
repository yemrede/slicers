cd "$(dirname "$0")"; mkdir -p clean
C(){ ffmpeg -v error -ss $2 -i $1 -t $3 -an -vf "${4}scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
G=src/g1.mp4; Z="crop=1920:960:0:60,"
C $G 148 4.8 "$Z" g0
C $G 8 2.1 "$Z" g1
C $G 64.5 1.7 "$Z" g2
C $G 80 3.6 "$Z" g3
C $G 92 3.5 "$Z" g4
C $G 108.5 2.4 "$Z" g5
C $G 115.5 2.3 "$Z" g6
C $G 123.5 2.7 "$Z" g7
C $G 160 3.8 "$Z" g8
C $G 40 3.0 "$Z" g9
C $G 140 2.7 "$Z" g10
C $G 166 5.6 "$Z" g11
