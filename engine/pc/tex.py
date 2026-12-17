import sys; sys.path.insert(0,'/home/claude/kit'); sys.path.insert(0,'/home/claude/bt')
import cairocffi as cairo, math
from wl2 import head, hand, limb, H_, OL, _path_fill
T="/home/claude/mt/tex/"
def surf(w,h): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); return s,cairo.Context(s)
def coat(c,x,top,bot,wid,col):
    c.move_to(x-wid*0.5,top); c.curve_to(x-wid*0.68,top+60,x-wid*0.62,bot-40,x-wid*0.56,bot); c.line_to(x+wid*0.56,bot)
    c.curve_to(x+wid*0.62,bot-40,x+wid*0.68,top+60,x+wid*0.5,top); c.curve_to(x+wid*0.2,top-16,x-wid*0.2,top-16,x-wid*0.5,top); c.close_path()
    p=c.copy_path(); _path_fill(c,H_(col),7); c.save(); c.append_path(p); c.clip()
    c.rectangle(x+wid*0.1,top-30,wid,bot-top+60); c.set_source_rgba(0,0,0,0.18); c.fill()
    c.move_to(x,top+10); c.line_to(x,bot); c.set_source_rgba(0,0,0,0.35); c.set_line_width(5); c.stroke()
    for by in (top+90,top+170,top+250): c.arc(x+14,by,7,0,6.3); c.set_source_rgb(*OL); c.fill()
    c.restore()
def scarf(c,x,y,col):
    c.move_to(x-95,y-10); c.curve_to(x-60,y+28,x+60,y+28,x+95,y-10); c.line_to(x+90,y+22); c.curve_to(x+50,y+55,x-50,y+55,x-90,y+22); c.close_path(); _path_fill(c,H_(col),6)
    c.rectangle(x+30,y+20,38,120); _path_fill(c,H_(col),6)
    for i in range(3): c.move_to(x+30,y+60+i*25); c.line_to(x+68,y+60+i*25); c.set_source_rgba(1,1,1,0.5); c.set_line_width(6); c.stroke()
def beanie(c,x,y,r,col,pom=True):
    c.move_to(x-r*1.0,y-r*0.1); c.curve_to(x-r*1.0,y-r*1.3,x+r*1.0,y-r*1.3,x+r*1.0,y-r*0.1); c.close_path(); _path_fill(c,H_(col),r*0.06)
    c.rectangle(x-r*1.02,y-r*0.32,r*2.04,r*0.3); _path_fill(c,(0.95,0.95,0.95),r*0.05)
    if pom: c.arc(x,y-r*1.05,r*0.22,0,6.3); _path_fill(c,(0.97,0.97,0.97),r*0.05)
def person(name,coatc,scarfc,hat,exp,arms="down",look=0,hair="#2a1f1a",legc="#1d2230",kid=False,up=0.0):
    W,H=640,920; s,c=surf(W,H); x=300
    top,bot=380,700
    for sg in (-1,1):
        limb(c,x+sg*36,690,x+sg*42,860,26,H_(legc))
        c.save(); c.translate(x+sg*48,868); c.scale(1,0.5); c.arc(0,0,34,0,6.3); c.restore(); _path_fill(c,H_("#3a2a22"),5)
    coat(c,x,top,bot,230,coatc)
    def arm(ang,sg,lift=False):
        ax=x+sg*100; ay=top+30; L=200
        hx=ax+math.sin(math.radians(ang))*L*sg; hy=ay+math.cos(math.radians(ang))*L
        limb(c,ax,ay,hx,hy,46,H_(coatc)); hand(c,hx,hy,25,math.radians(90-ang*sg))
    if arms=="down": arm(14,-1); arm(14,1)
    elif arms=="point": arm(14,-1); arm(118,1)
    elif arms=="cheeks":   # hands at chest, not face
        arm(40,-1); arm(40,1)
    scarf(c,x,top-5,scarfc)
    head(c,x,250,150,exp,hair,look,up=up)
    if hat=="beanie": beanie(c,x,250-70,150,scarfc)
    elif hat=="hood":
        pass
    s.write_to_png(T+name+".png")
C=[("p1","#2f5d8a","#d33a2c","beanie","shocked","down",0.6),("p2","#7a3b2e","#e8c547","beanie","happy","point",0.8),("p3","#3f6b3f","#ffffff","none","shocked","cheeks",0.4),
   ("p4","#5b4a7a","#d33a2c","beanie","happy","down",0.5),("p5","#8a6a3a","#2f5d8a","beanie","shocked","down",0.7),("p6","#2b2b33","#e8c547","none","happy","cheeks",0.6)]
for n,co,sc_,h,e,a,l in C:
    person(n,co,sc_,h,"neutral","down",0.0,up=0.8); person(n+"s",co,sc_,h,e,a,l,up=0.8)
# main kid: orange hoodie + scarf, look up/shocked + pointing
person("kid","#e8772e","#d33a2c","none","neutral","down",0.0)
person("kids","#e8772e","#d33a2c","none","shocked","point",0.8,up=0.8)
person("kidup","#e8772e","#d33a2c","none","shocked","down",0.0,up=1.0)
person("kidlook","#e8772e","#d33a2c","none","happy","cheeks",0.0)
# moon texture (detailed)
import random; random.seed(11)
W=2048; s,c=surf(W,W); R=1000
g=cairo.RadialGradient(W/2-200,W/2-200,0,W/2,W/2,R); g.add_color_stop_rgb(0,0.97,0.95,0.88); g.add_color_stop_rgb(1,0.78,0.75,0.68)
c.arc(W/2,W/2,R,0,6.3); c.set_source(g); c.fill_preserve(); c.save(); c.clip()
for (mx,my,mr) in [(820,760,260),(1200,640,200),(1260,1120,300),(860,1300,170),(620,1080,140),(1440,860,120),(1000,1000,120)]:
    for j in range(6): c.arc(mx+random.uniform(-60,60),my+random.uniform(-60,60),mr*random.uniform(0.6,1.0),0,6.3); c.set_source_rgba(0.45,0.44,0.43,0.22); c.fill()
for i in range(260):
    x=random.uniform(100,1950); y=random.uniform(100,1950); r=random.choice([6,8,10,14,18,26,40,60])*random.uniform(0.7,1.3)
    c.arc(x,y,r,0,6.3); c.set_source_rgba(0.38,0.37,0.36,0.35); c.fill()
    c.arc(x-r*0.15,y-r*0.15,r*0.85,0,6.3); c.set_source_rgba(0.98,0.97,0.93,0.25); c.fill()
c.restore(); c.arc(W/2,W/2,R,0,6.3); c.set_source_rgba(0.1,0.1,0.15,0.0); c.fill()
s.write_to_png(T+"moon.png")
# dashed NORMAL ring
s,c=surf(1024,1024); c.arc(512,512,480,0,6.3); c.set_dash([40,28]); c.set_line_width(18); c.set_source_rgba(1,1,1,0.95); c.stroke(); s.write_to_png(T+"ring.png")
# calendar pages
for yr in range(2018,2027):
    s,c=surf(800,1000); c.rectangle(10,40,780,950); c.set_source_rgb(0.98,0.97,0.94); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(10); c.stroke()
    c.rectangle(10,40,780,230); c.set_source_rgb(0.82,0.16,0.14); c.fill()
    for hx in (220,580): c.arc(hx,40,22,0,6.3); c.set_source_rgb(0.3,0.3,0.32); c.fill()
    c.select_font_face("DejaVu Sans",0,1); c.set_font_size(150); ex=c.text_extents(str(yr)); c.move_to(400-ex[2]/2-ex[0],230); c.set_source_rgb(1,1,1); c.show_text(str(yr))
    c.set_font_size(70); t="DECEMBER"; ex=c.text_extents(t); c.move_to(400-ex[2]/2,360); c.set_source_rgb(0.15,0.15,0.18); c.show_text(t)
    c.set_font_size(48)
    for d in range(1,32):
        col=(d-1)%7; row=(d-1)//7; x=90+col*100; y=450+row*105
        if d==24 and yr==2026:
            c.arc(x+22,y-16,44,0,6.3); c.set_source_rgb(0.85,0.15,0.12); c.set_line_width(8); c.stroke()
        c.move_to(x,y); c.set_source_rgb(0.2,0.2,0.24); c.show_text(str(d))
    s.write_to_png(T+f"cal{yr}.png")
# glow
s,c=surf(512,512); g=cairo.RadialGradient(256,256,60,256,256,256); g.add_color_stop_rgba(0,1,0.95,0.8,0.6); g.add_color_stop_rgba(1,1,0.95,0.8,0); c.set_source(g); c.paint(); s.write_to_png(T+"glow.png")
print("ok")
