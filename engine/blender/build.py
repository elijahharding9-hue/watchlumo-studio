import bpy, math, random, sys, os
from mathutils import Vector
T="/home/claude/bt/tex/"
args=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.fps=24; sc.frame_start=1; sc.frame_end=72
random.seed(3)
def mat(name,col,rough=0.6,emit=0.0,outline=False):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; b=n["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*col,1); b.inputs["Roughness"].default_value=rough
    if emit: b.inputs["Emission Color"].default_value=(*col,1); b.inputs["Emission Strength"].default_value=emit*1.9
    return m
OLM=bpy.data.materials.new("OL"); OLM.use_nodes=True; nt=OLM.node_tree; nt.nodes.clear()
o=nt.nodes.new("ShaderNodeOutputMaterial"); mx=nt.nodes.new("ShaderNodeMixShader"); tr=nt.nodes.new("ShaderNodeBsdfTransparent")
em=nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value=(0.02,0.015,0.02,1); g=nt.nodes.new("ShaderNodeNewGeometry")
nt.links.new(g.outputs["Backfacing"],mx.inputs[0]); nt.links.new(em.outputs[0],mx.inputs[1]); nt.links.new(tr.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0])
def outl(ob,th=0.035):
    return
    ob.data.materials.append(OLM); md=ob.modifiers.new("ol","SOLIDIFY"); md.thickness=th; md.use_flip_normals=True; md.material_offset=len(ob.data.materials)-1; md.offset=1
def box(name,loc,size,m,ol=True,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot); ob=bpy.context.object; ob.name=name; ob.scale=(size[0]/2,size[1]/2,size[2]/2)
    bpy.ops.object.transform_apply(scale=True); ob.data.materials.append(m)
    if ol: outl(ob)
    return ob
def cyl(loc,r,h,m,ol=True,v=16):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=h,location=(loc[0],loc[1],loc[2]+h/2)); ob=bpy.context.object; ob.data.materials.append(m)
    if ol: outl(ob,0.012)
    return ob
def roof(loc,w,d,m,h=0.6):
    bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=1,radius2=0.35,depth=h,location=loc,rotation=(0,0,math.pi/4)); ob=bpy.context.object
    ob.scale=(w*0.75,d*0.75,1); bpy.ops.object.transform_apply(scale=True,rotation=True); ob.data.materials.append(m); outl(ob,0.04); return ob
def tmat(name,c1,c2,kind="noise",scale=3.0,rough=0.7,emit=0.0,img=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]
    tc=nt.nodes.new("ShaderNodeTexCoord"); 
    if img:
        t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(T+img); nt.links.new(tc.outputs["UV"],t.inputs[0]); col=t.outputs[0]
    else:
        if kind=="wave":
            t=nt.nodes.new("ShaderNodeTexWave"); t.inputs["Scale"].default_value=scale; t.inputs["Distortion"].default_value=0.5; t.wave_profile="SAW"
        elif kind=="brick":
            t=nt.nodes.new("ShaderNodeTexBrick"); t.inputs["Scale"].default_value=scale; t.inputs["Color1"].default_value=(*c1,1); t.inputs["Color2"].default_value=(*c2,1); t.inputs["Mortar"].default_value=(c2[0]*0.5,c2[1]*0.5,c2[2]*0.5,1); t.inputs["Mortar Size"].default_value=0.03
        else:
            t=nt.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=scale; t.inputs["Detail"].default_value=4
        nt.links.new(tc.outputs["Object"],t.inputs["Vector"])
        if kind=="brick": col=t.outputs["Color"]
        else:
            mx=nt.nodes.new("ShaderNodeMix"); mx.data_type="RGBA"; mx.inputs[6].default_value=(*c1,1); mx.inputs[7].default_value=(*c2,1)
            nt.links.new(t.outputs[0] if kind!="wave" else t.outputs["Color"],mx.inputs[0]); col=mx.outputs[2]
    nt.links.new(col,b.inputs["Base Color"]); b.inputs["Roughness"].default_value=rough
    if emit: nt.links.new(col,b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=emit
    return m
# --- materials
RED=tmat("red",(0.6,0.07,0.04),(0.42,0.04,0.03),"noise",4); ROOF=tmat("roof",(0.8,0.36,0.24),(0.45,0.16,0.1),"wave",9,0.5); WOOD=tmat("wood",(0.32,0.18,0.09),(0.18,0.09,0.05),"wave",6)
CREAM=tmat("cream",None,None,img="shoji.png",emit=0.2); STONE=tmat("stone",(0.55,0.52,0.48),(0.38,0.35,0.33),"brick",2.5); DARK=mat("dark",(0.06,0.05,0.05),0.8)
BAM=mat("bam",(0.35,0.5,0.12),0.45); BAMY=mat("bamy",(0.62,0.55,0.18),0.5)
ORA=tmat("ora",(0.95,0.35,0.04),(0.6,0.12,0.02),"noise",2.5,0.8,0.25); YEL=tmat("yel",(0.98,0.7,0.08),(0.8,0.35,0.03),"noise",2.5,0.8,0.25)
# floor: wet tiles
fl=bpy.data.materials.new("floor"); fl.use_nodes=True; nt=fl.node_tree; b=nt.nodes["Principled BSDF"]
br=nt.nodes.new("ShaderNodeTexBrick"); br.inputs["Scale"].default_value=0.45; br.inputs["Mortar Size"].default_value=0.012
br.inputs["Color1"].default_value=(0.36,0.26,0.22,1); br.inputs["Color2"].default_value=(0.3,0.22,0.19,1); br.inputs["Mortar"].default_value=(0.12,0.1,0.1,1)
tc=nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"],br.inputs["Vector"]); st=nt.nodes.new("ShaderNodeTexNoise"); st.inputs["Scale"].default_value=1.3; nt.links.new(tc.outputs["Object"],st.inputs["Vector"]); mxf=nt.nodes.new("ShaderNodeMix"); mxf.data_type="RGBA"; mxf.blend_type="MULTIPLY"; mxf.inputs[0].default_value=0.5; nt.links.new(br.outputs["Color"],mxf.inputs[6]); nt.links.new(st.outputs["Color"],mxf.inputs[7]); nt.links.new(mxf.outputs[2],b.inputs["Base Color"])
br.inputs["Bias"].default_value=0.0
nz=nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=0.6; mr=nt.nodes.new("ShaderNodeMapRange"); mr.inputs[3].default_value=0.02; mr.inputs[4].default_value=0.18
nt.links.new(nz.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],b.inputs["Roughness"])
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,20,0)); bpy.context.object.data.materials.append(fl)
# leaves on floor
LEAF=mat("leaf",(0.8,0.12,0.03),0.6,0.2)
for i in range(60):
    bpy.ops.mesh.primitive_plane_add(size=0.07,location=(random.uniform(-4,5),random.uniform(1.5,12),0.003),rotation=(0,0,random.uniform(0,6)))
    bpy.context.object.data.materials.append(LEAF if i%3 else ORA)
# back stone wall + buildings
box("wall",(0,11,0.45),(30,0.6,0.9),STONE)
for i,x in enumerate([-9,-3.5,3.5,9]):
    box(f"b{i}",(x,16,2.2),(5,3,4.4),RED); roof((x,16,4.7),5.6,3.6,ROOF,0.9)
    for wx in (-1.2,0,1.2):
        bpy.ops.mesh.primitive_cube_add(location=(x+wx,14.47,2.4)); w_=bpy.context.object; w_.scale=(0.38,0.03,0.6); bpy.ops.object.transform_apply(scale=True)
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.cube_project(cube_size=1.2); bpy.ops.object.mode_set(mode='OBJECT'); w_.data.materials.append(CREAM)
    for bx in (-2.45,-0.62,0.62,2.45): box(f"bm{i}{bx}",(x+bx,14.45,2.2),(0.16,0.12,4.4),WOOD)
    box(f"bh{i}",(x,14.45,3.55),(5,0.12,0.16),WOOD); box(f"bl{i}",(x,14.45,0.9),(5,0.12,0.16),WOOD)
# pagoda
for k in range(5):
    w=4.2-k*0.6; z=4+k*2.1
    box(f"p{k}",(0,30,z),(w,w,1.6),RED); roof((0,30,z+1.05),w+1.4,w+1.4,ROOF,0.7)
cyl((0,30,14.5),0.08,3.5,DARK)
# trees
for (x,y,z,r,m) in [(-6,22,6,2.2,ORA),(-3.5,24,7.5,1.8,YEL),(3.8,22,6.5,2.3,ORA),(6.5,24,7,2,YEL),(9,19,5.5,1.6,ORA),(-9.5,19,5,1.7,YEL)]:
    for j in range(7):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=r*random.uniform(0.55,0.8),location=(x+random.uniform(-1,1)*r*0.6,y,z+random.uniform(-0.6,0.8)*r*0.6))
        bpy.context.object.data.materials.append(m); bpy.ops.object.shade_smooth()
for (x,y) in [(-6,22),(3.8,22),(9,19),(-9.5,19),(6.5,24),(-3.5,24)]: cyl((x,y,0),0.25,4.5,WOOD)
# props: lantern line, pots, barrels, stone lantern, banners
for i in range(9):
    lx=-3.2+i*0.75; bpy.ops.mesh.primitive_uv_sphere_add(radius=0.16,location=(lx,7.6,3.3-0.12*math.sin(i*0.7)))
    o_=bpy.context.object; o_.scale=(1,1,1.3); bpy.ops.object.shade_smooth(); o_.data.materials.append(mat("lan%d"%i,(1,0.85,0.55) if i%3 else (0.9,0.15,0.08),0.5,0.9))
for px in (-3.6,3.6): cyl((px,7.6,0),0.05,3.5,WOOD)
POT=mat("pot",(0.35,0.18,0.1),0.6); GR=tmat("gr",(0.2,0.45,0.12),(0.08,0.25,0.06),"noise",5)
for (x,y) in [(-1.9,6.8),(2.6,6.6),(5.2,9.5),(-5.2,9.6)]:
    cyl((x,y,0),0.22,0.4,POT); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=0.35,location=(x,y,0.65)); bpy.context.object.data.materials.append(GR); bpy.ops.object.shade_smooth()
for (x,y) in [(3.1,6.0),(3.5,5.6),(-4.6,7.8)]:
    cyl((x,y,0),0.26,0.6,WOOD); cyl((x,y,0.12),0.27,0.05,DARK,ol=False); cyl((x,y,0.45),0.27,0.05,DARK,ol=False)
for (x,y) in [(-1.2,10.2),(1.6,10.2)]:
    box("sl",(x,y,0.3),(0.3,0.3,0.6),STONE); box("sl2",(x,y,0.75),(0.5,0.5,0.25),STONE); box("sl3",(x,y,0.95),(0.35,0.35,0.2),mat("lg",(1,0.8,0.4),0.5,2.0)); box("sl4",(x,y,1.12),(0.6,0.6,0.12),STONE)
BAN=mat("ban",(0.75,0.08,0.06),0.7)
for bx in (-6.2,6.2): cyl((bx,12,0),0.04,3.6,WOOD); box("bn",(bx+0.35,12,2.7),(0.6,0.02,1.4),BAN)
# shop stall right
box("stall",(4.2,7,1.2),(2.2,1.6,2.4),WOOD); roof((4.2,7,2.6),3,2.4,ROOF,0.7)
# bamboo grove left foreground
for i in range(9):
    x=-2.6-random.uniform(0,1.4); y=random.uniform(2.2,5)
    ob=cyl((x,y,0),random.uniform(0.05,0.08),random.uniform(5,8),BAM)
    for zz in range(1,8): cyl((x,y,zz*0.9),0.085,0.04,BAMY,ol=False)
# fence
for i in range(14): box(f"f{i}",(-4+i*0.18,6.2,0.4),(0.08,0.08,0.8),WOOD)
box("rail",(-2.8,6.2,0.6),(2.6,0.06,0.08),WOOD)
# target bamboo bundle on stand
box("stand",(0.85,4,0.15),(0.6,0.5,0.3),WOOD)
low=[];top=[]
for (dx,dy) in [(0,0),(0.1,0.05),(-0.1,0.05),(0.05,-0.08),(-0.05,-0.08)]:
    low.append(cyl((0.85+dx,4+dy,0.3),0.06,0.75,BAMY))
bpy.ops.object.empty_add(location=(0.85,4,1.05)); TOP=bpy.context.object
for (dx,dy) in [(0,0),(0.1,0.05),(-0.1,0.05),(0.05,-0.08),(-0.05,-0.08)]:
    ob=cyl((0.85+dx,4+dy,1.05),0.06,0.75,BAMY); ob.parent=TOP; ob.matrix_parent_inverse=TOP.matrix_world.inverted()
# --- character cards
def card(name,tex,tex2=None,height=1.8,loc=(0,0,0),emit=0.55):
    from bpy_extras.image_utils import load_image
    im=bpy.data.images.load(T+tex); w,h=im.size
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,0,0),rotation=(math.pi/2,0,0)); ob=bpy.context.object; ob.name=name
    ob.scale=(height*w/h,height,1); bpy.ops.object.transform_apply(scale=True,rotation=True)
    for v in ob.data.vertices: v.co.z+=height/2
    ob.location=loc
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]
    ti=nt.nodes.new("ShaderNodeTexImage"); ti.image=im; ti.interpolation="Smart"
    col=ti.outputs["Color"]; al=ti.outputs["Alpha"]; mixn=None
    if tex2:
        ti2=nt.nodes.new("ShaderNodeTexImage"); ti2.image=bpy.data.images.load(T+tex2)
        mixn=nt.nodes.new("ShaderNodeMix"); mixn.data_type="RGBA"; nt.links.new(ti.outputs["Color"],mixn.inputs[6]); nt.links.new(ti2.outputs["Color"],mixn.inputs[7]); col=mixn.outputs[2]
    nt.links.new(col,b.inputs["Base Color"]); nt.links.new(col,b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=emit*1.9
    nt.links.new(al,b.inputs["Alpha"]); b.inputs["Roughness"].default_value=0.9
    ob.data.materials.append(m); return ob,mixn
crowd=[("v1",-2.2,8.6),("v3",-1.5,8.9),("v2",-0.7,8.4),("v5",0.2,9.0),("v4",1.0,8.5),("v6",1.9,8.8),("v1",2.7,8.3),("v3",3.4,9.1),("v5",-2.9,9.3)]
for i,(t,x,y) in enumerate(crowd):
    ob,mx=card(f"c{i}",t+".png",t+"s.png",1.55,(x,y,0))
    ph=random.uniform(0,6)
    for f in range(1,73,4):
        ob.location.z=abs(math.sin(f*0.25+ph))*0.025; ob.keyframe_insert("location",index=2,frame=f)
    mx.inputs[0].default_value=0; mx.inputs[0].keyframe_insert("default_value",frame=30+i)
    mx.inputs[0].default_value=1; mx.inputs[0].keyframe_insert("default_value",frame=32+i)
    if i in (2,4): # flinch back
        ob.keyframe_insert("location",index=1,frame=31); ob.location.y+=0.25; ob.keyframe_insert("location",index=1,frame=36)
# samurai: 3 pose cards swapped
import json
PO=json.load(open(T+"poses.json")); BX=-0.55
poses={}
for n in ("ready","wind","lunge"):
    ob,_=card("sam_"+n,"sam_"+n+".png",None,2.0,(BX,4,0),0.6); poses[n]=ob
seq=[("ready",1,8),("wind",9,17),("lunge",18,72)]
for n,ob in poses.items():
    for f in range(1,73):
        on=any(p==n and a<=f<=b for p,a,b in seq); ob.scale=(1,1,1) if on else (0,0,0); ob.keyframe_insert("scale",frame=f)
    for fc in ob.animation_data.action.fcurves if hasattr(ob.animation_data.action,"fcurves") else []:
        for kp in fc.keyframe_points: kp.interpolation="CONSTANT"
def sh(n): px,py=PO[n]; return (BX+(px-450)*0.002,3.98,(1000-py)*0.002)
bpy.ops.object.empty_add(location=sh("ready")); ARM=bpy.context.object
arm,_=card("arm","sam_arm.png",None,0.28,(0,0,0),0.6)
w=0.28*1000/140
for v in arm.data.vertices: v.co.x+=w/2-0.06*w/(1000/60); v.co.z-=0.14
arm.parent=ARM; arm.location=(0,-0.01,0)
def k(ob,path,f,val):
    setattr(ob,path,val); ob.keyframe_insert(path,frame=f)
for f,n in ((1,"ready"),(8,"ready"),(9,"wind"),(17,"wind"),(18,"lunge")):
    p=list(sh(n)); p[1]=4.02 if n=="wind" else 3.98; k(ARM,"location",f,tuple(p))
for fc in ARM.animation_data.action.fcurves if hasattr(ARM.animation_data.action,"fcurves") else []:
    pass
k(ARM,"rotation_euler",1,(0,math.radians(-60),0)); k(ARM,"rotation_euler",8,(0,math.radians(-75),0)); k(ARM,"rotation_euler",16,(0,math.radians(-140),0))
k(ARM,"rotation_euler",21,(0,math.radians(10),0)); k(ARM,"rotation_euler",26,(0,math.radians(40),0)); k(ARM,"rotation_euler",72,(0,math.radians(32),0))
body=poses["lunge"]
# swoosh
sw,_=card("swoosh","swoosh.png",None,2.2,(0.2,3.9,0.1),1.2)
sw.scale=(0.001,1,0.001); sw.keyframe_insert("scale",frame=19); sw.scale=(1,1,1); sw.keyframe_insert("scale",frame=21); sw.keyframe_insert("scale",frame=27); sw.scale=(0.001,1,0.001); sw.keyframe_insert("scale",frame=31)
# cut top flies
k(TOP,"location",22,(0.85,4,1.05)); k(TOP,"location",34,(1.9,4.2,0.55)); k(TOP,"location",40,(2.2,4.25,0.12))
k(TOP,"rotation_euler",22,(0,0,0)); k(TOP,"rotation_euler",40,(0,math.radians(95),0))
# clouds
for (x,z,s) in [(-8,22,6),(5,26,7),(12,20,5)]:
    c,_=card(f"cl{x}","cloud.png",None,s*0.37,(x,45,z),1.6)
# world + sun
wd=bpy.data.worlds.new("w"); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree; bg=nt.nodes["Background"]; bg.inputs[1].default_value=1.0
lp=nt.nodes.new("ShaderNodeLightPath"); tc=nt.nodes.new("ShaderNodeTexCoord"); sp=nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Window"],sp.inputs[0])
cr=nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color=(0.95,0.7,0.45,1); cr.color_ramp.elements[0].position=0.35; cr.color_ramp.elements[1].color=(0.18,0.38,0.85,1); cr.color_ramp.elements[1].position=1.0
nt.links.new(sp.outputs[1],cr.inputs[0]); mxw=nt.nodes.new("ShaderNodeMix"); mxw.data_type="RGBA"; mxw.inputs[6].default_value=(0.5,0.45,0.42,1)
nt.links.new(lp.outputs["Is Camera Ray"],mxw.inputs[0]); nt.links.new(cr.outputs[0],mxw.inputs[7]); nt.links.new(mxw.outputs[2],bg.inputs[0])
bpy.ops.object.light_add(type="SUN",rotation=(math.radians(64),math.radians(-30),math.radians(-40))); s=bpy.context.object.data; s.energy=3.6; s.color=(1,0.74,0.48); s.angle=0.1
# camera
bpy.ops.object.camera_add(); cam=bpy.context.object; sc.camera=cam; cam.data.lens=32
cam.data.dof.use_dof=True; cam.data.dof.focus_distance=6.3; cam.data.dof.aperture_fstop=2.2
k(cam,"location",1,(-1.2,-2.4,1.35)); k(cam,"location",72,(0.2,-1.9,1.3))
k(cam,"rotation_euler",1,(math.radians(86),0,math.radians(-3))); k(cam,"rotation_euler",72,(math.radians(86),0,math.radians(2)))
for ob in [cam,TOP,sw]:
    if ob.animation_data:
        for fc in ob.animation_data.action.fcurves if hasattr(ob.animation_data.action,'fcurves') else []:
            for kp in fc.keyframe_points: kp.interpolation="BEZIER"
# backdrop: AI painted plate replaces far 3D set
if os.environ.get("BD"):
    for ob in list(bpy.data.objects):
        if ob.type in ("MESH","EMPTY") and ((ob.matrix_world.translation.y>10.5 and ob.name!="Plane") or any(m_ and m_.name.startswith("lan") for m_ in getattr(ob.data,"materials",[])) or (abs(ob.matrix_world.translation.y-7.6)<0.01 and abs(abs(ob.matrix_world.translation.x)-3.6)<0.01)): bpy.data.objects.remove(ob,do_unlink=True)
    im=bpy.data.images.load(T+"backdrop.jpg")
    bpy.ops.mesh.primitive_plane_add(size=1,rotation=(math.pi/2,0,0)); bd=bpy.context.object; bd.scale=(10,17.8,1); bpy.ops.object.transform_apply(scale=True,rotation=True)
    bd.location=(0.2,13,17.8/2-3.2)
    m=bpy.data.materials.new("bd"); nt=m.node_tree if m.use_nodes else None; m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    o=nt.nodes.new("ShaderNodeOutputMaterial"); e=nt.nodes.new("ShaderNodeEmission"); t=nt.nodes.new("ShaderNodeTexImage"); t.image=im
    e.inputs[1].default_value=1.0; nt.links.new(t.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],o.inputs[0]); bd.data.materials.append(m)
# render
r=sc.render; r.engine="CYCLES"; sc.cycles.device="CPU"; sc.cycles.samples=int(os.environ.get("SAMP","10")); sc.cycles.use_denoising=True
sc.cycles.max_bounces=3; sc.cycles.glossy_bounces=2; sc.cycles.transparent_max_bounces=12; sc.cycles.diffuse_bounces=1
r.resolution_x=720; r.resolution_y=1280; r.resolution_percentage=int(os.environ.get("PCT","100"))
sc.view_settings.view_transform="Standard"; sc.view_settings.exposure=-0.15
r.use_freestyle=True; r.line_thickness_mode="ABSOLUTE"; r.line_thickness=1.6*int(os.environ.get("PCT","100"))/100
vl=sc.view_layers[0]; ls=vl.freestyle_settings.linesets[0] if vl.freestyle_settings.linesets else vl.freestyle_settings.linesets.new("L"); ls.select_by_visibility=True; ls.select_silhouette=True; ls.select_border=False; ls.select_crease=True; ls.linestyle=ls.linestyle or bpy.data.linestyles.new("LS"); ls.linestyle.color=(0.03,0.02,0.03); ls.linestyle.thickness=2.2
for ob in bpy.data.objects:
    if ob.type=="MESH" and (ob.name.startswith(("c","sam","arm","swoosh","cl")) or ob.name.startswith("Plane")): pass
r.image_settings.file_format="PNG"; r.filepath="/home/claude/bt/frames/f"; r.use_motion_blur=True; r.motion_blur_shutter=0.4
fr=[int(a) for a in args] if args else None
if fr:
    for f in fr: sc.frame_set(f); r.filepath=f"/home/claude/bt/still_{f}.png"; bpy.ops.render.render(write_still=True)
else:
    a=int(os.environ.get("A","1")); bb=int(os.environ.get("B","72")); sc.frame_start=a; sc.frame_end=bb; bpy.ops.render.render(animation=True)
