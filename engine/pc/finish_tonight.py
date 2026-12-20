import sys,json,math; sys.path.insert(0,'/home/claude/kit')
import cairocffi as cairo, numpy as np, cv2, glob, subprocess
from fx import outline_text
from bro import whoosh, pop, ding, thud, place, SR, write_wav
W,H=1080,1920; FPS=24; END=975/24
J='/home/claude/watchlumo-studio/jobs/2026-12-23-moontonight/'
words=[w for w in json.load(open(J+'words_raw.json')) if not w[0].startswith('[')]
caps=[]; i=0
while i<len(words):
    w,a,b=words[i]
    if i+1<len(words) and w[-1] not in ",.?!" and len(w)+len(words[i+1][0])<13:
        w2,a2,b2=words[i+1]; caps.append([a,b2,w+" "+w2]); i+=2
    else: caps.append([a,b,w]); i+=1
for j in range(len(caps)-1): caps[j][1]=caps[j+1][0]
caps[-1][1]=END
KEY=("Tonight","biggest","moon","nine","window","east","rooftops","ridiculous","thumb","gigantic","crazy","closer","seventeen","eighty","phones","bulbs","same","twenty","bigger","dragging","outside")
CUTS=[23,43,88,152,222,299,395,561,626,743,835,921]
labels=[(0.05,0.9,"TONIGHT","#ffd23f"),(0.9,1.75,"NOT TOMORROW","#ffffff"),(2.7,3.6,"BIGGEST IN 9 YEARS","#ffd23f"),(6.9,7.9,"NO TELESCOPE","#ff6b5b"),
 (8.0,9.2,"JUST A WINDOW","#ffffff"),(10.2,12.4,"LOOK EAST AT SUNSET","#ffd23f"),(13.0,16.4,"LOW = LOOKS HUGE","#ffffff"),(17.9,23.3,"THE THUMB TEST","#ffd23f"),
 (26.0,30.9,"CLOSEST SINCE 1787","#ffd23f"),(33.1,34.7,"SAME MOON","#ffffff"),(35.0,38.3,"NEXT BIGGER: 2028","#ff6b5b"),(38.4,END,"WHO ARE YOU BRINGING?","#ffd23f")]
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def label(c,txt,col,t,a):
    k=min(1,(t-a)/0.12); c.save(); c.translate(W/2,250); c.scale(0.8+0.2*k,0.8+0.2*k)
    c.select_font_face("Poppins",0,1); c.set_font_size(78); e=c.text_extents(txt); w=e[2]+70
    c.rectangle(-w/2,-70,w,120); c.set_source_rgba(0.08,0.1,0.25,0.92); c.fill(); c.restore()
    outline_text(c,txt,W/2,250,78,col,8)
def red_x(c,x,y,s,k):
    if k<=0: return
    c.set_line_cap(1)
    for (ax,ay,bx,by),kk in (((-1,-1,1,1),min(1,k*2)),((1,-1,-1,1),max(0,min(1,k*2-1)))):
        if kk<=0: continue
        ex,ey=ax+(bx-ax)*kk,ay+(by-ay)*kk
        for w_,col in ((44,(0.08,0.05,0.1)),(28,(0.92,0.15,0.15))):
            c.move_to(x+ax*s,y+ay*s); c.line_to(x+ex*s,y+ey*s); c.set_line_width(w_); c.set_source_rgb(*col); c.stroke()
def rrect(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-1.57,0); c.arc(x+w-r,y+h-r,r,0,1.57); c.arc(x+r,y+h-r,r,1.57,3.14); c.arc(x+r,y+r,r,3.14,4.71); c.close_path()
def stroke_fill(c,col,lw=8):
    c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(0.07,0.06,0.09); c.set_line_width(lw); c.stroke()
SKIN=(0.98,0.8,0.65)
def hand(c,tx,ty,sc=3.0):
    c.save(); c.translate(tx,ty); c.scale(sc,sc)
    rrect(c,90,330,260,900,120); stroke_fill(c,(0.91,0.47,0.18),9)          # sleeve (orange hoodie)
    rrect(c,-10,150,330,260,110); stroke_fill(c,SKIN,9)                        # fist
    for i in range(3): c.move_to(60+i*80,170); c.line_to(60+i*80,230); c.set_source_rgba(0.5,0.3,0.2,0.6); c.set_line_width(6); c.stroke()
    rrect(c,-70,-60,140,260,70); stroke_fill(c,SKIN,9)                          # thumb up
    rrect(c,-40,-40,80,70,30); stroke_fill(c,(1,0.88,0.82),5)                    # nail
    c.restore()
def phone(c,x,y):
    rrect(c,x-80,y-140,160,280,26); stroke_fill(c,(0.12,0.12,0.16),8); rrect(c,x-62,y-112,124,210,10); c.set_source_rgb(0.35,0.6,1); c.fill()
def bulb(c,x,y):
    c.arc(x,y-30,95,0,6.3); stroke_fill(c,(1,0.93,0.45),8); rrect(c,x-50,y+55,100,80,12); stroke_fill(c,(0.7,0.72,0.75),8)
mx,my,mr=540,930,200
subprocess.run(['ffmpeg','-v','error','-y','-i',J+'raw.mp3','-af','apad','-t',str(END),'-ar','48000','-ac','1','/tmp/vo_tn.wav'])
buf=np.zeros(int((END+1)*SR))
for f in CUTS: place(buf,(f-1)/FPS-0.12,whoosh(0.35),0.09)
for a,b,t,cc in labels: place(buf,a+0.02,pop(),0.2)
for t in (6.95,31.0,31.85): place(buf,t,thud(),0.3)
for j in range(6): place(buf,(640+j*9)/FPS,pop(),0.1)
for t,fq in ((2.7,1568),(21.9,1760),(29.9,2093),(37.2,1568)): place(buf,t,ding(fq,0.9),0.24)
write_wav('/tmp/sfx_tn.wav',buf[:int(END*SR)])
fs=sorted(glob.glob('/home/claude/mt/tnframes/f*.jpg'))[:975]
out='/home/claude/Moon Tonight.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/tmp/vo_tn.wav','-i','/tmp/sfx_tn.wav',
  '-filter_complex','[1:a]loudnorm=I=-14:TP=-1.5[v];[2:a]volume=0.6[s];[v][s]amix=inputs=2:normalize=0,alimiter=limit=0.8[a]',
  '-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest',out],stdin=subprocess.PIPE)
for i,f in enumerate(fs):
    im=cv2.imread(f); t=i/FPS
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    if 6.9<=t<7.9: red_x(c,400,900,230,(t-6.95)/0.3)
    if 17.9<=t<23.4:
        rise=ease((t-17.9)/0.7); over=ease((t-21.1)/0.6)
        tx=mx+mr+260-(mr+260)*over; ty=my-20+(H+700-my)*(1-rise)
        hand(c,tx,ty)
    if 30.95<=t<34.7:
        phone(c,330,1250); red_x(c,330,1250,150,(t-31.0)/0.3)
        if t>=31.85: bulb(c,750,1250); red_x(c,750,1250,150,(t-31.9)/0.3)
    for a,b,txt,col in labels:
        if a<=t<b: label(c,txt,col,t,a)
    for a,b,txt in caps:
        if a<=t<b:
            k=min(1,(t-a)/0.08); sz=int(84*(0.85+0.15*k))
            outline_text(c,txt,W/2,H*0.72,sz,"#ffd23f" if any(x.lower() in txt.lower() for x in KEY) else "#ffffff",10)
    s.flush(); o=np.ndarray((H,W,4),np.uint8,s.get_data()); al=o[:,:,3:4]/255.0
    im=(o[:,:,:3]+im*(1-al)).astype(np.uint8); p.stdin.write(im.tobytes())
p.stdin.close(); p.wait(); print("ok",len(fs))
