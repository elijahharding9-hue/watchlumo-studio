import sys; sys.path.insert(0,'/home/claude/kit')
import cairocffi as cairo, numpy as np, cv2, glob, subprocess
from fx import outline_text
from bro import whoosh, pop, ding, thud, place, SR, write_wav
W,H=1080,1920; END=152/24
caps=[(0,0.65,"This Christmas"),(0.65,1.1,"Eve,"),(1.1,1.8,"the biggest"),(1.8,2.4,"full moon"),(2.4,3.0,"in almost"),(3.0,3.65,"nine years"),(3.65,4.3,"is rising."),(4.6,5.1,"Here's why"),(5.1,6.3,"it's so rare.")]
KEY=("biggest","moon","nine","rising","rare","Christmas")
labels=[(0.05,1.1,"CHRISTMAS EVE","#ffd23f"),(1.3,2.4,"BIGGEST IN 9 YEARS","#ffd23f"),(2.5,3.6,"2018 TO 2026","#ffffff"),(5.1,6.3,"WHY SO RARE?","#ffd23f")]
subprocess.run(['ffmpeg','-v','error','-y','-i','/home/claude/watchlumo-studio/jobs/next-moon/raw.mp3','-af','silenceremove=start_periods=1:start_threshold=-40dB,atempo=1.05,apad','-t',str(END),'-ar','48000','-ac','1','/tmp/vo.wav'])
buf=np.zeros(int((END+1)*SR)); np.random.seed(3)
for t in (1.1,2.42,3.62,4.6,5.28): place(buf,t-0.12,whoosh(0.35),0.10)   # cuts
place(buf,1.35,pop(),0.25); place(buf,1.75,ding(1568,0.9),0.22); place(buf,1.85,ding(2093,0.9),0.15)
for j in range(9): place(buf,2.5+j*0.11,pop(),0.12)                       # calendar flips
place(buf,3.55,ding(1760,0.6),0.25); place(buf,3.7,thud(),0.3)
place(buf,5.35,whoosh(1.0),0.14)
write_wav('/tmp/sfx.wav',buf[:int(END*SR)])
def label(c,txt,col,t,a):
    k=min(1,(t-a)/0.12); c.save(); c.translate(W/2,250); c.scale(0.8+0.2*k,0.8+0.2*k)
    c.select_font_face("Poppins",0,1); c.set_font_size(78); e=c.text_extents(txt); w=e[2]+70
    c.rectangle(-w/2,-70,w,120); c.set_source_rgba(0.08,0.1,0.25,0.92); c.fill(); c.restore()
    outline_text(c,txt,W/2,250,78,col,8)
fs=sorted(glob.glob('/home/claude/mt/pcframes/f*.jpg'))
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i','/tmp/vo.wav','-i','/tmp/sfx.wav',
  '-filter_complex','[1:a]loudnorm=I=-14:TP=-1.5[v];[2:a]volume=0.6[s];[v][s]amix=inputs=2:normalize=0,alimiter=limit=0.8[a]',
  '-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','/home/claude/Christmas Moon 3D v3 EEVEE.mp4'],stdin=subprocess.PIPE)
for i,f in enumerate(fs):
    im=cv2.imread(f); t=i/24
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    for a,b,txt,col in labels:
        if a<=t<b: label(c,txt,col,t,a)
    for a,b,txt in caps:
        if a<=t<b:
            k=min(1,(t-a)/0.08); sz=int(84*(0.85+0.15*k))
            outline_text(c,txt,W/2,H*0.72,sz,"#ffd23f" if any(x in txt for x in KEY) else "#ffffff",10)
    s.flush(); o=np.ndarray((H,W,4),np.uint8,s.get_data()); al=o[:,:,3:4]/255.0
    im=(o[:,:,:3]+im*(1-al)).astype(np.uint8); p.stdin.write(im.tobytes())
p.stdin.close(); p.wait(); print("ok",len(fs))
