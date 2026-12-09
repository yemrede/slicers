cd "$(dirname "$0")"
C(){ ffmpeg -v error -ss $2 -i src/$1.mp4 -t $3 -an -vf "${4:-crop=1600:900:320:0},scale=1920:1080,setsar=1,fps=30${6}" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
B="crop=1600:900:320:0,eq=brightness=0.12:contrast=1.2:saturation=1.25:gamma=1.25"
C yago1 0.0 2.2 "crop=1080:500:580:200,scale=1360:630,pad=1920:1080:280:225:color=0x1a1424" a1 ",tpad=stop_mode=clone:stop_duration=2.2"
C bricked 19.3 3.2 "$B" a2
C bricked 16.0 3.6 "$B" b1
C bricked 19.0 3.2 "$B" b2
C bricked 21.5 2.8 "$B" b3
C yago1 63.5 2.0 "crop=1600:900:160:0" c1
C yago1 67.8 2.0 "crop=1120:630:800:440" c2
C yago1 0.0 2.0 "crop=1080:500:580:200,scale=1360:630,pad=1920:1080:280:225:color=0x1a1424" c3
C yago1 77.0 3.0 "crop=1280:720:560:40" c4
C yago2 35.0 2.4 "crop=1600:900:160:0" c5
C yago2 130.0 2.3 "crop=1440:810:240:0" c6
C yago2 180.0 3.2 "crop=1440:810:240:0" d1
# Monty
C monty 134.3 3.0 "crop=1240:698:600:62" m1 ",tpad=stop_mode=clone:stop_duration=1.5"
C monty 141.3 3.0 "crop=1280:720:420:20" m2 ",tpad=stop_mode=clone:stop_duration=1.5"
C monty 172.3 3.0 "crop=1280:720:400:40" m3 ",tpad=stop_mode=clone:stop_duration=1.5"
C monty 177.0 2.5 "crop=1120:630:800:360" m4 ",tpad=stop_mode=clone:stop_duration=1.5"
