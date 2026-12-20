import sys; sys.path.insert(0,"/home/claude/kit")
from sungone import *
def glow(c,x,y,r0,r1,col,a):
    g=cairo.RadialGradient(x,y,r0,x,y,r1); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(.3,*col,a*.35); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.arc(x,y,r1,0,6.3); c.fill()
def make(out,l1,l2):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_line_join(1)
    sky(c,(0,"#03040c"),(.6,"#0b0d22"),(1,"#2b1a2e"),y1=1330); few_stars(c,26,4,1000,.45)
    x,y,r=540,335,235
    glow(c,x,y,r*.96,r*2.5,(1,.55,.12),.95); c.arc(x,y,r+9,0,6.3); c.set_source_rgb(1,.82,.4); c.fill(); c.arc(x,y,r,0,6.3); c.set_source_rgb(.01,.01,.03); c.fill()
    c.save(); c.translate(0,150)
    P.house(c,150,1330,1.15,"#e2734a"); P.house(c,930,1330,1.15,"#8b6cff"); P.road(c,-150,W+150,1325,1.7)
    c.restore()
    g=cairo.LinearGradient(0,1480,0,H); g.add_color_stop_rgba(0,1,.6,.2,.0); g.add_color_stop_rgba(1,0,0,.05,.55); c.set_source(g); c.rectangle(0,1480,W,500); c.fill()
    def j(k):
        S=.98; person(k,"kid",ME,540,1800,S,"idle","back",dict(L=(16,12,False),R=(16,12,False))); A=Art(k,6,OLC); A.ell(540,1800-452*S,80*S,66*S,H_("#ff7a1a"))
        for sg in (-1,1): A.ell(540+sg*31*S,1800-13*S,26*S,15*S,H_("#e83a4e"))
    c.save(); c.translate(540,1806); c.scale(1,.16); glow(c,0,0,10,330,(0,0,0),.9); c.restore()
    lit(c,j,(.86,.9,.98),(120,215,255,0,9))
    outline_text(c,l1,540,722,168,"#ffffff",30); outline_text(c,l2,540,905,190,"#ffd23f",30)
    s.flush(); im=np.ndarray((H,W,4),np.uint8,s.get_data())[:,:,:3].copy(); cv2.imwrite(out,im,[cv2.IMWRITE_JPEG_QUALITY,93])
make("/home/claude/sungone/Sun_thumbnail.jpg","8 MINUTES","LEFT")
