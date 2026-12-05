c(){ # name src start dur crop
  vf="${5:-null}"
  ffmpeg -v error -y -i src/$2.mp4 -ss $3 -t $4 -vf "$vf,fps=30" -an -c:v libx264 -preset veryfast -crf 18 clean/$1.mp4
}
B="crop=1920:960:0:0"
c h1 satan 222.0 2.4 "$B" &
c h2 sh1 103.0 2.3 &
c h3 mario 249.0 2.6 &
wait
c m1 mario 246.0 6.5 &
c m2 mario 323.3 4.6 &
c t1 tlou 161.3 4.4 &
c t2 tlou 216.0 10.3 "crop=1060:773:430:40" &
wait
c s1 sh1 12.0 3.1 &
c s2 sh2 61.0 1.9 &
c s3 sh1 113.0 1.6 &
c s4 sh1 102.6 2.2 &
c s5 sh1 233.3 1.9 &
c s6 sh1 265.0 3.5 &
wait
c d1 satan 37.5 5.3 "$B" &
c d2 satan 79.0 2.7 "$B" &
c d3 satan 164.0 1.9 "$B" &
c d4 satan 180.0 2.3 "$B" &
c d5 satan 239.0 1.6 "$B" &
c d6 satan 323.0 2.5 "$B" &
c e1 satan 296.0 3.6 "$B" &
wait
