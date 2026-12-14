C(){ ffmpeg -v error -ss $2 -i src/$1.mp4 -t $3 -an -vf "${4}scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
B="eq=brightness=0.04:gamma=1.2,"
C a 224.5 3 "" q0
C a 0.2 1.8 "" q1
C a 3 3 "" q2
C a 20 3.5 "" q3
C a 24 2.5 "" q4
C a 128 3.5 "$B" q5
C a 143 4 "$B" q6
C a 151 3 "$B" q7
C a 176 3.5 "$B" q8
C a 178.5 3.5 "$B" q9
C a 213.5 3.5 "" q10
C a 217 3 "" q11
C a 247 4 "" q12
C a 255 3.5 "" q13
C a 257 3 "" q14
