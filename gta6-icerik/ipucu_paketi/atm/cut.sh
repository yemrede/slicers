cd "$(dirname "$0")"; mkdir -p clean
C(){ ffmpeg -v error -ss $2 -i $1 -t $3 -an -vf "${4}scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
A=../src/atm2.mp4
Z="crop=1920:960:0:60,"
C $A 92.5 3 "$Z" m0
C $A 17 2.5 "$Z" m1
C $A 30 2.5 "$Z" m2
C $A 38 2.2 "$Z" m3
C $A 62 2.5 "$Z" m4
C $A 2 4 "$Z" m5
C $A 80 3 "$Z" m6
C $A 83.5 3.5 "$Z" m7
C $A 94.5 3 "$Z" m8
C $A 100 2.5 "$Z" m9
C $A 143.5 3 "$Z" m10
C $A 120 3 "$Z" m11
C $A 132 3 "$Z" m12
C $A 164 4.5 "$Z" m13
C $A 108 4.5 "$Z" m14
