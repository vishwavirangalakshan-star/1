#!/bin/bash
# usage: engine/story_finish.sh <engine name, e.g. story_cart> <public name, e.g. story-cart>
# videos/<engine name>.mp4 -> videos/<public>.mp4 (limited sound), thumbnails/<public>.jpg, videos/<public>-cover.mp4 (cover as first 4 frames, for Facebook and TikTok)
set -e; N=$1; P=$2; T=$(mktemp -d); V=videos/$P.mp4; J=thumbnails/$P.jpg
python3 engine/${N}_stills.py $J thumb
ffmpeg -y -v error -i videos/$N.mp4 -c:v copy -af "aresample=176400,alimiter=limit=0.66:level=0:attack=4:release=90,aresample=44100" -c:a aac -b:a 192k -movflags +faststart $T/f.mp4; rm videos/$N.mp4; mv $T/f.mp4 $V
ffmpeg -y -v error -loop 1 -framerate 30 -i $J -frames:v 4 -vf scale=1080:1920,format=yuv420p -c:v libx264 -preset veryfast -crf 19 -video_track_timescale 15360 $T/c.mp4
ffmpeg -y -v error -i $V -an -c copy -video_track_timescale 15360 $T/v.mp4
printf "file '$T/c.mp4'\nfile '$T/v.mp4'\n" > $T/l.txt; ffmpeg -y -v error -f concat -safe 0 -i $T/l.txt -c copy $T/j.mp4
ffmpeg -y -v error -i $T/j.mp4 -i $V -map 0:v -map 1:a -c:v copy -af adelay=133:all=1 -c:a aac -b:a 192k -movflags +faststart videos/$P-cover.mp4
ffmpeg -v error -i videos/$P-cover.mp4 -f null -; ls -l $V $J videos/$P-cover.mp4
