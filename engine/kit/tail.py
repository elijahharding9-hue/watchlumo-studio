import sys,subprocess,wave
from pocketsphinx import Decoder
f=sys.argv[1]; d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
raw=subprocess.check_output(["ffmpeg","-v","error","-ss",str(d-5),"-i",f,"-ac","1","-ar","16000","-f","s16le","-"])
x=Decoder(samprate=16000); x.start_utt(); x.process_raw(raw,full_utt=True); x.end_utt(); print(f,d,x.hyp().hypstr)
print(subprocess.run(f"ffmpeg -i {f} -af volumedetect,ebur128=peak=true -f null - 2>&1 | grep -E 'max_volume|I: |Peak:' | tail -3",shell=True,capture_output=True,text=True).stdout)
