cd "$(dirname "$0")"; mkdir -p clean
C(){ ffmpeg -v error -ss $2 -i $1 -t $3 -an -vf "${4}scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
D=../src/dye2.mp4; J=../src/jammer.mp4; A=../src/atm2.mp4
Z="crop=1920:960:0:60,"
C $D 343.5 4.5 "$Z" d0
C $J 0 2.8 "$Z" d1
C $D 241 2.5 "$Z" d2
C $D 299 2.5 "$Z" d3
C $D 346 3.2 "$Z" d4
C $D 351 3 "$Z" d5
C $D 355.5 4 "$Z" d6
C $D 262 3.5 "$Z" d7
C $A 164 4 "$Z" d8
C $J 42 2.5 "$Z" d9
C $J 21 3.5 "$Z" d10
C $J 36 4.5 "$Z" d11
C $A 168 3.5 "$Z" d12
C $D 325 4.5 "$Z" d13
