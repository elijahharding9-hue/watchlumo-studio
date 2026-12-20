#!/bin/bash
# full.sh <name> <Out_Name.mp4>: render 4 parts in parallel, join, mix, thumb, tail check.
cd /home/claude/kit; N=$1; O=/home/claude/$N; E=$(python3 -c "import $N;print(int($N.END*30))"); Q=$((E/4)); rm -f $O/p?.mp4 $O/l.txt
for i in 0 1 2 3; do a=$((i*Q)); b=$(((i+1)*Q)); [ $i = 3 ] && b=$E; python3 $N.py $a $b $O/p$i.mp4 & echo "file p$i.mp4" >> $O/l.txt; done; wait
python3 $N.py sfx $O/fx.wav; python3 $N.py thumb $O/thumb.jpg; cd $O; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy v.mp4; /home/claude/mix.sh $O $2; ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 $2
