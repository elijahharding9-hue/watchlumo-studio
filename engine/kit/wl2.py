"""WatchLumo v2 character: big white round head, thick outline, cel shading, skinny black legs."""
import cairocffi as cairo, math
def H_(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
OL=(0.07,0.06,0.09)
def _path_fill(c,col,lw,shade=None):
    c.set_source_rgb(*col); c.fill_preserve()
    c.set_source_rgb(*OL); c.set_line_width(lw); c.stroke()
def head(c,x,y,r,exp="neutral",hair="#2a1f1a",look=0,glasses=False):
    # shadow under head
    c.save(); c.translate(x,y)
    c.save(); c.scale(1,1.06); c.arc(0,0,r,0,6.2832); c.restore(); c.clip_preserve() if False else None
    c.new_path(); c.save(); c.scale(1,1.06); c.arc(0,0,r,0,6.2832); c.restore()
    c.set_source_rgb(0.98,0.98,0.99); c.fill_preserve(); c.save(); c.clip()
    c.set_source_rgba(0.6,0.62,0.72,0.15); c.arc(r*0.35,r*0.55,r*1.05,0,6.2832); c.fill()   # cel shade lower-right
    c.restore()
    c.save(); c.scale(1,1.06); c.arc(0,0,r,0,6.2832); c.restore(); c.set_source_rgb(*OL); c.set_line_width(r*0.075); c.stroke()
    # hair: cap on top
    c.move_to(-r*0.98,-r*0.05); c.curve_to(-r*1.0,-r*1.2,r*1.0,-r*1.25,r*0.98,-r*0.1)
    c.curve_to(r*0.7,-r*0.55,r*0.2,-r*0.45,-r*0.1,-r*0.62); c.curve_to(-r*0.4,-r*0.4,-r*0.8,-r*0.45,-r*0.98,-r*0.05); c.close_path()
    _path_fill(c,H_(hair),r*0.06)
    ex=look*r*0.06; ey=r*0.08; sep=r*0.36; er=r*0.17
    for sx in (-1,1):
        X=sx*sep+ex
        if exp in ("tired","annoyed"):
            c.arc(X,ey,er,0,6.2832); c.set_source_rgb(1,1,1); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(r*0.05); c.stroke()
            c.rectangle(X-er,ey-er,2*er,er*0.95); c.set_source_rgb(0.98,0.98,0.99); c.fill()
            c.move_to(X-er*1.05,ey-er*0.05); c.line_to(X+er*1.05,ey-er*0.05); c.set_line_width(r*0.06); c.set_source_rgb(*OL); c.stroke()
            c.arc(X+look*er*0.3,ey+er*0.35,er*0.35,0,6.2832); c.fill()
        else:
            big=1.25 if exp=="shocked" else 1.0
            c.arc(X,ey,er*big,0,6.2832); c.set_source_rgb(1,1,1); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(r*0.05); c.stroke()
            pr=er*(0.3 if exp=="shocked" else 0.45)
            c.arc(X+look*er*0.35,ey+er*0.1,pr,0,6.2832); c.fill()
        # brows
        by=ey-er*1.6; tilt={"angry":0.35,"annoyed":0.2,"worried":-0.35,"shocked":-0.1}.get(exp,0)*sx
        c.move_to(X-er*0.9,by+tilt*er); c.line_to(X+er*0.9,by-tilt*er); c.set_line_width(r*0.075); c.set_line_cap(1); c.stroke()
        if glasses:
            c.arc(X,ey,er*1.45,0,6.2832); c.set_line_width(r*0.04); c.stroke()
    my=r*0.55
    c.set_source_rgb(*OL); c.set_line_width(r*0.06)
    if exp=="happy": c.arc(0,my-r*0.08,r*0.2,0.3,math.pi-0.3); c.stroke()
    elif exp=="shocked":
        c.save(); c.translate(0,my); c.scale(1,1.3); c.arc(0,0,r*0.11,0,6.2832); c.restore(); c.set_source_rgb(0.35,0.1,0.12); c.fill_preserve(); c.set_source_rgb(*OL); c.stroke()
    elif exp in ("worried","angry","annoyed"): c.arc_negative(0,my+r*0.14,r*0.15,-0.5,math.pi+0.5); c.stroke()
    else: c.move_to(-r*0.12,my); c.line_to(r*0.12,my); c.stroke()
    c.restore()
def hand(c,x,y,r,ang=0):
    c.save(); c.translate(x,y); c.rotate(ang)
    c.move_to(-r,-r*0.6); c.curve_to(-r,-r*1.1,r*0.7,-r*1.0,r*1.0,-r*0.3); c.curve_to(r*1.5,-r*0.1,r*1.5,r*0.5,r*0.9,r*0.5)
    c.curve_to(r*0.3,r*1.0,-r,r*0.9,-r,r*0.3); c.close_path(); _path_fill(c,(1,1,1),r*0.22); c.restore()
def limb(c,x0,y0,x1,y1,w,col):
    c.move_to(x0,y0); c.line_to(x1,y1); c.set_line_cap(1)
    c.set_source_rgb(*OL); c.set_line_width(w+w*0.5); c.stroke()
    c.move_to(x0,y0); c.line_to(x1,y1); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
def person(c,x,fy,s,exp="neutral",top="#e8772e",legs_col="#151515",hair="#2a1f1a",
           armL=(200,40),armR=(-20,40),step=0.0,look=0,glasses=False,bob=0):
    """x, fy = feet centre. s = scale (1 = ~ 620px tall). arm = (angle_deg from down, length frac). step: walk phase."""
    u=s; y=fy-bob*8*u
    hip=y-170*u; sh=y-400*u; hr=135*u
    # legs
    for k,sg in ((0,-1),(1,1)):
        sw=math.sin(step*6.283+k*math.pi)*28*u if step else 0
        limb(c,x+sg*28*u,hip,x+sg*34*u+sw,y-14*u,22*u,H_(legs_col))
        c.save(); c.translate(x+sg*34*u+sw+sg*12*u,y-8*u); c.scale(1,0.55); c.arc(0,0,30*u,0,6.2832); c.restore()
        _path_fill(c,H_("#f3efe6"),5*u)
    # arms (behind body for back arm)
    def arm(a,sgn):
        ang=math.radians(a[0]); L=190*u*a[1]/40*1.0 if a[1]>5 else 190*u
        ax=x+sgn*78*u; ay=sh+30*u
        hx=ax+math.sin(ang)*190*u*sgn*-1 if False else ax+math.sin(math.radians(a[0]))*190*u
        hy=ay+math.cos(math.radians(a[0]))*190*u
        limb(c,ax,ay,hx,hy,46*u,H_(top)); hand(c,hx,hy,26*u,math.radians(-a[0]+90))
    # torso (hoodie)
    c.move_to(x-95*u,sh); c.curve_to(x-110*u,sh+120*u,x-100*u,hip,x-92*u,hip+20*u); c.line_to(x+92*u,hip+20*u)
    c.curve_to(x+100*u,hip,x+110*u,sh+120*u,x+95*u,sh); c.curve_to(x+40*u,sh-25*u,x-40*u,sh-25*u,x-95*u,sh); c.close_path()
    _path_fill(c,H_(top),6*u)
    c.save(); c.move_to(x-95*u,sh); c.curve_to(x-110*u,sh+120*u,x-100*u,hip,x-92*u,hip+20*u); c.line_to(x+92*u,hip+20*u); c.curve_to(x+100*u,hip,x+110*u,sh+120*u,x+95*u,sh); c.close_path(); c.clip()
    c.rectangle(x+20*u,sh-30*u,120*u,300*u); c.set_source_rgba(0,0,0,0.13); c.fill(); c.restore()
    arm(armL,-1); arm(armR,1)
    head(c,x,sh-hr*0.82,hr,exp,hair,look,glasses)
