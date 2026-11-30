"""03:17 dizisi - ses hazırlama yardımcıları (ffmpeg)."""
import subprocess

F = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
NARR = "afftdn=nf=-42,highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11"
RADIO = "highpass=f=380,lowpass=f=3000,acompressor=threshold=-20dB:ratio=6,asoftclip=type=atan,volume=1.4"
MUSIC = "assets/audio/muzik-kaynak.mp3"

def run(args):
    subprocess.run(F + args, check=True)

def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True)
    return round(float(out.stdout.strip()), 2)

def narration(src, out, t0=0.0, t1=None, tempo=1.12, fade_in=False):
    trim = f"atrim={t0}:{t1}," if t1 else (f"atrim={t0}," if t0 else "")
    fi = "afade=t=in:d=0.03," if fade_in else ""
    run(["-i", src, "-af", f"{trim}asetpts=PTS-STARTPTS,atempo={tempo},{NARR},{fi}areverse,afade=t=in:d=0.15,areverse", "-ar", "48000", out])
    return dur(out)

def radio_voice(src, out, t0=0.0, t1=None, tempo=1.0, seed=21):
    tr = f"atrim={t0}:{t1}," if t1 else ""
    run(["-i", src, "-f", "lavfi", "-i", f"anoisesrc=color=pink:amplitude=0.04:seed={seed}",
         "-filter_complex", f"[0]{tr}asetpts=PTS-STARTPTS,atempo={tempo},{RADIO}[v];[1]highpass=f=1200,lowpass=f=5000[n];"
         f"[v][n]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-17:TP=-1.5,afade=t=in:d=0.02,areverse,afade=t=in:d=0.2,areverse",
         "-ar", "48000", out])
    return dur(out)

def music(src, out, total, end_start, bed=0.28, end=0.65):
    run(["-i", src, "-af", f"atrim=0:{total},asetpts=PTS-STARTPTS,volume='if(lt(t,{end_start}),{bed},if(lt(t,{end_start+0.7}),{bed}+(t-{end_start})/0.7*{end-bed},{end}))':eval=frame,"
         f"afade=t=in:d=0.4,afade=t=out:st={total-1.8}:d=1.8", "-ar", "48000", "-ac", "2", out])
    return dur(out)

def loop_music(src, out, total):
    """Kaynak parçadan uzunsa döngüye al (çapraz geçişli)."""
    d = dur(src)
    if d >= total + 0.5:
        run(["-i", src, "-t", str(total + 0.5), out]); return
    run(["-stream_loop", "1", "-i", src, "-t", str(total + 0.5), out])
