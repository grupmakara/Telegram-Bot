#!/usr/bin/env python3
"""Sezon 1 uzun video için 1920x1080 çerçeve ve bölüm kartları (her biri 1 sn'lik sabit kare)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PROJ, "..", "ortak"))
from kutuphane import _g, WOOD, LED_CSS  # noqa
led = _g["led"]; FONTS = _g["FONTS"]
EPS = [("1", "FREKANS"), ("2", "DAİRE 7"), ("3", "BABAMIN ADI"), ("4", "103.17"), ("5", "SON FREKANS")]

def clock(pid, text, scale, cx, cy):
    w, h = 980 * scale, 600 * scale
    return (f'<div style="position:absolute;left:{cx - w/2}px;top:{cy - h/2}px;width:980px;height:600px;transform:scale({scale});transform-origin:0 0">'
            f'<div class="clockbody" style="left:0;top:0"><div class="clockglass"><div>{led(pid, text)}</div></div>'
            f'<div class="clockfoot"><i></i><i></i><i></i></div></div></div>')

T = lambda txt, top, px, col, w=700, fam="Oswald", wt=700, left=None, extra="": (
    f'<div style="position:absolute;left:{left if left is not None else (1920-w)/2}px;width:{w}px;top:{top}px;text-align:center;'
    f'font-family:{fam};font-weight:{wt};font-size:{px}px;line-height:1.05;color:{col};{extra}">{txt}</div>')

frames = []
frames.append(("intro", clock("in", "03:17", 0.9, 960, 400) + T("SEZON 1 · TÜM BÖLÜMLER", 720, 84, "#f2e8d8", 1400) + T("Bir radyo gizemi", 830, 52, "#d6c3a4", 1000, wt=500)))
for n, name in EPS:
    frames.append((f"card{n}", clock(f"c{n}", "03:17", 0.7, 960, 380) + T(f"BÖLÜM {n}", 640, 64, "#d6c3a4", 1000, wt=500) + T(name, 720, 120, "#f2e8d8", 1400)))
for n, name in EPS:
    side = (clock(f"f{n}", "03:17", 0.5, 328, 420) + T("BİR RADYO GİZEMİ", 600, 40, "#d6c3a4", 560, left=48, wt=500, extra="letter-spacing:.08em;")
            + T(f"BÖLÜM {n}", 360, 52, "#d6c3a4", 560, left=1312, wt=500) + T(name, 430, 92, "#f2e8d8", 560, left=1312)
            + T("SEZON 1", 640, 40, "#a8957a", 560, left=1312, wt=500, extra="letter-spacing:.12em;")
            + '<div style="position:absolute;left:650px;top:0;width:620px;height:1080px;background:#000;box-shadow:0 0 60px rgba(0,0,0,.8)"></div>')
    frames.append((f"frame{n}", side))
frames.append(("outro", clock("out", "03:18", 0.7, 960, 360) + T("SEZON 1 SONU", 610, 110, "#f2e8d8", 1400) + T("Sezon 2 için abone ol, bildirimi aç.", 750, 56, "#d6c3a4", 1400, wt=500)))

clips = "\n".join(f'      <div id="{fid}" class="clip frame" data-start="{i}" data-duration="1" data-track-index="1"><div class="wood"></div><div class="vig"></div>{body}</div>'
                  for i, (fid, body) in enumerate(frames))
html = f"""<!doctype html>
<html lang="tr"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
{FONTS}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1920px; height:1080px; overflow:hidden; background:#120c09; }}
#root {{ position:relative; width:1920px; height:1080px; overflow:hidden; }}
.frame {{ position:absolute; inset:0; overflow:hidden; }}
.wood {{ position:absolute; inset:0; {WOOD} }}
.vig {{ position:absolute; inset:0; background: radial-gradient(ellipse at 50% 45%, rgba(0,0,0,.15) 30%, rgba(0,0,0,.65) 100%); }}
{LED_CSS}
</style></head>
<body>
  <div id="root" data-composition-id="main" data-start="0" data-duration="{len(frames)}" data-width="1920" data-height="1080">
{clips}
  </div>
  <script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = gsap.timeline({{ paused: true }}); window.__timelines["main"].set({{}}, {{}}, {len(frames)});</script>
</body></html>
"""
open(os.path.join(PROJ, "index.html"), "w").write(html)
fd = os.path.join(PROJ, "assets", "fonts"); os.makedirs(fd, exist_ok=True)
import shutil
for src in (os.path.join(PROJ, "..", "bolum-01", "assets", "fonts"), os.path.join(PROJ, "..", "ortak", "fonts")):
    for f in os.listdir(src): shutil.copy(os.path.join(src, f), fd)
print(" ".join(f"{i}:{fid}" for i, (fid, _) in enumerate(frames)))
