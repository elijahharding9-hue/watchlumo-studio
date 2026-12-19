import subprocess,numpy as np,wave,re
J="/home/claude/watchlumo-studio/jobs/2026-12-20-moonvanished"
sr=48000
a=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",J+"/raw.mp3","-ac","1","-ar",str(sr),"-f","f32le","-"]),np.float32)
hop=480; n=len(a)//hop; db=20*np.log10(np.sqrt((a[:n*hop].reshape(n,hop)**2).mean(1))+1e-9)
q=db<-40; seg=[];i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]: j+=1
        seg.append((i,j)); i=j
    else: i+=1
out=[];pos=0
for i,j in seg:
    d=(j-i)*.01
    if i==0: keep=.02
    elif j>=n: keep=.10
    elif d>.25: keep=min(d, .16 if d<.5 else .28)   # keep a little breath at the big pauses
    else: continue
    s,e=i*hop,j*hop; k=int(keep*sr)
    if i==0: out.append(a[e-k:e]) 
    else:
        out.append(a[pos:s]); out.append(a[s:s+k//2] if j<n else a[s:s+k]); 
        if j<n: out.append(a[e-(k-k//2):e])
    pos=e
out.append(a[pos:]); b=np.concatenate(out); print(len(a)/sr,len(b)/sr)
b.tofile("cut.f32")
