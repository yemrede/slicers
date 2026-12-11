cd "$(dirname "$0")"
C(){ ffmpeg -v error -ss $2 -i src/$1.mp4 -t $3 -an -vf "${4}scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
Z="crop=1160:652:60:34,"
C anywhere 108.0 2.6 "" a1
C anywhere 102.0 3.0 "" a2
C anywhere 99.5 2.5 "$Z" a3
C anywhere 216.5 4.0 "$Z" a4
C anywhere 318.0 2.6 "" b1
C anywhere 339.0 2.6 "" b2
C anywhere 351.0 3.0 "$Z" b3
C anywhere 46.0 3.0 "$Z" c1
C anywhere 57.5 2.5 "$Z" c2
C anywhere 70.0 3.0 "" c3
C anywhere 386.0 2.5 "$Z" d1
C anywhere 389.5 3.0 "" d2
C anywhere 395.5 2.5 "" d3
C anywhere 177.0 3.0 "$Z" e1
C anywhere 180.0 3.0 "$Z" e2
C anywhere 197.5 3.5 "" e3
C anywhere 207.0 3.0 "" e4
C anywhere 212.0 4.0 "$Z" f1
