#!/bin/bash
export MWI_TTS_DIR=~/kokoro
cd ~/media/engine
for f in "$@"; do
  n=$(basename $f .json); code=${n%%_*}
  python3 mwi.py specs/$n.json ~/out/$code --stills > ~/out/log_$code.txt 2>&1
  echo "$code $(grep -o 'duration [0-9.]*s' ~/out/log_$code.txt | tail -1)" >> ~/out/stills_done.txt
done
