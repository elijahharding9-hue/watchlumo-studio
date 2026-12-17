import bpy, os, glob
HERE=os.path.dirname(os.path.abspath(__file__))
fs=sorted(glob.glob(os.path.join(HERE,"frames","f*.jpg")))
fs=[f for f in fs if os.path.basename(f)[1:5].isdigit()][:int(os.environ.get("WL_N","1228"))]
sc=bpy.context.scene
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=100; sc.render.fps=24
ed=sc.sequence_editor_create()
coll=ed.strips if hasattr(ed,"strips") else ed.sequences
st=coll.new_image(name="img",filepath=fs[0],channel=1,frame_start=1)
for f in fs[1:]: st.elements.append(os.path.basename(f))
sc.frame_start=1; sc.frame_end=len(fs)
r=sc.render
try: r.image_settings.media_type="VIDEO"
except Exception as e: print("media_type",e)
r.image_settings.file_format="FFMPEG"; r.ffmpeg.format="MPEG4"; r.ffmpeg.codec="H264"; r.ffmpeg.constant_rate_factor="HIGH"; r.ffmpeg.ffmpeg_preset="GOOD"
r.filepath=os.path.join(HERE,"moon_full_raw.mp4")
bpy.ops.render.render(animation=True)
open(os.path.join(HERE,"ENC_DONE.txt"),"w").write(str(len(fs)))
