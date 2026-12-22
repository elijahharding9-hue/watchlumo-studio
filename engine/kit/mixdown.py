"""Final mix for a WatchLumo Short (the proven settings + a voice clarity chain for phone speakers).

    python3 mixdown.py <video.mp4> <fx.wav> <raw_voice.mp3> <out.mp4> <END seconds> [fx_gain=0.85]

Voice: high-pass 80 Hz (rumble), +2.5 dB presence at 3 kHz (words cut through on phone speakers),
gentle 2.5:1 compression (quiet words don't get lost), loudnorm -15 LUFS. FX bus at fx_gain under it,
then +1.55 and a true-peak limiter (level=disabled so peaks stay under -1 dBTP). Ends ~-14 LUFS.
"""
import sys, subprocess
v, fx, raw, out, end = sys.argv[1:6]; g = float(sys.argv[6]) if len(sys.argv) > 6 else .85
vo = "/tmp/_mixdown_vo.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                "highpass=f=80,equalizer=f=3000:t=q:w=1.2:g=2.5,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120:makeup=1.5,loudnorm=I=-15:TP=-1.5",
                "-ar", "48000", "-ac", "1", vo], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-i", fx, "-i", vo, "-filter_complex",
                f"[1:a]volume={g}[fx];[2:a]apad,atrim=0:{end}[vo];[vo][fx]amix=inputs=2:normalize=0,volume=1.55,alimiter=limit=0.8:level=disabled[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", str(end), out], check=True)
r = subprocess.run(["ffmpeg", "-nostdin", "-i", out, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
print("mixdown:", " ".join(l.strip() for l in r.splitlines()[-12:] if l.strip().startswith(("I:", "Peak:"))))
