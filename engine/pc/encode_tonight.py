import os,runpy
os.environ["WL_N"]="975"
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"encode_full.py")).read().replace('"moon_full_raw.mp4"','"tonight_raw.mp4"').replace('"ENC_DONE.txt"','"ENC2_DONE.txt"')
exec(compile(src,"encode_full.py","exec"),{"__file__":os.path.abspath(__file__),"__name__":"__main__"})
