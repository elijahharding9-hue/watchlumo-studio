cd /home/claude/kit; O=/home/claude/loop; Q=$((9822/8)); E=$(python3 -c "import loopfilm as L;print(int(L.END*30))"); Q=$((E/8))
(python3 loopfilm.py 0 $Q $O/p0.mp4; python3 loopfilm.py $((7*Q)) $E $O/p7.mp4) & (python3 loopfilm.py $Q $((2*Q)) $O/p1.mp4; python3 loopfilm.py $((4*Q)) $((5*Q)) $O/p4.mp4) & wait
cd $O; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy v.mp4; /home/claude/mix.sh $O Christmas_Loop.mp4; ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames,duration -of csv=p=0 Christmas_Loop.mp4
