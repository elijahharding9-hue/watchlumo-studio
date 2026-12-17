import sys; sys.path.insert(0,'/home/claude/kit')
import cairocffi as cairo, math, random, numpy as np, cv2
from wl2 import H_, OL
T="/home/claude/mt/tex/"
def surf(w,h): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); return s,cairo.Context(s)
def txt(c,t,x,y,sz,col=(1,1,1),bold=1,outline=True):
    c.select_font_face("DejaVu Sans",0,bold); c.set_font_size(sz); e=c.text_extents(t)
    c.move_to(x-e[2]/2-e[0],y)
    c.text_path(t)
    if outline: c.set_source_rgb(*OL); c.set_line_width(sz*0.16); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()
def label_card(name,t,col=(1,1,1),w=900,h=260,sz=150):
    s,c=surf(w,h); txt(c,t,w/2,h*0.72,sz,col); s.write_to_png(T+name+".png")
for n,t,col in [("lab_close","CLOSE",(0.3,1,0.4)),("lab_far","FAR",(1,0.4,0.35)),("lab_295","29.5 DAYS",(1,0.85,0.25)),("lab_365","365 DAYS",(0.5,0.8,1)),
                ("lab_jan","JAN",(1,1,1)),("lab_feb","FEB",(1,1,1)),("lab_mar","MAR",(1,1,1)),("lab_apr","APR",(1,1,1)),("lab_may","MAY",(1,1,1)),("lab_east","EAST",(1,0.85,0.3))]:
    label_card(n,t,col)
# earth equirect
H,W=1024,2048; rng=np.random.default_rng(5)
def fbm(sh,oct=6):
    out=np.zeros(sh,np.float32); a=1
    for o in range(oct):
        n=rng.random((4*2**o,8*2**o)).astype(np.float32); n=cv2.resize(n,(sh[1],sh[0]),interpolation=cv2.INTER_CUBIC); out+=n*a; a*=0.5
    return out/out.max()
land=fbm((H,W)); cl=fbm((H,W),5)
img=np.zeros((H,W,3),np.uint8); img[:]=(170,90,25)  # BGR ocean
img[land>0.62]=(60,150,70); img[land>0.72]=(70,120,140)
lat=np.abs(np.linspace(-1,1,H))[:,None].repeat(W,1); img[lat>0.86]=(245,245,245)
m=cl>0.66; img[m]=(img[m]*0.3+255*0.7).astype(np.uint8)
cv2.imwrite(T+"earth.png",img)
# moon equirect (grey craters)
mo=(fbm((H,W),6)*60+150).astype(np.uint8); mo=cv2.cvtColor(mo,cv2.COLOR_GRAY2BGR)
for i in range(220):
    x=int(rng.random()*W); y=int(rng.random()*H); r=int(rng.choice([6,10,16,26,40])); cv2.circle(mo,(x,y),r,(120,120,118),-1); cv2.circle(mo,(x-2,y-2),max(1,r-3),(165,165,160),-1)
cv2.imwrite(T+"moonsphere.png",mo)
# calendar pages
def cal(yr,mark=None,moon=None,name=None,show_year=True):
    s,c=surf(800,1000); c.rectangle(10,40,780,950); c.set_source_rgb(0.98,0.97,0.94); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(10); c.stroke()
    c.rectangle(10,40,780,230); c.set_source_rgb(0.82,0.16,0.14); c.fill()
    for hx in (220,580): c.arc(hx,40,22,0,6.3); c.set_source_rgb(0.3,0.3,0.32); c.fill()
    c.select_font_face("DejaVu Sans",0,1)
    if show_year:
        c.set_font_size(150); e=c.text_extents(str(yr)); c.move_to(400-e[2]/2-e[0],230); c.set_source_rgb(1,1,1); c.show_text(str(yr))
    c.set_font_size(70); t="DECEMBER"; e=c.text_extents(t); c.move_to(400-e[2]/2,360 if show_year else 190); c.set_source_rgb(0.15,0.15,0.18) if show_year else c.set_source_rgb(1,1,1); c.show_text(t)
    c.set_font_size(48)
    for d in range(1,32):
        col=(d-1)%7; row=(d-1)//7; x=90+col*100; y=450+row*105
        if d==mark: c.arc(x+22,y-16,44,0,6.3); c.set_source_rgb(0.85,0.15,0.12); c.set_line_width(8); c.stroke()
        if d==moon:
            g=cairo.RadialGradient(x+22,y-16,0,x+22,y-16,40); g.add_color_stop_rgb(0,1,0.97,0.85); g.add_color_stop_rgb(1,0.85,0.82,0.7)
            c.arc(x+22,y-16,38,0,6.3); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(4); c.stroke(); continue
        c.move_to(x,y); c.set_source_rgb(0.2,0.2,0.24); c.show_text(str(d))
    s.write_to_png(T+(name or f"cal{yr}")+".png")
cal(2026,mark=24,moon=24,name="cal2026m")
for yr in range(2027,2034): cal(yr)
cal(2034,mark=25,moon=25,name="cal2034")
cal(0,name="calgen",show_year=False)
# small moon icon
s,c=surf(256,256); g=cairo.RadialGradient(110,110,0,128,128,120); g.add_color_stop_rgb(0,1,0.98,0.9); g.add_color_stop_rgb(1,0.82,0.8,0.7)
c.arc(128,128,118,0,6.3); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(8); c.stroke()
for (x,y,r) in [(95,100,26),(150,140,32),(110,170,16)]: c.arc(x,y,r,0,6.3); c.set_source_rgba(0.5,0.5,0.5,0.35); c.fill()
s.write_to_png(T+"moonicon.png")
# sunset sky
s,c=surf(1024,2048); g=cairo.LinearGradient(0,0,0,2048)
for p,col in [(0,(0.12,0.1,0.35)),(0.45,(0.55,0.25,0.5)),(0.7,(0.98,0.5,0.3)),(0.85,(1,0.75,0.4)),(1,(1,0.85,0.5))]: g.add_color_stop_rgb(p,*col)
c.rectangle(0,0,1024,2048); c.set_source(g); c.fill(); s.write_to_png(T+"sunsetsky.png")
# red X circle ghost
s,c=surf(1024,1024); c.arc(512,512,480,0,6.3); c.set_dash([30,24]); c.set_line_width(14); c.set_source_rgba(1,0.35,0.3,0.95); c.stroke(); s.write_to_png(T+"circle_red.png")
print("ok")
