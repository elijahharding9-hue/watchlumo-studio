cd /home/claude/kit; O=/home/claude/loop; E=$(python3 -c "import loopfilm as L;print(int(L.END*30))"); Q=$((E/8)); rm -f $O/p?.mp4 $O/l.txt
for i in 0 1 2 3 4 5 6 7; do echo "file p$i.mp4" >> $O/l.txt; done
w(){ for i in $@; do a=$((i*Q)); b=$(((i+1)*Q)); [ $i = 7 ] && b=$E; python3 loopfilm.py $a $b $O/p$i.mp4; done; }
w 0 4 & w 1 5 & w 2 6 & w 3 7 & wait
python3 loopfilm.py sfx $O/fx.wav; cd $O; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy v.mp4; /home/claude/mix.sh $O Christmas_Loop.mp4; ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 Christmas_Loop.mp4; echo DONE
