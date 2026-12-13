#!/bin/bash
export MWI_TTS_DIR=~/kokoro
cd ~/media/engine
for f in "$@"; do
  n=$(basename $f .json); code=${n%%_*}
  python3 mwi.py specs/$n.json ~/out/$code --reuse-voice > ~/out/final_$code.txt 2>&1
  slug=$(python3 -c "import json;print(json.load(open('specs/$n.json'))['slug'])")
  ffmpeg -v error -y -i ~/out/$code/$slug.mp4 -frames:v 1 -vf scale=270:-1 ~/out/$code/first.png
  echo "$code $(ffprobe -v error -show_entries format=duration -of csv=p=0 ~/out/$code/$slug.mp4)" >> ~/out/final_done.txt
done
