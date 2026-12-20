#!/bin/bash
S=~/media/engine/specs
while [ "$(grep -c '^G' ~/out/final_done.txt 2>/dev/null)" -lt 14 ]; do sleep 20; done
bash ~/media/runs/2026-12-20/render_final.sh $S/G53_*.json $S/D22_*.json $S/D23_*.json
echo QUEUE3_DONE >> ~/out/final_done.txt
