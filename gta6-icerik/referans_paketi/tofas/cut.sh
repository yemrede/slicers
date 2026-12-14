D="delogo=x=4:y=4:w=228:h=74,"
C(){ ffmpeg -v error -ss $2 -i src/$1.mp4 -t $3 -an -vf "${4}scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
C a 2.0 3.6 "$D" t0
C a 22 2.4 "$D" t1
C a 0.3 1.8 "$D" t2
C a 6 1.6 "$D" t3
C a 19.5 2.6 "$D" t4
C a 15.2 3.0 "$D" t5
C a 24.5 2.2 "$D" t6
C a 40 3.0 "$D" t7
C a 44 2.6 "$D" t8
C a 48 2.6 "$D" t9
C a 32.6 2.4 "$D" t10
C a 35 3.4 "${D}crop=704:396:0:620," t11
C a 50 6.5 "$D" t12
