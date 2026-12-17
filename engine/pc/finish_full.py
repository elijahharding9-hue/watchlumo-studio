import sys,json; sys.path.insert(0,'/home/claude/kit')
import cairocffi as cairo, numpy as np, cv2, glob, subprocess
from fx import outline_text
from bro import whoosh, pop, ding, thud, place, SR, write_wav
W,H=1080,1920; FPS=24
words=json.load(open('/home/claude/next-moon/words.json'))
END=51.15
# captions: 1-2 words, break on punctuation
caps=[]; i=0
while i<len(words):
    w,a,b=words[i]
    if i+1<len(words) and not w[-1] in ",.?!" and len(w)+len(words[i+1][0])<13:
        w2,a2,b2=words[i+1]; caps.append([a,b2,w+" "+w2]); i+=2
    else: caps.append([a,b,w]); i+=1
for j in range(len(caps)-1): caps[j][1]=caps[j+1][0]
caps[-1][1]=END
KEY=("biggest","moon","nine","rising","rare","Earth","eighteen","Christmas","oval","closer","closest","bigger","brighter","supermoon","twenty","sixty","drift","perfectly","thirty","east","sunset","huge","nine")
CUTS=[25,59,89,111,131,155,215,325,392,585,631,667,789,854,993,1105,1185]
labels=[(0.05,1.0,"CHRISTMAS EVE","#ffd23f"),(1.2,2.4,"BIGGEST IN 9 YEARS","#ffd23f"),(2.5,3.6,"2018 TO 2026","#ffffff"),(5.4,6.4,"WHY SO RARE?","#ffd23f"),
 (6.6,8.9,"ALL THE SAME?","#ffffff"),(9.9,13.5,"CLOSEST SINCE 2018","#ffd23f"),(13.6,16.3,"DEC 24","#ff6b5b"),(16.6,18.8,"NOT A CIRCLE","#ff6b5b"),(19.0,21.9,"IT'S AN OVAL","#ffffff"),
 (22.0,24.3,"CLOSEST POINT","#7CFF8A"),(24.4,26.2,"BIGGER + BRIGHTER","#ffd23f"),(26.3,27.7,"SUPERMOON","#ffd23f"),(28.6,32.8,"29.5 DAYS vs 365","#ffffff"),(33.6,35.5,"THE DATE DRIFTS","#ffffff"),
 (37.3,41.3,"BOTH LINE UP","#ffd23f"),(41.5,46.0,"NEXT: 2034","#ff6b5b"),(46.2,49.3,"LOOK EAST, DEC 23","#ffd23f"),(49.4,51.15,"WILL YOU WATCH?","#ffd23f")]
subprocess.run(['ffmpeg','-v','error','-y','-i','/home/claude/next-moon/vo.wav','-af','apad','-t',str(END),'-ar','48000','-ac','1','/tmp/vo_full.wav'])
buf=np.zeros(int((END+1)*SR)); np.random.seed(3)
for f in CUTS: place(buf,(f-1)/FPS-0.12,whoosh(0.35),0.09)
for a,b,t,c in labels: place(buf,a+0.02,pop(),0.2)
for j in range(9): place(buf,2.5+j*0.13,pop(),0.1)
for j in range(7): place(buf,(1000+j*6)/FPS,pop(),0.1)
for t,fq in ((1.75,1568),(26.75,1760),(40.6,2093),(45.1,1568),(48.1,1320)): place(buf,t,ding(fq,0.9),0.24)
place(buf,40.7,ding(2637,0.9),0.16)
write_wav('/tmp/sfx_full.wav',buf[:int(END*SR)])
def label(c,txt,col,t,a):
    k=min(1,(t-a)/0.12); c.save(); c.translate(W/2,250); c.scale(0.8+0.2*k,0.8+0.2*k)
    c.select_font_face("Poppins",0,1); c.set_font_size(78); e=c.text_extents(txt); w=e[2]+70
    c.rectangle(-w/2,-70,w,120); c.set_source_rgba(0.08,0.1,0.25,0.92); c.fill(); c.restore()
    outline_text(c,txt,W/2,250,78,col,8)
fs=sorted(glob.glob('/home/claude/mt/fullframes/f*.jpg'))
out=sys.argv[1] if len(sys.argv)>1 else '/home/claude/Christmas Moon 3D Full.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/tmp/vo_full.wav','-i','/tmp/sfx_full.wav',
  '-filter_complex','[1:a]loudnorm=I=-14:TP=-1.5[v];[2:a]volume=0.6[s];[v][s]amix=inputs=2:normalize=0,alimiter=limit=0.8[a]',
  '-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest',out],stdin=subprocess.PIPE)
for i,f in enumerate(fs):
    im=cv2.imread(f); t=i/FPS
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    for a,b,txt,col in labels:
        if a<=t<b: label(c,txt,col,t,a)
    for a,b,txt in caps:
        if a<=t<b:
            k=min(1,(t-a)/0.08); sz=int(84*(0.85+0.15*k))
            outline_text(c,txt,W/2,H*0.72,sz,"#ffd23f" if any(x.lower() in txt.lower() for x in KEY) else "#ffffff",10)
    s.flush(); o=np.ndarray((H,W,4),np.uint8,s.get_data()); al=o[:,:,3:4]/255.0
    im=(o[:,:,:3]+im*(1-al)).astype(np.uint8); p.stdin.write(im.tobytes())
p.stdin.close(); p.wait(); print("ok",len(fs))
