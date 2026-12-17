import bpy, math, random, sys, os
HERE=os.path.dirname(os.path.abspath(__file__)); T=os.path.join(HERE,"tex")+os.sep
args=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
NF=int(os.environ.get("NF","1228"))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.fps=24; sc.frame_start=1; sc.frame_end=NF
random.seed(7)
def mat(name,col,rough=0.6,emit=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*col,1); b.inputs["Roughness"].default_value=rough
    if emit: b.inputs["Emission Color"].default_value=(*col,1); b.inputs["Emission Strength"].default_value=emit
    return m
def tmat(name,c1,c2,kind="noise",scale=3.0,rough=0.7):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; tc=nt.nodes.new("ShaderNodeTexCoord")
    if kind=="brick":
        t=nt.nodes.new("ShaderNodeTexBrick"); t.inputs["Scale"].default_value=scale; t.inputs["Color1"].default_value=(*c1,1); t.inputs["Color2"].default_value=(*c2,1)
        t.inputs["Mortar"].default_value=(c2[0]*0.45,c2[1]*0.45,c2[2]*0.45,1); t.inputs["Mortar Size"].default_value=0.03; nt.links.new(tc.outputs["Object"],t.inputs["Vector"]); col=t.outputs["Color"]
    else:
        t=nt.nodes.new("ShaderNodeTexWave" if kind=="wave" else "ShaderNodeTexNoise"); t.inputs["Scale"].default_value=scale
        nt.links.new(tc.outputs["Object"],t.inputs["Vector"]); mx=nt.nodes.new("ShaderNodeMix"); mx.data_type="RGBA"
        mx.inputs[6].default_value=(*c1,1); mx.inputs[7].default_value=(*c2,1); nt.links.new(t.outputs["Color"] if kind=="wave" else t.outputs[0],mx.inputs[0]); col=mx.outputs[2]
    nt.links.new(col,b.inputs["Base Color"]); b.inputs["Roughness"].default_value=rough; return m
def box(loc,size,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot); ob=bpy.context.object; ob.scale=(size[0]/2,size[1]/2,size[2]/2)
    bpy.ops.object.transform_apply(scale=True); ob.data.materials.append(m); return ob
def cyl(loc,r,h,m,v=16):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=h,location=(loc[0],loc[1],loc[2]+h/2)); ob=bpy.context.object; ob.data.materials.append(m); return ob
def cone(loc,r1,r2,h,m,v=24):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r1,radius2=r2,depth=h,location=(loc[0],loc[1],loc[2]+h/2)); ob=bpy.context.object; ob.data.materials.append(m); bpy.ops.object.shade_smooth(); return ob
def sph(loc,r,m,sub=2):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=r,location=loc); ob=bpy.context.object; ob.data.materials.append(m); bpy.ops.object.shade_smooth(); return ob
def k(ob,path,f,val): setattr(ob,path,val); ob.keyframe_insert(path,frame=f)
def card(name,tex,tex2=None,height=1.6,loc=(0,0,0),emit=0.55,shadeless=False):
    im=bpy.data.images.load(T+tex); w,h=im.size
    bpy.ops.mesh.primitive_plane_add(size=1,rotation=(math.pi/2,0,0)); ob=bpy.context.object; ob.name=name
    ob.scale=(height*w/h,height,1); bpy.ops.object.transform_apply(scale=True,rotation=True)
    for v in ob.data.vertices: v.co.z+=height/2
    ob.location=loc
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]
    ti=nt.nodes.new("ShaderNodeTexImage"); ti.image=im; col=ti.outputs["Color"]; mixn=None
    if tex2:
        t2=nt.nodes.new("ShaderNodeTexImage"); t2.image=bpy.data.images.load(T+tex2)
        mixn=nt.nodes.new("ShaderNodeMix"); mixn.data_type="RGBA"; nt.links.new(ti.outputs["Color"],mixn.inputs[6]); nt.links.new(t2.outputs["Color"],mixn.inputs[7]); col=mixn.outputs[2]
        ma=nt.nodes.new("ShaderNodeMix"); ma.data_type="FLOAT"; nt.links.new(mixn.inputs[0].links[0].from_socket if mixn.inputs[0].is_linked else ti.outputs["Alpha"],ma.inputs[2]) if False else None
        nt.links.new(ti.outputs["Alpha"],ma.inputs[2]); nt.links.new(t2.outputs["Alpha"],ma.inputs[3]); ALP=ma.outputs[0]; ma_=ma
    else: ALP=ti.outputs["Alpha"]; ma_=None
    nt.links.new(col,b.inputs["Base Color"]); nt.links.new(col,b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=emit
    nt.links.new(ALP,b.inputs["Alpha"]); b.inputs["Roughness"].default_value=0.9
    ob.data.materials.append(m); return ob,mixn,ma_
# ---------- materials
SNOW=mat("snow",(0.85,0.9,1.0),0.6); WIN=mat("win",(1.0,0.72,0.35),0.5,5.0); FRAME=mat("frame",(0.2,0.12,0.08),0.7)
WALLS=[tmat("w1",(0.55,0.16,0.12),(0.4,0.1,0.08),"brick",3.0),tmat("w2",(0.78,0.7,0.55),(0.6,0.52,0.4),"noise",3),tmat("w3",(0.2,0.42,0.45),(0.14,0.3,0.33),"noise",3),tmat("w4",(0.6,0.35,0.2),(0.45,0.24,0.14),"brick",3.0)]
ROOF=tmat("roof",(0.25,0.2,0.22),(0.15,0.12,0.13),"wave",8); DOOR=mat("door",(0.35,0.08,0.06),0.6)
PINE=tmat("pine",(0.05,0.3,0.12),(0.02,0.18,0.07),"noise",4,0.8)
# floor: wet cobbles + snow patches
fl=bpy.data.materials.new("floor"); fl.use_nodes=True; nt=fl.node_tree; b=nt.nodes["Principled BSDF"]; tc=nt.nodes.new("ShaderNodeTexCoord")
br=nt.nodes.new("ShaderNodeTexBrick"); br.inputs["Scale"].default_value=1.6; br.inputs["Mortar Size"].default_value=0.02
br.inputs["Color1"].default_value=(0.16,0.17,0.22,1); br.inputs["Color2"].default_value=(0.12,0.13,0.17,1); br.inputs["Mortar"].default_value=(0.05,0.05,0.07,1); nt.links.new(tc.outputs["Object"],br.inputs["Vector"])
nz=nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=0.5; nz.inputs["Detail"].default_value=6; nt.links.new(tc.outputs["Object"],nz.inputs["Vector"])
ramp=nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].position=0.64; ramp.color_ramp.elements[1].position=0.68; nt.links.new(nz.outputs[0],ramp.inputs[0])
mx=nt.nodes.new("ShaderNodeMix"); mx.data_type="RGBA"; nt.links.new(ramp.outputs[0],mx.inputs[0]); nt.links.new(br.outputs["Color"],mx.inputs[6]); mx.inputs[7].default_value=(0.8,0.85,0.95,1)
nt.links.new(mx.outputs[2],b.inputs["Base Color"])
rr=nt.nodes.new("ShaderNodeMapRange"); rr.inputs[3].default_value=0.05; rr.inputs[4].default_value=0.6; nt.links.new(ramp.outputs[0],rr.inputs[0]); nt.links.new(rr.outputs[0],b.inputs["Roughness"])
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,25,0)); FL=bpy.context.object; FL.name="Floor"; FL.data.materials.append(fl)
# pavements with snow
for sx in (-1,1): box((sx*3.6,25,0.08),(1.4,60,0.16),SNOW)
# ---------- houses on both sides, facing street
def house(x,y,w,h,side,wm):
    d=4; cx=x+side*d/2
    box((cx,y,h/2),(d,w,h),wm)
    rot=(0,0,0)
    # roof: prism along y, snow cap
    bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=1,radius2=0.0,depth=1.4,location=(cx,y,h+0.7),rotation=(0,0,math.pi/4)); r=bpy.context.object
    r.scale=(d*0.8,w*0.78,1); bpy.ops.object.transform_apply(scale=True,rotation=True); r.data.materials.append(SNOW)
    box((cx,y,h+0.04),(d+0.3,w+0.2,0.12),ROOF)
    fx=x+side*(-0.02)
    for wy in (-w*0.27,w*0.27):
        for wz in (1.4,h-1.2):
            if wz<1.0: continue
            box((fx,y+wy,wz),(0.06,0.7,0.85),WIN); box((fx-side*0.02,y+wy,wz),(0.05,0.08,0.85),FRAME); box((fx-side*0.02,y+wy,wz),(0.05,0.7,0.07),FRAME)
            box((fx-side*0.05,y+wy,wz-0.48),(0.18,0.85,0.08),SNOW)
    box((fx,y,0.9),(0.06,0.7,1.8),DOOR)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.22,minor_radius=0.07,location=(fx-side*0.06,y,1.35),rotation=(0,math.pi/2,0)); bpy.context.object.data.materials.append(PINE)
    sph((fx-side*0.08,y,1.13),0.06,mat("bow",(0.9,0.05,0.05),0.5,0.4))
y=1.0
for i in range(8):
    w=random.uniform(3.0,4.0); house(-4.3,y+w/2,w,random.uniform(4.2,6.0),-1,WALLS[i%4]); house(4.3,y+w/2+0.6,w,random.uniform(4.2,6.0),1,WALLS[(i+2)%4]); y+=w+0.15
# string lights zigzag across street
COLS=[(1,0.2,0.15),(0.2,1,0.3),(0.3,0.5,1),(1,0.8,0.2)]
LM=[mat("l%d"%i,c,0.4,8.0) for i,c in enumerate(COLS)]
for j,yy in enumerate([4,9,14,19]):
    for i in range(22):
        t=i/21; x=-4.2+8.4*t; z=4.6-0.9*math.sin(t*math.pi)
        sph((x,yy+0.3*math.sin(t*9),z),0.07,LM[(i+j)%4],1)
# lamp posts
for (x,yy) in [(-3.3,3.5),(3.3,7.5),(-3.3,12),(3.3,16)]:
    cyl((x,yy,0),0.06,3.2,FRAME); sph((x,yy,3.3),0.2,mat("lamp",(1,0.8,0.5),0.4,6.0))
    bpy.ops.object.light_add(type="POINT",location=(x,yy,3.0)); L=bpy.context.object.data; L.energy=120; L.color=(1,0.75,0.45); L.shadow_soft_size=0.3
# christmas tree at end of street
TY=26; TX=3.0
cyl((TX,TY,0),0.3,1.0,FRAME)
for i,(r,z) in enumerate([(2.0,0.8),(1.6,1.9),(1.2,2.9),(0.8,3.8)]): cone((TX,TY,z),r,0.12,1.5,PINE)
for i in range(60):
    a=random.uniform(0,6.28); z=random.uniform(1.0,4.8); r=(2.0-(z-0.8)*0.4)*0.95
    sph((TX+math.cos(a)*r,TY+math.sin(a)*r,z),0.09,LM[i%4],1)
sph((TX,TY,5.4),0.3,mat("star",(1,0.85,0.3),0.4,10))
# moonlight
bpy.ops.object.light_add(type="SUN",rotation=(math.radians(-70),0,0)); S=bpy.context.object.data; S.energy=0.6; S.color=(0.7,0.8,1.0); S.angle=0.05
# sky + stars
wd=bpy.data.worlds.new("w"); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree; bg=nt.nodes["Background"]
lp=nt.nodes.new("ShaderNodeLightPath"); tcw=nt.nodes.new("ShaderNodeTexCoord"); sp=nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tcw.outputs["Window"],sp.inputs[0])
cr=nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color=(0.06,0.08,0.22,1); cr.color_ramp.elements[0].position=0.3; cr.color_ramp.elements[1].color=(0.01,0.015,0.06,1)
nt.links.new(sp.outputs[1],cr.inputs[0])
vor=nt.nodes.new("ShaderNodeTexVoronoi"); vor.inputs["Scale"].default_value=90; vor.feature="F1"; nt.links.new(tcw.outputs["Window"],vor.inputs["Vector"])
st=nt.nodes.new("ShaderNodeMapRange"); st.inputs[1].default_value=0.0; st.inputs[2].default_value=0.04; st.inputs[3].default_value=1.0; st.inputs[4].default_value=0.0; nt.links.new(vor.outputs["Distance"],st.inputs[0])
add=nt.nodes.new("ShaderNodeMix"); add.data_type="RGBA"; add.blend_type="ADD"; nt.links.new(st.outputs[0],add.inputs[0]); nt.links.new(cr.outputs[0],add.inputs[6]); add.inputs[7].default_value=(1,1,1,1)
mw=nt.nodes.new("ShaderNodeMix"); mw.data_type="RGBA"; mw.inputs[6].default_value=(0.04,0.05,0.12,1); nt.links.new(lp.outputs["Is Camera Ray"],mw.inputs[0]); nt.links.new(add.outputs[2],mw.inputs[7]); nt.links.new(mw.outputs[2],bg.inputs[0])
# falling snow
FL_M=mat("flake",(1,1,1),0.5,1.5)
for i in range(260):
    x=random.uniform(-4,4); yy=random.uniform(0,14); z0=random.uniform(0,7)
    ob=sph((x,yy,z0),random.uniform(0.012,0.03),FL_M,1)
    sp_=random.uniform(0.6,1.2)
    zs=[(z0-sp_*f/24)%7 for f in (1,NF)]
    ob.location.z=z0; ob.keyframe_insert("location",index=2,frame=1); ob.location.z=z0-sp_*NF/24; ob.location.x=x+random.uniform(-0.3,0.3); ob.keyframe_insert("location",frame=NF)
    ob.location.z=z0
    if ob.location.z<0: pass

def hide_keys(ob,on_ranges):
    prev=None
    for f in range(1,NF+1):
        on=any(a<=f<=b for a,b in on_ranges)
        if on!=prev: ob.hide_render=not on; ob.keyframe_insert("hide_render",frame=f); prev=on
def centered_card(name,tex,h,loc,emit):
    ob,_,_=card(name,tex,None,h,(0,0,0),emit)
    for v in ob.data.vertices: v.co.z-=h/2
    ob.location=loc; return ob
# ---- MOON (centered), rises, swells in shot 2
moon=centered_card("moon","moon.png",46,(0,95,15),0.9)
mb=moon.active_material.node_tree.nodes["Principled BSDF"]; mb.inputs["Emission Strength"].default_value=1.15
glow=centered_card("glow","glow.png",80,(0,97,15),0.9)
for f,z in ((1,22.0),(154,27.0)):
    k(moon,"location",f,(0,95,z)); k(glow,"location",f,(0,97,z))
for f,sv in ((1,1.0),(24,1.0),(25,0.84),(32,0.84),(44,1.0),(585,1.0),(625,1.3)):
    k(moon,"scale",f,(sv,sv,sv))
ring=centered_card("ring","ring.png",46*0.84*1024/960,(0,93,15),3.0)
cl=ring.constraints.new("COPY_LOCATION"); cl.target=moon; cl.use_y=False
hide_keys(ring,[(29,58)])
# ---- crowd
CROWD=[("p1",-1.9,6.2),("p3",-1.1,7.0),("p4",0.9,6.8),("p5",1.8,6.0),("p6",2.6,7.4),("p2",-2.6,7.6)]
SH=88
for i,(t,x,yy) in enumerate(CROWD):
    ob,mx,ma=card(f"c{i}",t+".png",t+"s.png",1.55,(x,yy,0.16 if abs(x)>2.9 else 0))
    for node in [n for n in (mx,ma) if n]:
        node.inputs[0].default_value=0; node.inputs[0].keyframe_insert("default_value",frame=SH+i)
        node.inputs[0].default_value=1; node.inputs[0].keyframe_insert("default_value",frame=SH+2+i)
    ph=random.uniform(0,6)
    for f in range(1,NF+1,6): ob.location.z=abs(math.sin(f*0.2+ph))*0.02; ob.keyframe_insert("location",index=2,frame=f)
# ---- kid in 3 versions
k1,_,_=card("kid1","kidup.png",None,1.5,(0.4,0.9,0)); hide_keys(k1,[(1,24)])
k2,_,_=card("kid2","kids.png",None,1.5,(-0.9,4.2,0)); hide_keys(k2,[(87,110)])
k3,_,_=card("kid3","kidlook.png",None,1.5,(0,1.6,0)); hide_keys(k3,[(111,130),(1185,1228)])
for f,z in ((1,0),(6,0.05),(12,0),(18,0.05),(24,0)): k(k1,"location",f,(0.4,0.9,z))
for f,z in ((111,0),(114,0.18),(118,0),(122,0.06),(126,0)): k(k3,"location",f,(0,1.6,z))
# ---- calendar set (off to the side)
CX=60
WALL=tmat("wallp",(0.85,0.72,0.55),(0.7,0.55,0.4),"wave",14)
box((CX,1.3,2),(8,0.1,6),WALL); box((CX,0,0),(8,6,0.05),mat("cfloor",(0.35,0.22,0.14),0.5))
pages=[]
for i,yr in enumerate(range(2018,2027)):
    bpy.ops.object.empty_add(location=(CX,1.2-i*0.004,2.15)); hinge=bpy.context.object
    pg,_,_=card(f"cal{yr}",f"cal{yr}.png",None,1.0,(0,0,0),0.35)
    for v in pg.data.vertices: v.co.z-=1.0
    pg.parent=hinge; pg.location=(0,0,0)
    pages.append((yr,hinge))
order=list(reversed(pages))  # front-most is 2018 (last created is 2026 at the front) -> fix depth
for i,(yr,h) in enumerate(pages): h.location.y=1.2-(8-i)*0.004
for i,(yr,h) in enumerate(pages[:-1]):
    f0=int(60+i*3.1); k(h,"rotation_euler",f0,(0,0,0)); k(h,"rotation_euler",f0+3,(math.radians(-100),0,0))
    pg=h.children[0]; pg.hide_render=False; pg.keyframe_insert("hide_render",frame=f0+2); pg.hide_render=True; pg.keyframe_insert("hide_render",frame=f0+3)
bpy.ops.object.light_add(type="AREA",location=(CX+1.2,-1.5,3.2)); A=bpy.context.object; A.data.energy=90; A.data.size=2; A.rotation_euler=(math.radians(55),0,math.radians(25)); A.data.color=(1,0.85,0.65)
# ---- cameras
def camera(name,loc,rot,lens):
    bpy.ops.object.camera_add(location=loc,rotation=rot); c=bpy.context.object; c.name=name; c.data.lens=lens; return c
def track(c,target):
    t=c.constraints.new("TRACK_TO"); t.target=target; t.track_axis="TRACK_NEGATIVE_Z"; t.up_axis="UP_Y"
cA=camera("A",(-0.25,-1.4,0.8),(math.radians(104),0,0),22)
k(cA,"location",1,(-0.25,-1.4,0.8)); k(cA,"location",26,(-0.15,-0.9,0.85))
cA.data.dof.use_dof=True; cA.data.dof.focus_distance=2.4; cA.data.dof.aperture_fstop=4
cB=camera("B",(0,30,9),(0,0,0),70); track(cB,moon)
k(cB.data,"lens",27,30); k(cB.data,"lens",58,36)
cC=camera("C",(CX,-0.6,1.65),(math.radians(90),0,0),35)
k(cC,"location",59,(CX-0.1,-1.0,1.62)); k(cC,"location",86,(CX,-0.75,1.65))
cD=camera("D",(0,-3.0,0.6),(math.radians(93),0,0),24)
k(cD,"rotation_euler",87,(math.radians(93),0,0)); k(cD,"rotation_euler",110,(math.radians(99),0,math.radians(1.5)))
k(cD,"location",87,(0,-3.0,0.6)); k(cD,"location",110,(0.2,-2.2,0.8))
cD.data.dof.use_dof=True; cD.data.dof.focus_distance=7.0; cD.data.dof.aperture_fstop=3.5
cE=camera("E",(0,-0.5,1.15),(math.radians(92),0,0),32)
k(cE,"location",111,(0,-0.6,1.15)); k(cE,"location",126,(0,-0.1,1.18))
cE.data.dof.use_dof=True; cE.data.dof.focus_distance=1.9; cE.data.dof.aperture_fstop=3
cF=camera("F",(0,30,4),(0,0,0),70); track(cF,moon)
k(cF.data,"lens",131,34); k(cF.data,"lens",154,80)
MARKS=[(cA,1),(cB,25),(cC,59),(cD,89),(cE,111),(cF,131)]

hide_keys(moon,[(1,154),(215,1228)]); hide_keys(glow,[(1,154),(215,1228)])
# ===== S7: row of identical moons in the sky (f155-214)
for i,(mn) in enumerate(["jan","feb","mar","apr","may"]):
    x=-6+i*3.0
    mc=centered_card(f"rowmoon{i}","moonicon.png",2.6,(x*0.75,22,7.5),1.4); hide_keys(mc,[(155+i*4,214)])
    lb=centered_card(f"rowlab{i}",f"lab_{mn}.png",0.8,(x*0.75,21.9,5.6),1.6); hide_keys(lb,[(155+i*4,214)])
    for f,sv in ((155+i*4,0.01),(159+i*4,1.15),(162+i*4,1.0)): k(mc,"scale",f,(sv,sv,sv))
cG=camera("G",(-0.8,-1.5,1.2),(math.radians(106),0,math.radians(4)),24)
k(cG,"rotation_euler",155,(math.radians(106),0,math.radians(5))); k(cG,"rotation_euler",214,(math.radians(106),0,math.radians(-5)))
MARKS.append((cG,155))
# ===== SPACE side view (S8/S9 f215-324): Earth + moon getting closer
SX=-80
def uvsphere(loc,r,img,emit=0.0,name="sp"):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=r,location=loc); ob=bpy.context.object; ob.name=name; bpy.ops.object.shade_smooth()
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(T+img)
    nt.links.new(t.outputs[0],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=0.8
    if emit: nt.links.new(t.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=emit
    ob.data.materials.append(m); return ob
earth=uvsphere((SX-2.6,12,3),2.2,"earth.png",0.25,"earth")
smoon=uvsphere((SX+4.5,12,3),0.6,"moonsphere.png",0.35,"smoon")
for f,x in ((215,SX+5.0),(260,SX+5.0),(300,SX+1.4),(324,SX+1.3)): k(smoon,"location",f,(x,12,3))
for f,a in ((215,0),(324,0.6)): k(earth,"rotation_euler",f,(0,0,a))
bpy.ops.object.light_add(type="SUN",location=(SX,0,10),rotation=(math.radians(60),0,math.radians(-50))); sl=bpy.context.object.data; sl.energy=3.0
cH=camera("H",(SX+1.0,-4,3.2),(math.radians(90),0,0),28)
k(cH,"location",215,(SX+1.2,-4.5,3.2)); k(cH,"location",324,(SX+0.2,-2.5,3.1))
MARKS.append((cH,215))
# ===== S10 Dec 24 calendar close (f325-391)
CX3=200
box((CX3,1.3,2),(8,0.1,6),WALL)
pg24,_,_=card("cal24","cal2026m.png",None,1.0,(CX3,1.2,1.15),0.35)
cI=camera("I",(CX3,-1.0,1.65),(math.radians(90),0,0),35)
# day 24 at px (90+2*100+22, 450+3*105-16)=(312,749) -> card coords
dx=(312-400)/1000; dz=1.15+1.0-(749/1000)
k(cI,"location",325,(CX3,-1.0,1.65)); k(cI,"location",391,(CX3+dx,0.35,dz))
bpy.ops.object.light_add(type="AREA",location=(CX3+1.2,-1.5,3.2)); A2=bpy.context.object; A2.data.energy=90; A2.data.size=2; A2.rotation_euler=(math.radians(55),0,math.radians(25)); A2.data.color=(1,0.85,0.65)
MARKS.append((cI,325))
# ===== S11/S12 ORBIT overhead (f392-584)
OX,OY=-80,40
oe=uvsphere((OX,OY,0),1.3,"earth.png",0.3,"oearth")
a_,b_=7.0,5.2; c_=math.sqrt(a_*a_-b_*b_)
DOT=mat("dot",(1,1,1),0.5,2.0); RD=mat("rdot",(1,0.3,0.25),0.5,2.0)
ell=[]; circ=[]
for i in range(70):
    t_=i/70*6.2832
    ell.append(sph((OX-c_+a_*math.cos(t_),OY+b_*math.sin(t_),0),0.07,DOT,1))
    circ.append(sph((OX+5.5*math.cos(t_),OY+5.5*math.sin(t_),0),0.07,RD,1))
for o in ell: hide_keys(o,[(453,584)])
for o in circ: hide_keys(o,[(392,452)])
om=uvsphere((OX,OY,0),0.45,"moonsphere.png",0.5,"omoon"); hide_keys(om,[(392,584)]); hide_keys(oe,[(392,584)])
# moon travels: circle phase (392-452) then ellipse to perigee (453-526), hold near perigee (527-584)
fr=list(range(392,585,2))
for f in fr:
    if f<=452:
        t_=(f-392)/60*3.14; x=OX+5.5*math.cos(t_+1.2); y=OY+5.5*math.sin(t_+1.2)
    elif f<=526:
        t_=3.14+(f-453)/73*3.14; x=OX-c_+a_*math.cos(t_); y=OY+b_*math.sin(t_)
    else:
        t_=6.28+(f-527)/57*0.12; x=OX-c_+a_*math.cos(t_); y=OY+b_*math.sin(t_)
    om.location=(x,y,0); om.keyframe_insert("location",frame=f)
lc=centered_card("lclose","lab_close.png",0.9,(OX-c_+a_+1.9,OY,0.6),1.5); hide_keys(lc,[(475,584)])
lf=centered_card("lfar","lab_far.png",0.9,(OX-c_-a_-1.4,OY,0.6),1.5); hide_keys(lf,[(470,584)])
for ob in (lc,lf): ob.rotation_euler=(math.radians(-50),0,0)
bpy.ops.object.light_add(type="SUN",location=(OX,OY,10),rotation=(0,0,0)); ol=bpy.context.object.data; ol.energy=2.5
cJ=camera("J",(OX,OY-11,13),(math.radians(42),0,0),26)
k(cJ,"location",392,(OX,OY-11,13)); k(cJ,"location",526,(OX+0.5,OY-10,12)); k(cJ,"location",584,(OX+2.5,OY-5,6.5))
k(cJ,"rotation_euler",526,(math.radians(42),0,0)); k(cJ,"rotation_euler",584,(math.radians(48),0,math.radians(-8)))
MARKS.append((cJ,392))
# ===== S12b street moon swells (585-630) -> reuse camera D look
cK=camera("K",(0,-3.0,0.6),(math.radians(97),0,0),24)
k(cK,"location",585,(0.1,-2.6,0.7)); k(cK,"location",630,(0.0,-1.8,0.75))
cK.data.dof.use_dof=True; cK.data.dof.focus_distance=7.0; cK.data.dof.aperture_fstop=4
MARKS.append((cK,585))
# ===== S13 supermoon close (631-666): camera tracking moon
cB2=camera("B2",(0,30,9),(0,0,0),40); track(cB2,moon); k(cB2.data,"lens",631,22); k(cB2.data,"lens",666,28)
MARKS.append((cB2,631))
# ===== S14/S15 RINGS (667-788 spin, 854-992 align)
RX=110
box((RX,14,3),(14,0.2,10),mat("ringbg",(0.08,0.1,0.22),0.8))
GOLD=mat("gold",(1,0.78,0.2),0.3,0.8); RNG1=mat("rng1",(0.95,0.75,0.2),0.4,0.6); RNG2=mat("rng2",(0.35,0.65,1.0),0.4,0.6)
def ring(x,r,m):
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=0.09,location=(x,10,3),rotation=(math.pi/2,0,0)); t=bpy.context.object; t.data.materials.append(m)
    bpy.ops.object.empty_add(location=(x,10,3)); e=bpy.context.object
    mk=sph((x,9.9,3+r),0.2,GOLD,2); mk.parent=e; mk.matrix_parent_inverse=e.matrix_world.inverted()
    cone((x,9.9,3+r+0.45),0.16,0.0,0.35,mat("ptr",(1,1,1),0.5,1.0),4).rotation_euler=(math.pi,0,0)
    return e
r1=ring(RX-1.7,1.2,RNG1); r2=ring(RX+1.7,1.55,RNG2)
lab1=centered_card("l295","lab_295.png",0.55,(RX-1.7,9.8,1.25),1.6); lab2=centered_card("l365","lab_365.png",0.55,(RX+1.7,9.8,1.0),1.6)
# spins: rotation about Y axis (ring faces camera along -y)
def spin(e,keys):
    for f,a in keys: e.rotation_euler=(0,a,0); e.keyframe_insert("rotation_euler",frame=f)
spin(r1,[(667,0.4),(788,0.4+6.28*1.6),(854,0.4+6.28*1.6+0.5),(975,6.28*4),(992,6.28*4)])
spin(r2,[(667,-0.9),(788,-0.9+6.28*0.45),(854,-0.9+6.28*0.45+0.2),(975,6.28*1),(992,6.28*1)])
GL=mat("glowring",(1,0.85,0.3),0.4,0.0); gl=cyl((RX,9.95,1.0),0.02,0.02,GL)
cL=camera("L",(RX,-2,3),(math.radians(90),0,0),42)
k(cL,"location",667,(RX,-2.5,2.6)); k(cL,"location",788,(RX,-1.6,2.6)); k(cL,"location",854,(RX,-1.6,2.6)); k(cL,"location",992,(RX,-0.6,2.7))
MARKS.append((cL,667))
bpy.ops.object.light_add(type="AREA",location=(RX,6,6)); A3=bpy.context.object; A3.data.energy=300; A3.data.size=6; A3.rotation_euler=(math.radians(30),0,0)
# ===== S14b drift calendar (789-853)
DX=140
box((DX,1.3,2),(8,0.1,6),WALL)
gen,_,_=card("calgen","calgen.png",None,1.0,(DX,1.2,1.15),0.35)
mi=centered_card("micon","moonicon.png",0.11,(DX,1.15,1.6),1.2)
def daypos(d):
    col=(d-1)%7; row=(d-1)//7; px=90+col*100+22; py=450+row*105-16
    return (DX+(px-400)/1000, 1.15, 1.15+1.0-py/1000)
for f,d in ((789,3),(801,3),(805,14),(817,14),(821,25),(833,25),(837,6),(853,6)): k(mi,"location",f,daypos(d))
cM2=camera("M2",(DX,-0.9,1.65),(math.radians(90),0,0),35)
k(cM2,"location",789,(DX,-0.45,1.62)); k(cM2,"location",853,(DX,-0.3,1.6))
bpy.ops.object.light_add(type="AREA",location=(DX+1.2,-1.5,3.2)); A4=bpy.context.object; A4.data.energy=90; A4.data.size=2; A4.rotation_euler=(math.radians(55),0,math.radians(25))
MARKS.append((cM2,789)); MARKS.append((cL,854))
# ===== S16 calendar forward 2027->2034 (993-1104)
FX=170
box((FX,1.3,2),(8,0.1,6),WALL)
yrs=list(range(2027,2035)); hinges=[]
for i,yr in enumerate(yrs):
    bpy.ops.object.empty_add(location=(FX,1.2-(len(yrs)-1-i)*0.004,2.15)); h=bpy.context.object
    pg,_,_=card(f"fcal{yr}",f"cal{yr}.png",None,1.0,(0,0,0),0.35)
    for v in pg.data.vertices: v.co.z-=1.0
    pg.parent=h; pg.location=(0,0,0); hinges.append(h)
# front-most must be 2027: reverse depth
for i,h in enumerate(hinges): h.location.y=1.2-i*0.004
for i,h in enumerate(hinges[:-1]):
    f0=int(1000+i*6); k(h,"rotation_euler",f0,(0,0,0)); k(h,"rotation_euler",f0+4,(math.radians(-100),0,0))
    pg=h.children[0]; pg.hide_render=False; pg.keyframe_insert("hide_render",frame=f0+3); pg.hide_render=True; pg.keyframe_insert("hide_render",frame=f0+4)
cN=camera("N",(FX,-1.0,1.65),(math.radians(90),0,0),35)
d25=(FX+(90+3*100+22-400)/1000, 1.15+1.0-(450+3*105-16)/1000)
k(cN,"location",1043,(FX,-1.0,1.65)); k(cN,"location",1104,(d25[0],0.2,d25[1]))
bpy.ops.object.light_add(type="AREA",location=(FX+1.2,-1.5,3.2)); A5=bpy.context.object; A5.data.energy=90; A5.data.size=2; A5.rotation_euler=(math.radians(55),0,math.radians(25))
MARKS.append((cN,993))
# ===== S17 sunset: look east (1105-1184)
UX=-140
sky,_,_=card("sunsky","sunsetsky.png",None,90,(UX,45,-30),1.2)
bpy.ops.mesh.primitive_plane_add(size=60,location=(UX,20,0)); gp=bpy.context.object; gp.data.materials.append(fl)
for i in range(9):
    w=random.uniform(2.5,4); h=random.uniform(3,7); box((UX-14+i*3.6,30,h/2),(w,2,h),mat(f"sil{i}",(0.12,0.08,0.2),0.8))
um=centered_card("umoon","moon.png",9,(UX+3,38,0),0.9)
k(um,"location",1105,(UX+3,38,1.5)); k(um,"location",1184,(UX+3,38,6.0))
post=cyl((UX+1.3,5,0),0.05,2.2,FRAME); sign=centered_card("esign","lab_east.png",0.55,(UX+1.3,4.95,2.35),1.6)
ek,_,_=card("ekid","kids.png",None,1.5,(UX-0.5,2.4,0))
bpy.ops.object.light_add(type="SUN",location=(UX,0,8),rotation=(math.radians(80),0,math.radians(160))); su=bpy.context.object.data; su.energy=2.0; su.color=(1,0.6,0.35)
cO=camera("O",(UX,-0.5,1.1),(math.radians(96),0,0),24)
k(cO,"location",1105,(UX-0.3,-0.8,1.0)); k(cO,"location",1184,(UX+0.2,0.4,1.2))
MARKS.append((cO,1105))
# ===== S18 kid asks (1185-1228): reuse camera E look on kid3
cE2=camera("E2",(0,-0.6,1.15),(math.radians(92),0,0),32)
k(cE2,"location",1185,(0,-0.3,1.16)); k(cE2,"location",1228,(0,-1.6,1.1))
cE2.data.dof.use_dof=True; cE2.data.dof.focus_distance=2.0; cE2.data.dof.aperture_fstop=3
MARKS.append((cE2,1185))
for c_,f in MARKS:
    m=sc.timeline_markers.new(c_.name+str(f),frame=f); m.camera=c_

sc.camera=cA

# ---------- render
r=sc.render; r.engine="CYCLES"; sc.cycles.samples=int(os.environ.get("SAMP","12")); sc.cycles.use_denoising=True
sc.cycles.max_bounces=3; sc.cycles.glossy_bounces=2; sc.cycles.diffuse_bounces=1; sc.cycles.transparent_max_bounces=12
r.resolution_x=720; r.resolution_y=1280; r.resolution_percentage=int(os.environ.get("PCT","100"))
sc.view_settings.view_transform="Standard"; sc.view_settings.exposure=float(os.environ.get("EXP","0.3"))
r.use_freestyle=True; r.line_thickness_mode="ABSOLUTE"; r.line_thickness=1.4*r.resolution_percentage/100
vl=sc.view_layers[0]; ls=vl.freestyle_settings.linesets[0] if vl.freestyle_settings.linesets else vl.freestyle_settings.linesets.new("L")
ls.select_by_visibility=True; ls.select_silhouette=True; ls.select_border=False; ls.select_crease=True; ls.linestyle=ls.linestyle or bpy.data.linestyles.new("LS"); ls.linestyle.color=(0.02,0.02,0.04)
r.image_settings.file_format="PNG"; r.use_motion_blur=True; r.motion_blur_shutter=0.4

ENGINE=os.environ.get("WL_ENGINE","EEVEE")
if ENGINE=="EEVEE":
    for nm in ("BLENDER_EEVEE_NEXT","BLENDER_EEVEE"):
        try: r.engine=nm; break
        except Exception: pass
    ee=sc.eevee
    for k_,v_ in (("taa_render_samples",32),("use_raytracing",True),("use_shadows",True),("use_gtao",True),("use_bloom",True)):
        try: setattr(ee,k_,v_)
        except Exception: pass
    try: ee.ray_tracing_options.resolution_scale="1"
    except Exception: pass
    for m in bpy.data.materials:
        try: m.surface_render_method="DITHERED"
        except Exception: pass
    print("ENGINE",r.engine)
else:
    try:
        pr=bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type="OPTIX"; pr.get_devices()
        for d in pr.devices: d.use=True
        sc.cycles.device="GPU"; sc.cycles.denoiser="OPTIX"
    except Exception as e: print("GPU setup failed",e)
sc.cycles.samples=int(os.environ.get("SAMP","12")); sc.cycles.use_denoising=True
sc.cycles.max_bounces=3; sc.cycles.glossy_bounces=2; sc.cycles.diffuse_bounces=1; sc.cycles.transparent_max_bounces=12
r.resolution_x=720; r.resolution_y=1280; r.resolution_percentage=int(os.environ.get("PCT","100"))
sc.view_settings.view_transform="Standard"; sc.view_settings.exposure=float(os.environ.get("EXP","0.3"))
r.use_freestyle=True; r.line_thickness_mode="ABSOLUTE"; r.line_thickness=1.4*r.resolution_percentage/100
vl=sc.view_layers[0]; ls=vl.freestyle_settings.linesets[0] if vl.freestyle_settings.linesets else vl.freestyle_settings.linesets.new("L")
ls.select_by_visibility=True; ls.select_silhouette=True; ls.select_border=False; ls.select_crease=True; ls.linestyle=ls.linestyle or bpy.data.linestyles.new("LS"); ls.linestyle.color=(0.02,0.02,0.04)
r.image_settings.file_format="PNG"; r.use_motion_blur=True; r.motion_blur_shutter=0.4

try:
    pr=bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type="OPTIX"; pr.get_devices()
    for d in pr.devices: d.use=True
    sc.cycles.device="GPU"; sc.cycles.denoiser="OPTIX"
except Exception as e: print("GPU setup failed",e)
sc.cycles.samples=int(os.environ.get("SAMP","48")); r.resolution_x=1080; r.resolution_y=1920; r.resolution_percentage=int(os.environ.get("PCT","100"))
r.line_thickness=2.0*r.resolution_percentage/100
sc.view_settings.view_transform="Standard"; sc.view_settings.exposure=0.2
os.makedirs(os.path.join(HERE,"frames"),exist_ok=True)
r.image_settings.file_format="JPEG"; r.image_settings.quality=95
def prog(scene,*a):
    try: open(os.path.join(HERE,"progress.txt"),"w").write(str(scene.frame_current))
    except: pass
bpy.app.handlers.render_post.append(prog)
STILLS=[int(x) for x in os.environ.get("WL_STILLS","").split(",") if x] or [int(a) for a in args]
import time; T0=time.time()
if STILLS:
    for f in STILLS:
        sc.frame_set(f); r.filepath=os.path.join(HERE,"frames",f"still_{f:04d}.jpg"); bpy.ops.render.render(write_still=True)
else:
    r.filepath=os.path.join(HERE,"frames","f"); sc.frame_start=int(os.environ.get("WL_A","1")); sc.frame_end=int(os.environ.get("WL_B",str(NF))); bpy.ops.render.render(animation=True)
open(os.path.join(HERE,"DONE.txt"),"w").write("done %.0fs %s"%(time.time()-T0,r.engine))

