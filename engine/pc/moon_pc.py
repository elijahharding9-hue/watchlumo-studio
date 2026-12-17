import bpy, math, random, sys, os
HERE=os.path.dirname(os.path.abspath(__file__)); T=os.path.join(HERE,"tex")+os.sep
args=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
NF=int(os.environ.get("NF","152"))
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
    for f in range(1,NF+1):
        on=any(a<=f<=b for a,b in on_ranges); ob.hide_render=not on; ob.keyframe_insert("hide_render",frame=f)
def centered_card(name,tex,h,loc,emit):
    ob,_,_=card(name,tex,None,h,(0,0,0),emit)
    for v in ob.data.vertices: v.co.z-=h/2
    ob.location=loc; return ob
# ---- MOON (centered), rises, swells in shot 2
moon=centered_card("moon","moon.png",46,(0,95,15),0.9)
mb=moon.active_material.node_tree.nodes["Principled BSDF"]; mb.inputs["Emission Strength"].default_value=1.15
glow=centered_card("glow","glow.png",80,(0,97,15),0.9)
for f,z in ((1,22.0),(NF,27.0)):
    k(moon,"location",f,(0,95,z)); k(glow,"location",f,(0,97,z))
for f,sv in ((1,1.0),(26,1.0),(27,0.84),(34,0.84),(46,1.0)):
    k(moon,"scale",f,(sv,sv,sv))
ring=centered_card("ring","ring.png",46*0.84*1024/960,(0,93,15),3.0)
cl=ring.constraints.new("COPY_LOCATION"); cl.target=moon; cl.use_y=False
hide_keys(ring,[(31,58)])
# ---- crowd
CROWD=[("p1",-1.9,6.2),("p3",-1.1,7.0),("p4",0.9,6.8),("p5",1.8,6.0),("p6",2.6,7.4),("p2",-2.6,7.6)]
SH=88
for i,(t,x,yy) in enumerate(CROWD):
    ob,mx,ma=card(f"c{i}",t+".png",t+"s.png",1.55,(x,yy,0.16 if abs(x)>2.9 else 0))
    for node in [n for n in (mx,ma) if n]:
        node.inputs[0].default_value=0; node.inputs[0].keyframe_insert("default_value",frame=SH+i)
        node.inputs[0].default_value=1; node.inputs[0].keyframe_insert("default_value",frame=SH+2+i)
    ph=random.uniform(0,6)
    for f in range(1,NF+1,4): ob.location.z=abs(math.sin(f*0.2+ph))*0.02; ob.keyframe_insert("location",index=2,frame=f)
# ---- kid in 3 versions
k1,_,_=card("kid1","kidup.png",None,1.5,(0.4,0.9,0)); hide_keys(k1,[(1,26)])
k2,_,_=card("kid2","kids.png",None,1.5,(-0.9,4.2,0)); hide_keys(k2,[(87,110)])
k3,_,_=card("kid3","kidlook.png",None,1.5,(0,1.6,0)); hide_keys(k3,[(111,126)])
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
    f0=int(61+i*2.6); k(h,"rotation_euler",f0,(0,0,0)); k(h,"rotation_euler",f0+3,(math.radians(-100),0,0))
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
k(cF.data,"lens",127,34); k(cF.data,"lens",NF,170)
for c_,f in ((cA,1),(cB,27),(cC,59),(cD,87),(cE,111),(cF,127)):
    m=sc.timeline_markers.new(c_.name,frame=f); m.camera=c_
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
if args:
    for f in [int(a) for a in args]:
        sc.frame_set(f); r.filepath=os.path.join(HERE,"frames",f"still_{f:04d}.jpg"); bpy.ops.render.render(write_still=True)
else:
    r.filepath=os.path.join(HERE,"frames","f"); sc.frame_start=int(os.environ.get("WL_A","1")); sc.frame_end=int(os.environ.get("WL_B",str(NF))); bpy.ops.render.render(animation=True)
open(os.path.join(HERE,"DONE.txt"),"w").write("done")

