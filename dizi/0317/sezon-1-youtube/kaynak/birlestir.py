#!/usr/bin/env python3
"""Sezon 1 uzun YouTube videosu (1920x1080): giriş + (bölüm kartı + çerçeveli bölüm) x5 + kapanış.
Kullanım (sezon-1-youtube klasöründen): python3 kaynak/birlestir.py
Önce: python3 kaynak/cerceveleri-uret.py ve `hyperframes snapshot --no-end --output kareler --at 0.5,...,11.5`."""
import json, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
os.chdir(PROJ)
EPS = [("1", "Frekans"), ("2", "Daire 7"), ("3", "Babamın Adı"), ("4", "103.17"), ("5", "Son Frekans")]
K = lambda i: f"kareler/frame-{i:02d}-at-{i}.5s.png"
MUSIC = "../ortak/muzik-tema.mp3"
TMP = "renders/parcalar"; os.makedirs(TMP, exist_ok=True)
V = ["-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p", "-r", "30"]
A = ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
F = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]

def dur(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True)
    return float(o.stdout.strip())

def still(png, secs, out, music_from=0.0, vol=0.5):
    subprocess.run(F + ["-loop", "1", "-t", str(secs), "-i", png, "-ss", str(music_from), "-t", str(secs), "-i", MUSIC,
                        "-filter_complex", f"[1:a]volume={vol},afade=t=in:d=0.6,afade=t=out:st={secs-0.8}:d=0.8[a]",
                        "-map", "0:v", "-map", "[a]"] + V + A + ["-shortest", out], check=True)

def framed(png, ep_mp4, out):
    subprocess.run(F + ["-loop", "1", "-i", png, "-i", ep_mp4,
                        "-filter_complex", "[1:v]scale=608:1080,setsar=1[v];[0:v][v]overlay=656:0:shortest=1[o]",
                        "-map", "[o]", "-map", "1:a"] + V + A + [out], check=True)

parts, chapters, t = [], [], 0.0
p = f"{TMP}/00-giris.mp4"; still(K(0), 5.0, p, 0.0, 0.6); parts.append(p); chapters.append((t, "Giriş")); t += dur(p)
for n, name in EPS:
    i = int(n)
    c = f"{TMP}/{i}a-kart.mp4"; still(K(i), 2.5, c, 20.0 + i * 3, 0.45); parts.append(c)
    chapters.append((t, f"Bölüm {n} · {name}")); t += dur(c)
    e = f"{TMP}/{i}b-bolum.mp4"; framed(K(5 + i), f"../bolum-0{n}/renders/0317-bolum-0{n}.mp4", e); parts.append(e); t += dur(e)
p = f"{TMP}/99-kapanis.mp4"; still(K(11), 6.0, p, 60.0, 0.6); parts.append(p); chapters.append((t, "Kapanış")); t += dur(p)

with open(f"{TMP}/liste.txt", "w") as f:
    f.writelines(f"file '{os.path.basename(x)}'\n" for x in parts)
subprocess.run(F + ["-f", "concat", "-safe", "0", "-i", f"{TMP}/liste.txt", "-c", "copy", f"{TMP}/ham.mp4"], check=True)
subprocess.run(F + ["-i", f"{TMP}/ham.mp4", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11"] + A + ["-movflags", "+faststart", "renders/0317-sezon-1-youtube.mp4"], check=True)
subprocess.run(F + ["-i", "renders/0317-sezon-1-youtube.mp4", "-c:v", "libx264", "-preset", "medium", "-b:v", "2500k", "-maxrate", "3200k",
                    "-bufsize", "5000k", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", "renders/0317-sezon-1-telefon.mp4"], check=True)
fmt = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
json.dump([{"t": round(s, 2), "zaman": fmt(s), "baslik": b} for s, b in chapters], open("bolumler.json", "w"), ensure_ascii=False, indent=1)
print("toplam", fmt(t)); [print(fmt(s), b) for s, b in chapters]
