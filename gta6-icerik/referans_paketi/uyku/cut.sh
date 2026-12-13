cd "$(dirname "$0")"; mkdir -p clean
C(){ ffmpeg -v error -ss $2 -i $1 -t $3 -an -vf "${4}scale=1920:1080,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2" -c:v libx264 -preset veryfast -crf 18 clean/$5.mp4 -y; }
B=../lucia/src/b1.mp4; H=../lucia/src/h.mp4; J=src/s1.mp4
L="crop=1536:864:192:105,eq=brightness=0.06:contrast=1.15:saturation=1.15,"
C $B 133 3.1 "$L" u0
C $H 50 2.6 "crop=1600:900:160:0," u1
C $H 41.5 3.1 "crop=1600:900:160:0," u2
C $H 172 3.0 "crop=1600:900:160:0," u3
C $B 165 3.7 "$L" u4
C $B 174 3.5 "$L" u5
C $H 226 2.2 "crop=1600:900:160:0,eq=brightness=0.06:contrast=1.1," u6
C $J 53.5 2.4 "crop=1920:960:0:56,eq=brightness=0.09:contrast=1.15:saturation=1.1," u7
C $J 65.6 3.9 "crop=1920:960:0:56,eq=brightness=0.09:contrast=1.15:saturation=1.1," u8
C $J 69.5 5.0 "crop=1920:960:0:56,eq=brightness=0.09:contrast=1.15:saturation=1.1," u9
C $H 232 5.5 "crop=1600:900:160:0," u10
