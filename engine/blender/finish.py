import sys; sys.path.insert(0,'/home/claude/kit')
import cairocffi as cairo, numpy as np, cv2, glob, subprocess
from fx import outline_text
W,H=720,1280
caps=[(0,0.9,"This samurai"),(0.9,1.8,"could cut"),(1.8,3.0,"anything")]
fs=sorted(glob.glob('/home/claude/bt/frames/f*.png'))
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','/home/claude/bt/ours.mp4'],stdin=subprocess.PIPE)
for i,f in enumerate(fs):
    im=cv2.resize(cv2.imread(f),(W,H),interpolation=cv2.INTER_CUBIC); t=i/24
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    for a,b,txt in caps:
        if a<=t<b: outline_text(c,txt,W/2,H*0.70,46,"#ffffff",6)
    s.flush(); o=np.ndarray((H,W,4),np.uint8,s.get_data()); al=o[:,:,3:4]/255.0
    im=(o[:,:,:3]+im*(1-al)).astype(np.uint8); p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
F="/mnt/user-data/uploads/f625c65a-the-samurai-who-can-cut-everything-1280-ytshorts.savetube.me.mp4"
subprocess.run(['ffmpeg','-v','error','-y','-i',F,'-i','/home/claude/bt/ours.mp4','-filter_complex',
 "[0:v]trim=0:3,setpts=PTS-STARTPTS,fps=24,scale=720:1280,drawtext=text='THEIRS':x=20:y=20:fontsize=44:fontcolor=white:box=1:boxcolor=black@0.6[a];[1:v]drawtext=text='OURS':x=20:y=20:fontsize=44:fontcolor=white:box=1:boxcolor=black@0.6[b];[a][b]hstack,scale=1080:-2[v]",
 '-map','[v]','-c:v','libx264','-crf','20','-preset','veryfast','-an','/home/claude/Style Compare AI Background.mp4'])
print("done")
