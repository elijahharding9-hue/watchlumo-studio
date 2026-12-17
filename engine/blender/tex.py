import sys; sys.path.insert(0,'/home/claude/kit')
import cairocffi as cairo, math
from wl2 import head, hand, limb, H_, OL, _path_fill
def surf(w,h): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); return s,cairo.Context(s)
def robe(c,x,top,bot,wid,col,belt=None,legs=None):
    # body robe trapezoid with cel shade
    c.move_to(x-wid*0.55,top); c.curve_to(x-wid*0.75,top+60,x-wid*0.7,bot-40,x-wid*0.62,bot)
    c.line_to(x+wid*0.62,bot); c.curve_to(x+wid*0.7,bot-40,x+wid*0.75,top+60,x+wid*0.55,top)
    c.curve_to(x+wid*0.2,top-18,x-wid*0.2,top-18,x-wid*0.55,top); c.close_path()
    p=c.copy_path(); _path_fill(c,H_(col),7)
    c.save(); c.append_path(p); c.clip(); c.rectangle(x+wid*0.12,top-30,wid,bot-top+60); c.set_source_rgba(0,0,0,0.16); c.fill()
    # collar V
    c.move_to(x-wid*0.18,top-6); c.line_to(x,top+90); c.line_to(x+wid*0.18,top-6); c.set_source_rgb(0.95,0.94,0.9); c.set_line_width(14); c.stroke(); c.restore()
    if belt: c.rectangle(x-wid*0.62,top+(bot-top)*0.48,wid*1.24,26); _path_fill(c,H_(belt),5)
def villager(name,col,exp,acc,skin_hair="#1a1414",beard=False,glasses=False):
    W,H=420,900; s,c=surf(W,H); x=210
    for sg in (-1,1):
        limb(c,x+sg*38,700,x+sg*44,860,24,H_("#141414"))
        c.save(); c.translate(x+sg*50,868); c.scale(1,0.5); c.arc(0,0,32,0,6.3); c.restore(); _path_fill(c,H_("#efe8d8"),5)
    robe(c,x,380,720,240,col,belt="#3a2e26")
    for sg in (-1,1):
        limb(c,x+sg*112,410,x+sg*128,600,44,H_(col)); hand(c,x+sg*130,612,24,math.pi/2)
    head(c,x,250,150,exp,skin_hair,0,glasses)
    if acc=="straw":
        c.move_to(x-200,150); c.line_to(x,70); c.line_to(x+200,150); c.curve_to(x+100,168,x-100,168,x-200,150); c.close_path(); _path_fill(c,H_("#d9b56a"),7)
    elif acc=="band":
        c.rectangle(x-150,170,300,40); c.set_source_rgb(0.95,0.93,0.86); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(6); c.stroke()
        c.rectangle(x-150,182,300,10); c.set_source_rgb(0.2,0.2,0.25); c.fill()
    elif acc=="knot":
        c.arc(x,92,38,0,6.3); _path_fill(c,H_("#141010"),6)
    if beard:
        c.move_to(x-105,330); c.curve_to(x-95,450,x+95,450,x+105,330); c.curve_to(x+50,375,x-50,375,x-105,330); _path_fill(c,(0.97,0.97,0.97),6)
    s.write_to_png(f"/home/claude/bt/tex/{name}.png")
V=[("v1","#4f6b45","neutral","straw"),("v2","#6b5440","neutral","band"),("v3","#55606e","neutral","knot"),("v4","#7a6a50","neutral","band"),("v5","#8a6e3c","neutral","straw"),("v6","#4a5a6a","neutral","knot")]
for n,col,e,a in V:
    villager(n,col,e,a,beard=(n=="v2"),glasses=(n=="v6"))
    villager(n+"s",col,"shocked",a,beard=(n=="v2"),glasses=(n=="v6"))
# samurai body (no right arm), lunge, facing right
W,H=900,1000; s,c=surf(W,H); x=420
limb(c,x-40,620,x-230,930,40,H_("#8d8f94")); limb(c,x+40,620,x+230,930,40,H_("#8d8f94"))
for fx in (x-250,x+250):
    c.save(); c.translate(fx,945); c.scale(1,0.45); c.arc(0,0,44,0,6.3); c.restore(); _path_fill(c,H_("#efe8d8"),6)
c.move_to(x-130,620); c.line_to(x-260,860); c.line_to(x-40,700); c.line_to(x,640); c.line_to(x+40,700); c.line_to(x+260,860); c.line_to(x+130,620); c.close_path(); _path_fill(c,H_("#8d8f94"),7)
robe(c,x,330,690,250,"#25262b",belt="#6b2a2a")
limb(c,x-118,360,x-170,540,48,H_("#25262b")); hand(c,x-176,556,26,1.9)
head(c,x,200,150,"angry","#111111",0.6)
c.arc(x+10,42,40,0,6.3); _path_fill(c,H_("#111111"),6)
s.write_to_png("/home/claude/bt/tex/sam_body.png")
# arm + sword: shoulder at (60,60), pointing right
W,H=1000,140; s,c=surf(W,H)
limb(c,60,70,280,70,52,H_("#25262b")); hand(c,300,70,30,0)
c.move_to(330,58); c.line_to(950,48); c.line_to(985,62); c.line_to(950,80); c.line_to(330,82); c.close_path(); _path_fill(c,(0.86,0.88,0.92),5)
c.rectangle(305,52,30,38); _path_fill(c,H_("#c9a040"),4)
s.write_to_png("/home/claude/bt/tex/sam_arm.png")
# swoosh arc
W,H=1000,1000; s,c=surf(W,H)
for i in range(40):
    a0=-1.9+i*0.06; c.arc(500,500,420,a0,a0+0.07); c.set_line_width(70*(i/40)); c.set_source_rgba(1,1,1,0.9*i/40); c.stroke()
s.write_to_png("/home/claude/bt/tex/swoosh.png")
# clouds
W,H=800,300; s,c=surf(W,H)
for (cx,cy,r) in [(220,190,100),(380,140,130),(540,180,105),(650,210,70),(120,220,60)]: c.arc(cx,cy,r,0,6.3); c.set_source_rgb(1,0.97,0.93); c.fill()
c.rectangle(80,210,640,70); c.fill(); s.write_to_png("/home/claude/bt/tex/cloud.png")
print("ok")
# ---- samurai poses (body without sword arm). returns shoulder px
import json
def sam_pose(name,drop,spread,lean,back_arm=(-170,540)):
    W,H=900,1000; s,c=surf(W,H); x=450; fy=945
    hipy=620+drop; hx=x
    # legs: front (right) bent knee, back (left) straight-ish
    kneeF=(hx+spread*0.55,hipy+ (fy-hipy)*0.45); footF=(hx+spread,fy)
    footB=(hx-spread*1.05,fy)
    for a,b in ((( hx-35,hipy),footB),((hx+35,hipy),kneeF),(kneeF,footF)):
        limb(c,a[0],a[1],b[0],b[1],44,H_("#8d8f94"))
    # hakama flare
    c.move_to(hx-130,hipy-10); c.line_to(footB[0]+40,fy-90); c.line_to(hx,hipy+60); c.line_to(kneeF[0]+60,kneeF[1]+30); c.line_to(hx+130,hipy-10); c.close_path(); _path_fill(c,H_("#8d8f94"),7)
    for fx in (footB[0]-10,footF[0]+14):
        c.save(); c.translate(fx,fy); c.scale(1,0.45); c.arc(0,0,44,0,6.3); c.restore(); _path_fill(c,H_("#efe8d8"),6)
    c.save(); c.translate(hx,hipy); c.rotate(math.radians(lean)); c.translate(-hx,-hipy)
    top=hipy-290
    robe(c,hx,top,hipy+70,190,"#25262b",belt="#6b2a2a")
    limb(c,hx-92,top+30,hx-92+back_arm[0]*0.3,top+30+back_arm[1]*0.35,48,H_("#25262b")); hand(c,hx-92+back_arm[0]*0.3,top+30+back_arm[1]*0.35+14,26,1.9)
    head(c,hx+8,top-130,150,"angry","#111111",0.7)
    c.arc(hx+18,top-288,40,0,6.3); _path_fill(c,H_("#111111"),6)
    sx,sy=c.user_to_device(hx+86,top+40)
    c.restore(); s.write_to_png(f"/home/claude/bt/tex/{name}.png"); return (sx,sy)
P={}
P["ready"]=sam_pose("sam_ready",0,150,0)
P["wind"]=sam_pose("sam_wind",40,190,-10,(-120,500))
P["lunge"]=sam_pose("sam_lunge",150,300,16,(-260,380))
json.dump(P,open("/home/claude/bt/tex/poses.json","w"))
# lantern texture-free; shoji
W,H=256,256; s,c=surf(W,H); c.set_source_rgb(0.93,0.88,0.75); c.paint(); c.set_source_rgb(0.25,0.15,0.1); c.set_line_width(10)
for i in range(0,257,64): c.move_to(i,0); c.line_to(i,256); c.move_to(0,i); c.line_to(256,i)
c.stroke(); s.write_to_png("/home/claude/bt/tex/shoji.png")
