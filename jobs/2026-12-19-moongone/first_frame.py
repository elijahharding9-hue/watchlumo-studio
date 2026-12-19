import sys,math,random
sys.path.insert(0,'/home/claude/kit')
import cairocffi as cairo
from bro import W,H,H_,ME,person
from fx import outline_text
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(s)
def lin(y0,y1,*st):
    g=cairo.LinearGradient(0,y0,0,y1)
    for o,h in st:g.add_color_stop_rgb(o,*H_(h))
    return g
c.set_source(lin(0,1290,(0,'#050818'),(.6,'#0c1533'),(1,'#1d2d5c')));c.paint()
random.seed(4)
for i in range(16):   # only a few faint stars, so it isn't "any space video"
    x,y=random.random()*W,random.random()*1050
    c.arc(x,y,random.choice((2,2,3)),0,6.3);c.set_source_rgba(1,1,1,.28);c.fill()
# sea
c.rectangle(0,1290,W,200);c.set_source(lin(1290,1490,(0,'#16244d'),(1,'#0a1230')));c.fill()
for i in range(16):
    y=1305+i*11;x=random.random()*W;c.rectangle(x,y,60+random.random()*160,3);c.set_source_rgba(.6,.7,1,.10);c.fill()
# headland + beach
c.move_to(0,1292);c.line_to(0,1215);c.curve_to(120,1205,220,1250,400,1292);c.close_path();c.set_source_rgb(*H_('#04060f'));c.fill()
c.move_to(0,1470);c.curve_to(350,1430,750,1445,W,1400);c.line_to(W,H);c.line_to(0,H);c.close_path();c.set_source_rgb(*H_('#05070f'));c.fill()
# streetlight + glow
lx,ly,gy=830,985,1660
c.set_source_rgb(*H_('#02030a'));c.set_line_width(16);c.set_line_cap(1);c.move_to(lx+90,gy);c.line_to(lx+90,ly-10);c.curve_to(lx+88,ly-60,lx+40,ly-62,lx,ly-30);c.stroke()
c.move_to(lx-40,ly+14);c.line_to(lx+40,ly+14);c.line_to(590,gy+10);c.line_to(250,gy+10);c.close_path()
g=cairo.LinearGradient(lx,ly,lx-340,gy);g.add_color_stop_rgba(0,1,.72,.3,.5);g.add_color_stop_rgba(1,1,.6,.2,.12);c.set_source(g);c.fill()
g=cairo.RadialGradient(lx,ly+10,5,lx,ly+10,150);g.add_color_stop_rgba(0,1,.75,.35,.45);g.add_color_stop_rgba(1,1,.6,.2,0);c.set_source(g);c.arc(lx,ly+10,150,0,6.3);c.fill()
# lamp = a hooded street lamp, clearly not a moon
c.move_to(lx-22,ly-38);c.line_to(lx+22,ly-38);c.line_to(lx+62,ly+8);c.line_to(lx-62,ly+8);c.close_path();c.set_source_rgb(*H_('#02030a'));c.fill()
c.rectangle(lx-46,ly+8,92,12);c.set_source_rgb(*H_('#ffd98a'));c.fill()
c.save();c.translate(430,gy+5);c.scale(1,.16);g=cairo.RadialGradient(0,0,20,0,0,300);g.add_color_stop_rgba(0,1,.66,.25,.75);g.add_color_stop_rgba(1,1,.6,.2,0);c.set_source(g);c.arc(0,0,300,0,6.3);c.fill();c.restore()
# Jake from behind, orange hoodie lit by the lamp
import numpy as np,cv2
L=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);k=cairo.Context(L)
k.translate(430,gy);k.rotate(math.radians(-2));S=.66;person(k,'kid',ME,0,0,S,'idle','back',dict(L=(10,8,False),R=(10,8,False)))
from styles import Art
from bro import OLC
A=Art(k,5,OLC);A.ell(0,-452*S,80*S,66*S,H_('#ff7a1a'))          # hood hanging down the back, hides the collar
for sg in (-1,1):A.ell(sg*31*S,-13*S,26*S,15*S,H_('#e83a4e'))     # plain heels
L.flush();p=np.ndarray((H,W,4),np.uint8,L.get_data()).astype(np.float32);al=p[:,:,3].copy()
m=np.float32([[1,0,-11],[0,1,9]]);rim=np.clip(al-cv2.warpAffine(al,m,(W,H)),0,255)/255;rim=cv2.GaussianBlur(rim,(0,0),1.5)[...,None]
p[:,:,:3]*=np.array([.50,.40,.46]);w=np.array([90,190,255],np.float32)
p[:,:,:3]=p[:,:,:3]*(1-rim)+w*rim*(al[...,None]/255)
q=np.clip(p,0,255).astype(np.uint8).copy();c.set_source_surface(cairo.ImageSurface.create_for_data(memoryview(q).cast('B'),cairo.FORMAT_ARGB32,W,H,W*4));c.paint()
outline_text(c,'THE MOON',540,600,186,'#ffffff',16);outline_text(c,'IS GONE',540,790,216,'#ffffff',16)
s.write_to_png('/home/claude/frame/Moon_first_frame.png')
