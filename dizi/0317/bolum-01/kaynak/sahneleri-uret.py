#!/usr/bin/env python3
"""03:17 - Bölüm 1 sahnelerini üretir (tek seferlik iskelet; çıktı düz HTML'dir, elle düzenlenebilir)."""
"""Kullanım (proje klasöründen): python3 kaynak/sahneleri-uret.py . kaynak/anlatim-transcript.json"""
import json, os, sys

PROJ = sys.argv[1]
FONTS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fontface.css")).read()
TR = json.load(open(sys.argv[2]))  # whisper transcript (ham anlatım)

# --- ham anlatım zamanını filmdeki zamana çevir (kesim + 1.1x hız) ---
def ft(t):
    if t < 23.5:
        return t / 1.1
    if t < 62.65:
        return 23.45 + (t - 24.40) / 1.1
    return 59.65 + (t - 62.7)

W, H = 1080, 1920

def scene(cid, css, body, js, dur, vars=None):
    va = (" data-composition-variables='" + json.dumps(vars, ensure_ascii=False) + "'") if vars else ""
    return f"""<template>
  <style>
{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #120c09; }}
    #root * {{ box-sizing: border-box; }}
    .shot {{ position: absolute; inset: 0; overflow: hidden; }}
    .full {{ position: absolute; inset: 0; }}
{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}"{va}>
{body}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
{js}
      tl.set({{}}, {{}}, {dur});
      window.__timelines["{cid}"] = tl;
    }})();
  </script>
</template>
"""

# ---------- ortak parçalar ----------
WOOD = ("background:"
        "repeating-linear-gradient(91deg, rgba(0,0,0,.20) 0 2px, transparent 2px 19px),"
        "repeating-linear-gradient(89deg, rgba(255,214,160,.06) 0 1px, transparent 1px 47px),"
        "repeating-linear-gradient(90.5deg, rgba(0,0,0,.12) 0 9px, transparent 9px 83px),"
        "linear-gradient(180deg, #55331c 0%, #432714 55%, #351e0f 100%);")
PLASTER = lambda c1, c2: (f"background: radial-gradient(ellipse at 30% 20%, rgba(255,255,255,.05), transparent 60%),"
                          f"repeating-radial-gradient(circle at 17% 33%, rgba(0,0,0,.035) 0 2px, transparent 2px 7px),"
                          f"linear-gradient(180deg, {c1}, {c2});")

# 7 segmentli LED rakamlar
SEGS = {"0": "abcdef", "1": "bc", "3": "abcdg", "7": "abc"}
def seg_polys(W_, H_, T):
    g = 5
    def hz(yc, x0, x1):
        x0 += g; x1 -= g
        return [(x0 + T/2, yc), (x0 + T, yc - T/2), (x1 - T, yc - T/2), (x1 - T/2, yc), (x1 - T, yc + T/2), (x0 + T, yc + T/2)]
    def vt(xc, y0, y1):
        y0 += g; y1 -= g
        return [(xc, y0 + T/2), (xc + T/2, y0 + T), (xc + T/2, y1 - T), (xc, y1 - T/2), (xc - T/2, y1 - T), (xc - T/2, y0 + T)]
    return {"a": hz(T/2, 0, W_), "g": hz(H_/2, 0, W_), "d": hz(H_ - T/2, 0, W_),
            "f": vt(T/2, 0, H_/2), "b": vt(W_ - T/2, 0, H_/2),
            "e": vt(T/2, H_/2, H_), "c": vt(W_ - T/2, H_/2, H_)}

def led(prefix, text="03:17", dw=170, dh=300, T=34, gap=36, colon=60):
    polys = seg_polys(dw, dh, T)
    x = 0; parts = []; i = 0
    for ch in text:
        if ch == ":":
            cx = x + colon/2
            parts.append(f'<g id="{prefix}-colon" class="led-colon">'
                         f'<rect x="{cx-15}" y="{dh*0.28}" width="30" height="30" rx="4" class="on"/>'
                         f'<rect x="{cx-15}" y="{dh*0.66}" width="30" height="30" rx="4" class="on"/></g>')
            x += colon + gap
            continue
        segs = []
        for s, pts in polys.items():
            cls = "on" if s in SEGS[ch] else "off"
            p = " ".join(f"{px+x:.1f},{py:.1f}" for px, py in pts)
            segs.append(f'<polygon class="{cls}" points="{p}"/>')
        parts.append(f'<g id="{prefix}-d{i}">' + "".join(segs) + "</g>")
        i += 1
        x += dw + gap
    total = x - gap
    return (f'<svg class="led" viewBox="-20 -10 {total+40} {dh+20}" width="{total+40}" height="{dh+20}">'
            f'<g transform="skewX(-6) translate(18 0)">{"".join(parts)}</g></svg>')

LED_CSS = """
    .led .on { fill: #ff2d1e; }
    .led .off { fill: #2a0705; }
    .clockbody { position: absolute; left: 50px; width: 980px; height: 600px; border-radius: 46px;
      background: linear-gradient(180deg, #2a2a2c 0%, #121214 9%, #0b0b0c 100%);
      box-shadow: 0 40px 60px rgba(0,0,0,.55), inset 0 2px 0 rgba(255,255,255,.12); }
    .clockglass { position: absolute; left: 40px; top: 60px; right: 40px; bottom: 120px; border-radius: 22px;
      background: radial-gradient(ellipse at 50% 40%, #24070a, #120304 70%);
      box-shadow: inset 0 0 0 3px #050505, inset 0 30px 40px rgba(255,255,255,.035);
      display: flex; align-items: center; justify-content: center; }
    .clockfoot { position: absolute; left: 0; right: 0; bottom: 36px; height: 40px; display: flex; justify-content: center; gap: 26px; }
    .clockfoot i { display: block; width: 70px; height: 22px; border-radius: 11px; background: #1d1d1f; box-shadow: inset 0 2px 0 rgba(255,255,255,.08); }
"""

def clock_markup(prefix, top):
    return f"""
      <div class="clockbody" style="top:{top}px">
        <div class="clockglass"><div id="{prefix}-led">{led(prefix)}</div></div>
        <div class="clockfoot"><i></i><i></i><i></i></div>
      </div>"""

def blink(sel, start, end, period=0.5):
    out = []
    t = start + period
    on = False
    while t < end:
        out.append(f'      tl.set("{sel}", {{ opacity: {1 if on else 0.12} }}, {t:.2f});')
        on = not on
        t += period
    return "\n".join(out)

NOISE_JS = """
      function mulberry32(a) { return function () { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
        t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
      function drawNoise(cv, frame) {
        const ctx = cv.getContext("2d"); const w = cv.width, h = cv.height;
        const img = ctx.createImageData(w, h); const r = mulberry32(frame * 7919 + 13);
        const band = (frame * 23) % h;
        for (let y = 0; y < h; y++) { const lift = Math.abs(y - band) < 10 ? 60 : 0;
          for (let x = 0; x < w; x++) { const i = (y * w + x) * 4; const v = Math.min(255, ((r() * 235) | 0) + lift);
            img.data[i] = v; img.data[i + 1] = v; img.data[i + 2] = v; img.data[i + 3] = 255; } }
        ctx.putImageData(img, 0, 0);
      }
      const NOISE = Array.from(document.querySelectorAll("canvas.noise[data-owner='OWNER']"));
      function renderNoise(t) { const f = Math.round(t * 30); NOISE.forEach((cv) => drawNoise(cv, f)); }
      window.addEventListener("hf-seek", (e) => renderNoise(e.detail.time));
      renderNoise(0);
"""

TUBES_CSS = """
    .tube { position: absolute; bottom: 0; width: 132px; height: 330px; border-radius: 66px 66px 14px 14px;
      background: linear-gradient(90deg, rgba(255,255,255,.06), rgba(210,222,230,.20) 30%, rgba(255,255,255,.05) 60%, rgba(210,222,230,.14));
      box-shadow: inset 0 0 0 3px rgba(225,235,240,.32); }
    .tube .getter { position: absolute; left: 14px; right: 14px; top: 10px; height: 56px; border-radius: 52px 52px 8px 8px;
      background: linear-gradient(180deg, #d9d9d6, #6d6e70 60%, rgba(80,80,82,.0)); opacity: .85; }
    .tube .plate { position: absolute; left: 34px; right: 34px; top: 92px; height: 170px; border-radius: 6px;
      background: linear-gradient(90deg, #2a2b2d, #4a4b4e 50%, #2a2b2d); }
    .tube .fil { position: absolute; left: 62px; width: 8px; top: 110px; height: 150px; border-radius: 4px; background: #3a3634; }
    .tube .heat { position: absolute; inset: 0; border-radius: inherit; opacity: 0;
      background: radial-gradient(ellipse at 50% 58%, rgba(255,150,60,.55), rgba(255,120,40,.12) 45%, transparent 70%); }
    .tube .fil-hot { position: absolute; left: 62px; width: 8px; top: 110px; height: 150px; border-radius: 4px; background: #ffb060; opacity: 0; }
    .tube .pins { position: absolute; left: 20px; right: 20px; bottom: -26px; height: 26px; background: #1b1b1c; border-radius: 0 0 8px 8px; }
    .chassis { position: absolute; left: 90px; width: 900px; height: 360px; border-radius: 10px;
      background: linear-gradient(180deg, #8a8d90 0%, #5d6064 18%, #45484c 100%);
      box-shadow: 0 30px 50px rgba(0,0,0,.6), inset 0 2px 0 rgba(255,255,255,.35); }
    .chassis .screw { position: absolute; width: 26px; height: 26px; border-radius: 50%;
      background: radial-gradient(circle at 40% 35%, #d6d6d6, #6a6a6a 70%); }
    .chassis .xfmr { position: absolute; right: 70px; top: 60px; width: 180px; height: 200px; border-radius: 8px;
      background: repeating-linear-gradient(180deg, #2c2c2e 0 6px, #3a3a3c 6px 12px); }
    .tuberow { position: absolute; left: 150px; width: 640px; height: 330px; }
"""

def tubes(prefix, top):
    xs = [0, 170, 340, 510]
    t = "".join(f'<div class="tube" id="{prefix}-t{i}" style="left:{x}px"><div class="getter"></div><div class="plate"></div>'
                f'<div class="fil"></div><div class="fil-hot" id="{prefix}-f{i}"></div><div class="heat" id="{prefix}-h{i}"></div><div class="pins"></div></div>'
                for i, x in enumerate(xs))
    return f"""
        <div class="tuberow" style="top:{top}px">{t}</div>
        <div class="chassis" style="top:{top+356}px">
          <div class="screw" style="left:30px;top:30px"></div><div class="screw" style="right:30px;top:30px"></div>
          <div class="screw" style="left:30px;bottom:30px"></div><div class="screw" style="right:30px;bottom:30px"></div>
          <div class="xfmr"></div>
        </div>"""

DIAL_CSS = """
    .amber { background: radial-gradient(ellipse at 50% 45%, #ffd27e 0%, #f1a845 45%, #c06d1f 100%); }
    .needle { position: absolute; width: 10px; border-radius: 5px; background: #a51d16; box-shadow: 2px 0 0 rgba(0,0,0,.25); }
    .scale-ink { fill: #2a1608; }
"""

def scale_strip(width, y_num, y_tick, start=86, step_px=170):
    # 2 MHz başına step_px; ara çizgiler 0.2 MHz
    items = []
    mhz = start
    x = 60
    while x < width - 60:
        items.append(f'<text x="{x}" y="{y_num}" text-anchor="middle" class="scale-ink" style="font-family:Oswald;font-weight:500;font-size:116px">{mhz}</text>')
        for k in range(10):
            tx = x + k * step_px / 10
            h = 110 if k == 0 else (70 if k == 5 else 40)
            items.append(f'<rect x="{tx-3:.1f}" y="{y_tick}" width="6" height="{h}" class="scale-ink"/>')
        mhz += 2
        x += step_px
    items.append(f'<rect x="0" y="{y_tick-14}" width="{width}" height="8" class="scale-ink"/>')
    return f'<svg width="{width}" height="{y_tick+140}" viewBox="0 0 {width} {y_tick+140}">{"".join(items)}</svg>'

files = {}

# ---------------- 1. clock (0 - 3.23) ----------------
d = 3.23
files["clock"] = scene("clock", LED_CSS + f"""
    #clock-wall {{ {PLASTER('#17120f', '#0f0b09')} }}
    #clock-blinds {{ position:absolute; right:-120px; top:120px; width:820px; height:900px; opacity:.9;
      background: repeating-linear-gradient(-18deg, rgba(150,165,190,.07) 0 46px, transparent 46px 104px); }}
    #clock-table {{ position:absolute; left:0; right:0; top:1180px; bottom:0; {WOOD} box-shadow: inset 0 14px 18px rgba(0,0,0,.5); }}
    #clock-hook {{ position:absolute; left:120px; right:120px; top:330px; text-align:center; color:#efe6d8;
      font-family:Oswald; font-weight:700; font-size:92px; line-height:1; letter-spacing:.01em; }}
""", f"""
    <div id="clock-cam" class="full">
      <div id="clock-wall" class="full"></div>
      <div id="clock-blinds"></div>
      <div id="clock-table"></div>
      {clock_markup('clock', 580)}
    </div>
    <div id="clock-hook" data-var-text="hook">HER GECE AYNI SAATTE</div>
""", f"""
      tl.fromTo("#clock-cam", {{ scale: 1 }}, {{ scale: 1.07, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 48%" }}, 0);
{blink('#clock-colon', 0, 2.9)}
      tl.set("#clock-led", {{ opacity: 0.3 }}, 2.93); tl.set("#clock-led", {{ opacity: 1 }}, 2.99);
      tl.set("#clock-led", {{ opacity: 0.4 }}, 3.07); tl.set("#clock-led", {{ opacity: 1 }}, 3.12);
""", d, [{"id":"hook","type":"string","label":"Açılış cümlesi","default":"HER GECE AYNI SAATTE"}])

# ---------------- 2. radio turns on (3.23 - 6.33) ----------------
d = 3.10
files["radio"] = scene("radio", DIAL_CSS + f"""
    #radio-wall {{ {PLASTER('#2c2f29', '#20231e')} }}
    #radio-table {{ position:absolute; left:0; right:0; top:1330px; bottom:0; {WOOD} box-shadow: inset 0 16px 20px rgba(0,0,0,.5); }}
    #radio-cab {{ position:absolute; left:90px; top:380px; width:900px; height:960px;
      border-radius: 420px 420px 40px 40px / 300px 300px 40px 40px; {WOOD}
      box-shadow: 0 40px 70px rgba(0,0,0,.6), inset 0 0 0 14px rgba(30,16,7,.55), inset 0 24px 30px rgba(255,220,170,.10); }}
    #radio-dial {{ position:absolute; left:80px; top:220px; width:740px; height:240px; border-radius:20px; overflow:hidden;
      background:#2b1d12; box-shadow: inset 0 0 0 8px #1e1208, 0 3px 0 rgba(255,230,190,.12); }}
    #radio-light {{ position:absolute; inset:0; opacity:0; }}
    #radio-scale {{ position:absolute; left:0; top:0; transform-origin:0 0; }}
    #radio-needle {{ left:40px; top:24px; height:192px; }}
    #radio-grille {{ position:absolute; left:150px; top:510px; width:600px; height:300px; border-radius:22px;
      background: repeating-linear-gradient(0deg, #7b5d3e 0 3px, #684c32 3px 6px), #6b4f34;
      box-shadow: inset 0 0 0 8px #2e1a0c, inset 0 10px 24px rgba(0,0,0,.45); }}
    #radio-grille i {{ position:absolute; top:8px; bottom:8px; width:22px; background: linear-gradient(90deg,#2a170a,#4a2c16,#2a170a); }}
    .knob {{ position:absolute; top:850px; width:130px; height:130px; border-radius:50%;
      background: radial-gradient(circle, #2b211b 0 34%, transparent 35%), repeating-conic-gradient(#17110d 0 7deg, #2c221c 7deg 14deg);
      box-shadow: 0 10px 16px rgba(0,0,0,.55), inset 0 3px 0 rgba(255,255,255,.08); }}
""", f"""
    <div id="radio-cam" class="full">
      <div id="radio-wall" class="full"></div>
      <div id="radio-table"></div>
      <div id="radio-cab">
        <div id="radio-dial">
          <div id="radio-light" class="amber"></div>
          <div id="radio-scale" data-layout-ignore>{scale_strip(1700, 120, 150, start=88, step_px=150).replace('font-size:116px', 'font-size:64px').replace('height="110"', 'height="54"').replace('height="70"', 'height="34"').replace('height="40"', 'height="20"')}</div>
          <div id="radio-needle" class="needle"></div>
        </div>
        <div id="radio-grille"><i style="left:180px"></i><i style="left:289px"></i><i style="left:398px"></i></div>
        <div class="knob" style="left:110px"></div><div class="knob" style="right:110px"></div>
      </div>
    </div>
""", f"""
      tl.set("#radio-scale", {{ scale: 0.5 }}, 0);
      tl.fromTo("#radio-cam", {{ scale: 1 }}, {{ scale: 1.045, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 40%" }}, 0);
      tl.set("#radio-light", {{ opacity: 0 }}, 0);
      tl.set("#radio-light", {{ opacity: 0.55 }}, 0.08); tl.set("#radio-light", {{ opacity: 0.05 }}, 0.15);
      tl.set("#radio-light", {{ opacity: 0.75 }}, 0.24); tl.set("#radio-light", {{ opacity: 0.25 }}, 0.31);
      tl.to("#radio-light", {{ opacity: 1, duration: 0.25, ease: "power2.out" }}, 0.4);
      tl.fromTo("#radio-needle", {{ x: 0 }}, {{ x: 440, duration: 1.3, ease: "power3.out" }}, 0.35);
      tl.to("#radio-needle", {{ x: 452, duration: 0.09, ease: "sine.inOut", yoyo: true, repeat: 11 }}, 1.65);
""", d)

# ---------------- 3. power: plug + battery (6.33 - 10.49) ----------------
d = 4.16
files["power"] = scene("power", f"""
    #pw-a-floor {{ position:absolute; left:0; right:0; top:380px; bottom:-200px;
      background: repeating-linear-gradient(90deg, transparent 0 176px, rgba(0,0,0,.55) 176px 181px),
                  repeating-linear-gradient(91deg, rgba(0,0,0,.18) 0 2px, transparent 2px 17px),
                  linear-gradient(180deg, #4a3020, #2d1c10); }}
    #pw-a-wall {{ position:absolute; left:0; right:0; top:0; height:380px; {PLASTER('#2c2f29', '#262923')} }}
    #pw-a-base {{ position:absolute; left:0; right:0; top:300px; height:80px; background: linear-gradient(180deg,#5a4532,#3b2c1f); box-shadow: 0 6px 10px rgba(0,0,0,.5); }}
    #pw-a-socket {{ position:absolute; left:760px; top:120px; width:150px; height:150px; border-radius:16px;
      background: linear-gradient(180deg,#d8cfbd,#b9af9b); box-shadow: 0 6px 10px rgba(0,0,0,.45); }}
    #pw-a-socket i {{ position:absolute; top:62px; width:22px; height:22px; border-radius:50%; background:#1b1612; }}
    #pw-b-panel {{ background: radial-gradient(circle, #2a1d12 5px, transparent 6px) 0 0 / 38px 38px, linear-gradient(180deg,#6a513a,#4e3a28); }}
    #pw-b-bay {{ position:absolute; left:170px; top:560px; width:740px; height:520px; border-radius:18px; background:#120c08;
      box-shadow: inset 0 0 0 10px #2a1c12, inset 0 30px 50px rgba(0,0,0,.8); }}
    .slot {{ position:absolute; left:70px; right:70px; height:150px; border-radius:75px; border:4px dashed rgba(190,170,140,.22); }}
    .pm {{ position:absolute; font-family:Oswald; font-weight:700; font-size:64px; color:rgba(200,180,150,.35); }}
    #pw-b-beam {{ position:absolute; left:-660px; top:-420px; width:2400px; height:2760px;
      background: radial-gradient(circle 430px at 1200px 1250px, rgba(255,240,200,.10) 0, rgba(0,0,0,.0) 40%, rgba(0,0,0,.86) 78%); }}
""", f"""
    <div id="pw-a" class="shot clip" data-start="0" data-duration="2.02">
      <div id="pw-a-cam" class="full">
        <div id="pw-a-wall"></div><div id="pw-a-base"></div>
        <div id="pw-a-socket"><i style="left:38px"></i><i style="left:90px"></i></div>
        <div id="pw-a-floor"></div>
        <svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920">
          <path d="M 150 -40 C 140 420, 470 520, 430 760 S 520 1080, 640 1060" fill="none" stroke="#1a110b" stroke-width="30" stroke-linecap="round" transform="translate(6 10)" opacity=".5"/>
          <path d="M 150 -40 C 140 420, 470 520, 430 760 S 520 1080, 640 1060" fill="none" stroke="#6b4a33" stroke-width="26" stroke-linecap="round"/>
          <path d="M 150 -40 C 140 420, 470 520, 430 760 S 520 1080, 640 1060" fill="none" stroke="rgba(255,220,180,.18)" stroke-width="6" stroke-dasharray="10 12" stroke-linecap="round"/>
          <g transform="translate(640 1060) rotate(-20)">
            <rect x="-10" y="-62" width="190" height="124" rx="26" fill="#141110"/>
            <rect x="0" y="-52" width="170" height="30" rx="14" fill="rgba(255,255,255,.08)"/>
            <rect x="178" y="-40" width="92" height="20" rx="8" fill="#c9a24a"/>
            <rect x="178" y="20" width="92" height="20" rx="8" fill="#c9a24a"/>
          </g>
        </svg>
      </div>
    </div>
    <div id="pw-b" class="shot clip" data-start="2.02" data-duration="2.14">
      <div id="pw-b-panel" class="full"></div>
      <div id="pw-b-bay">
        <div class="slot" style="top:90px"></div><div class="slot" style="top:280px"></div>
        <svg class="full" width="740" height="520" viewBox="0 0 740 520">
          <polyline points="660,95 690,115 660,135 690,155 660,175 690,195 660,215" fill="none" stroke="#b9b8b0" stroke-width="7"/>
          <polyline points="660,285 690,305 660,325 690,345 660,365 690,385 660,405" fill="none" stroke="#b9b8b0" stroke-width="7"/>
          <rect x="44" y="120" width="16" height="70" fill="#b9b8b0"/><rect x="44" y="310" width="16" height="70" fill="#b9b8b0"/>
        </svg>
        <div class="pm" style="left:110px;top:130px">+</div><div class="pm" style="left:110px;top:318px">+</div>
      </div>
      <div id="pw-b-beam"></div>
    </div>
""", f"""
      tl.fromTo("#pw-a-cam", {{ y: 0, scale: 1 }}, {{ y: -150, scale: 1.06, duration: 2.02, ease: "sine.inOut", transformOrigin: "60% 50%" }}, 0);
      tl.fromTo("#pw-b-beam", {{ x: -520, y: 160 }}, {{ x: 0, y: 0, duration: 1.1, ease: "power2.out" }}, 2.02);
      tl.to("#pw-b-beam", {{ x: 40, duration: 1.0, ease: "sine.inOut" }}, 3.12);
""", d)

# ---------------- 4. dial: voice, calendar, name (10.49 - 23.45) ----------------
d = 12.96
EMRE = "EMRE KAYA"
letters = []
li = 0
for ch in EMRE:
    if ch == " ":
        letters.append("<br>")
    else:
        letters.append(f'<span id="dl-c-l{li}" class="tl">{ch}</span>'); li += 1
files["dial"] = scene("dial", DIAL_CSS + f"""
    #dl-a-glass, #dl-c-glass {{ position:absolute; inset:0; }}
    #dl-a-vig, #dl-c-vig {{ position:absolute; inset:0; background: radial-gradient(ellipse at 50% 45%, transparent 55%, rgba(60,25,5,.55) 100%); }}
    #dl-a-strip {{ position:absolute; left:0; top:520px; }}
    #dl-a-needle {{ left:535px; top:380px; height:820px; width:14px; border-radius:7px; }}
    #dl-a-grime {{ position:absolute; inset:0; opacity:.5;
      background: radial-gradient(circle at 20% 70%, rgba(80,40,10,.25), transparent 30%), radial-gradient(circle at 80% 25%, rgba(80,40,10,.2), transparent 25%); }}
    #dl-b-wall {{ {PLASTER('#3c3f37', '#2e312a')} }}
    #dl-b-cal {{ position:absolute; left:210px; top:330px; width:660px; height:720px; background:#ebe5d7;
      box-shadow: 0 26px 40px rgba(0,0,0,.5); }}
    #dl-b-cal .band {{ position:absolute; left:0; right:0; top:0; height:150px; background:#a3241c; color:#f6efe2;
      font-family:Oswald; font-weight:700; font-size:80px; line-height:150px; text-align:center; letter-spacing:.06em; }}
    #dl-b-cal .num {{ position:absolute; left:0; right:0; top:160px; text-align:center; font-family:Oswald; font-weight:700;
      font-size:360px; line-height:1; color:#1d1a17; }}
    #dl-b-cal .day {{ position:absolute; left:0; right:0; top:560px; text-align:center; font-family:Oswald; font-weight:500;
      font-size:104px; line-height:1; color:#1d1a17; letter-spacing:.05em; }}
    #dl-b-nail {{ position:absolute; left:528px; top:302px; width:24px; height:24px; border-radius:50%; background: radial-gradient(circle at 40% 35%, #cfcfcf, #555); }}
    #dl-c-name {{ position:absolute; left:100px; right:100px; top:560px; text-align:left; padding-left:90px;
      font-family:'Courier Prime'; font-weight:700; font-size:210px; line-height:1.08; color:#2a1608; }}
    .tl {{ display:inline-block; }}
""", f"""
    <div id="dl-a" class="shot clip" data-start="0" data-duration="7.27">
      <div id="dl-a-glass" class="amber"></div>
      <div id="dl-a-strip" data-layout-ignore>{scale_strip(2600, 150, 250, start=90, step_px=300)}</div>
      <div id="dl-a-grime"></div>
      <div id="dl-a-needle" class="needle"></div>
      <div id="dl-a-vig"></div>
    </div>
    <div id="dl-b" class="shot clip" data-start="7.27" data-duration="3.93">
      <div id="dl-b-wall" class="full"></div>
      <div id="dl-b-cal">
        <div class="band">KASIM</div><div class="num">24</div><div class="day">SALI</div>
        <svg class="full" width="660" height="720" viewBox="0 0 660 720" style="position:absolute;left:0;top:0">
          <ellipse id="dl-b-ring" cx="330" cy="350" rx="230" ry="180" fill="none" stroke="#b0261c" stroke-width="14"
            stroke-linecap="round" transform="rotate(-8 330 350)" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" opacity="0"/>
        </svg>
      </div>
      <div id="dl-b-nail"></div>
    </div>
    <div id="dl-c" class="shot clip" data-start="11.2" data-duration="1.76">
      <div id="dl-c-glass" class="amber"></div>
      <div id="dl-c-vig"></div>
      <div id="dl-c-name" data-layout-allow-overflow>{''.join(letters)}</div>
    </div>
""", f"""
      tl.fromTo("#dl-a-strip", {{ x: 0 }}, {{ x: -1290, duration: 5.3, ease: "power2.inOut" }}, 0);
      tl.to("#dl-a-strip", {{ x: -1296, duration: 0.07, ease: "sine.inOut", yoyo: true, repeat: 3 }}, 5.3);
      tl.fromTo("#dl-a-needle", {{ x: 0 }}, {{ x: 5, duration: 0.11, ease: "sine.inOut", yoyo: true, repeat: 47 }}, 0);
      tl.fromTo("#dl-b-cal", {{ scale: 1.22, rotation: -10, opacity: 0 }}, {{ scale: 1, rotation: -2, opacity: 1, duration: 0.3, ease: "power4.out" }}, 7.27);
      tl.set("#dl-b-ring", {{ opacity: 1 }}, 8.6);
      tl.to("#dl-b-ring", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 0.7, ease: "power2.inOut" }}, 8.6);
      tl.fromTo("#dl-c-name", {{ scale: 1 }}, {{ scale: 1.05, duration: 1.76, ease: "none", transformOrigin: "30% 50%" }}, 11.2);
{chr(10).join(f'      tl.fromTo("#dl-c-l{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.02 }}, {11.24 + i*0.14:.2f});' for i in range(li))}
""", d)

# ---------------- 5. flat: door, clock+calendar, chair (23.45 - 35.90) ----------------
d = 12.45
TAPE = "POLİS · GİRMEYİNİZ · " * 6
files["flat"] = scene("flat", f"""
    #fl-a-wall {{ {PLASTER('#4b5046', '#3a3e36')} }}
    #fl-a-door {{ position:absolute; left:220px; top:330px; width:640px; height:1260px;
      background: repeating-linear-gradient(90deg, rgba(0,0,0,.16) 0 2px, transparent 2px 21px), linear-gradient(180deg,#432817,#2e1b0f);
      box-shadow: 0 0 0 22px #2a1a0e, 0 30px 60px rgba(0,0,0,.6); }}
    .panel {{ position:absolute; left:70px; right:70px; border-radius:6px; box-shadow: inset 6px 6px 10px rgba(0,0,0,.45), inset -4px -4px 8px rgba(255,210,160,.06); }}
    #fl-a-plate {{ position:absolute; left:240px; top:130px; width:160px; height:120px; border-radius:50%;
      background: radial-gradient(ellipse at 40% 30%, #f0d48a, #a07c2c 75%); box-shadow: 0 6px 10px rgba(0,0,0,.5);
      font-family:Oswald; font-weight:700; font-size:92px; line-height:120px; text-align:center; color:#2b1d0c; }}
    #fl-a-knob {{ position:absolute; left:540px; top:640px; width:64px; height:64px; border-radius:50%;
      background: radial-gradient(circle at 35% 30%, #f3d98f, #8a6a22 75%); box-shadow: 0 8px 12px rgba(0,0,0,.5); }}
    .tape {{ position:absolute; left:-200px; width:1500px; height:96px; background:#efc31a; color:#141210; overflow:hidden; white-space:nowrap;
      font-family:Oswald; font-weight:700; font-size:50px; line-height:96px; letter-spacing:.04em; box-shadow: 0 10px 16px rgba(0,0,0,.45); }}
    #fl-b-wall {{ background: radial-gradient(circle at 50% 50%, rgba(255,255,255,.05) 0 18px, transparent 19px) 0 0 / 110px 110px,
      radial-gradient(circle at 50% 50%, rgba(0,0,0,.08) 0 34px, transparent 35px) 55px 55px / 110px 110px, linear-gradient(180deg,#5b634f,#434a3b); }}
    #fl-b-clock {{ position:absolute; left:310px; top:300px; width:460px; height:460px; border-radius:50%;
      background: radial-gradient(circle, #ebe5d6 0 62%, #d9d1bd 66%, #3a2414 67% 76%, #241508 77%);
      box-shadow: 0 30px 50px rgba(0,0,0,.5); }}
    #fl-b-cal {{ position:absolute; left:370px; top:800px; width:340px; height:260px; background:#ddd5c1; box-shadow: 0 20px 30px rgba(0,0,0,.45); }}
    #fl-b-cal .band {{ height:70px; background:#7d2a1f; color:#efe6d6; font-family:Oswald; font-weight:700; font-size:44px; line-height:70px; text-align:center; letter-spacing:.06em; }}
    #fl-b-cal .yr {{ text-align:center; font-family:Oswald; font-weight:700; font-size:130px; line-height:190px; color:#24201b; }}
    #fl-b-dust {{ position:absolute; inset:0; }}
    #fl-c-wall {{ {PLASTER('#2d2b27', '#1d1b18')} }}
    #fl-c-light {{ position:absolute; left:560px; top:360px; width:420px; height:640px; background: linear-gradient(180deg, rgba(222,200,158,.42), rgba(222,200,158,.16));
      transform: skewY(-12deg); }}
    #fl-c-floor {{ position:absolute; left:0; right:0; top:1250px; bottom:0; background: linear-gradient(180deg,#191512,#0e0b09); }}
""", f"""
    <div id="fl-a" class="shot clip" data-start="0" data-duration="2.63">
      <div id="fl-a-cam" class="full">
        <div id="fl-a-wall" class="full"></div>
        <div id="fl-a-door">
          <div class="panel" style="top:300px;height:380px"></div><div class="panel" style="top:760px;height:420px"></div>
          <div id="fl-a-plate">7</div><div id="fl-a-knob"></div>
        </div>
        <div class="tape" data-layout-ignore style="top:880px;transform:rotate(-13deg)">{TAPE}</div>
        <div class="tape" data-layout-ignore style="top:1040px;transform:rotate(9deg)">{TAPE}</div>
      </div>
    </div>
    <div id="fl-b" class="shot clip" data-start="2.63" data-duration="5.53">
      <div id="fl-b-cam" class="full">
        <div id="fl-b-wall" class="full"></div>
        <div id="fl-b-clock">
          <svg class="full" width="460" height="460" viewBox="0 0 580 580" style="position:absolute;left:0;top:0">
            {''.join(f'<rect x="284" y="78" width="12" height="{44 if k%3==0 else 22}" fill="#2a241d" transform="rotate({k*30} 290 290)"/>' for k in range(12))}
            <rect x="282" y="160" width="16" height="140" rx="8" fill="#1e1a15" transform="rotate(98.5 290 290)"/>
            <rect x="285" y="100" width="10" height="200" rx="5" fill="#1e1a15" transform="rotate(102 290 290)"/>
            <g id="fl-b-sec"><rect x="288" y="92" width="4" height="230" fill="#a8231a"/></g>
            <circle cx="290" cy="290" r="16" fill="#1e1a15"/>
          </svg>
        </div>
        <div id="fl-b-cal"><div class="band">KASIM</div><div class="yr">1985</div></div>
        <svg id="fl-b-dust" width="1080" height="1920" viewBox="0 0 1080 1920">DUST</svg>
      </div>
    </div>
    <div id="fl-c" class="shot clip" data-start="8.16" data-duration="4.29">
      <div id="fl-c-cam" class="full">
        <div id="fl-c-wall" class="full"></div>
        <div id="fl-c-light"></div>
        <div id="fl-c-floor"></div>
        <svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">
          <g fill="#0b0a09">
            <rect x="372" y="1060" width="22" height="200"/><rect x="686" y="1060" width="22" height="200"/>
            <rect x="350" y="1030" width="380" height="40" rx="8"/>
            <path d="M 540 640 m -78 0 a 78 92 0 1 0 156 0 a 78 92 0 1 0 -156 0"/>
            <path d="M 500 712 L 580 712 L 590 760 C 690 770, 740 820, 752 900 L 772 1040 L 308 1040 L 328 900 C 340 820, 390 770, 490 760 Z"/>
            <rect x="380" y="880" width="20" height="160"/><rect x="680" y="880" width="20" height="160"/>
          </g>
        </svg>
      </div>
    </div>
""", f"""
      tl.fromTo("#fl-a-cam", {{ scale: 1 }}, {{ scale: 1.13, duration: 2.63, ease: "sine.inOut", transformOrigin: "50% 25%" }}, 0);
      tl.fromTo("#fl-b-cam", {{ y: 30, scale: 1.02 }}, {{ y: -10, scale: 1.08, duration: 5.53, ease: "sine.inOut", transformOrigin: "50% 50%" }}, 2.63);
      tl.fromTo("#fl-b-sec", {{ rotation: 208 }}, {{ rotation: 210.5, duration: 0.5, ease: "power4.out", yoyo: true, repeat: 10, svgOrigin: "290 290" }}, 2.63);
      tl.fromTo("#fl-c-cam", {{ scale: 1 }}, {{ scale: 1.09, duration: 4.29, ease: "sine.inOut", transformOrigin: "50% 45%" }}, 8.16);
""", d)
import random
rng = random.Random(1985)
dust = "".join(f'<circle cx="{rng.randint(20,1060)}" cy="{rng.randint(200,1700)}" r="{rng.choice([1.5,2,2.5,3])}" fill="rgba(230,225,210,{rng.choice([.12,.18,.25])})"/>' for _ in range(70))
files["flat"] = files["flat"].replace("DUST", dust)

# ---------------- 6. six: tally + list + stamp (35.90 - 43.27) ----------------
d = 7.37
NAMES = ["EMRE KAYA", "SELİN AKTAŞ", "MURAT DEMİR", "AYŞE KORKMAZ", "CAN ÖZTÜRK", "ZEYNEP ARSLAN"]
tally = [("M 250 560 L 262 1060", 0.06), ("M 380 550 L 386 1070", 0.30), ("M 510 560 L 506 1060", 0.54),
         ("M 640 552 L 648 1066", 0.78), ("M 190 980 L 720 600", 1.02), ("M 840 560 L 846 1064", 1.30)]
files["six"] = scene("six", f"""
    #sx-a-wall {{ {PLASTER('#77736a', '#5f5b53')} }}
    #sx-b-desk {{ {WOOD} }}
    #sx-b-paper {{ position:absolute; left:70px; top:250px; width:940px; height:1320px; background:#dcd7cb;
      background-image: repeating-linear-gradient(180deg, transparent 0 119px, rgba(60,80,120,.12) 119px 121px);
      box-shadow: 0 30px 50px rgba(0,0,0,.55); transform: rotate(-1.5deg); }}
    .nm {{ position:absolute; left:110px; font-family:'Courier Prime'; font-weight:700; font-size:66px; line-height:1; color:#1f1c18; white-space:nowrap; }}
    #sx-b-stamp {{ position:absolute; left:190px; top:330px; width:620px; height:250px; border:12px solid #b3221a; outline:6px solid #b3221a; outline-offset:12px;
      color:#b3221a; font-family:Oswald; font-weight:700; font-size:150px; line-height:226px; text-align:center; letter-spacing:.04em; opacity:0; mix-blend-mode:multiply; }}
""", f"""
    <div id="sx-a" class="shot clip" data-start="0" data-duration="1.78">
      <div id="sx-a-wall" class="full"></div>
      <svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">
        {''.join(f'<path id="sx-a-s{i}" d="{p}" fill="none" stroke="#1d1b18" stroke-width="30" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" opacity="0"/>' for i,(p,_) in enumerate(tally))}
      </svg>
    </div>
    <div id="sx-b" class="shot clip" data-start="1.78" data-duration="5.59">
      <div id="sx-b-desk" class="full"></div>
      <div id="sx-b-shake" class="full">
        <div id="sx-b-paper">
          {''.join(f'<div id="sx-b-n{i}" class="nm" style="top:{150 + i*121}px">{n}</div>' for i,n in enumerate(NAMES))}
          <div id="sx-b-stamp" data-layout-allow-overlap data-var-text="daire">DAİRE 7</div>
        </div>
      </div>
    </div>
""", "\n".join(f'      tl.set("#sx-a-s{i}", {{ opacity: 1 }}, {t}); tl.to("#sx-a-s{i}", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 0.16, ease: "power2.in" }}, {t});' for i,(_,t) in enumerate(tally)) + "\n" +
"\n".join(f'      tl.fromTo("#sx-b-n{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.03 }}, {1.82 + i*0.27:.2f});' for i in range(6)) + """
      tl.fromTo("#sx-b-stamp", { opacity: 0, scale: 1.9, rotation: -16 }, { opacity: 0.92, scale: 1, rotation: -9, duration: 0.14, ease: "power3.in" }, 4.98);
      tl.fromTo("#sx-b-shake", { x: 0, y: 0 }, { x: -7, y: 5, duration: 0.05, ease: "none", yoyo: true, repeat: 3 }, 5.12);
""", d, [{"id":"daire","type":"string","label":"Damga","default":"DAİRE 7"}])

# ---------------- 7. workshop: tag + cold tubes (43.27 - 49.39) ----------------
d = 6.12
files["workshop"] = scene("workshop", TUBES_CSS + f"""
    #ws-a-cab {{ {WOOD} }}
    #ws-a-tag {{ position:absolute; left:250px; top:330px; width:580px; height:700px; background:#d7b679;
      clip-path: polygon(18% 0, 82% 0, 100% 12%, 100% 100%, 0 100%, 0 12%);
      box-shadow: inset 0 0 60px rgba(120,80,20,.25); padding:170px 54px 0; color:#2b2218; font-family:'Courier Prime'; font-weight:700; }}
    #ws-a-tag .big {{ font-size:104px; line-height:1; }}
    #ws-a-tag .no {{ font-size:76px; line-height:1.2; margin-top:18px; }}
    #ws-a-tag .rule {{ height:5px; background:#2b2218; margin:36px 0 30px; opacity:.7; }}
    #ws-a-tag .sm {{ font-size:52px; line-height:1.25; }}
    #ws-a-eye {{ position:absolute; left:254px; top:60px; width:72px; height:72px; border-radius:50%; background: radial-gradient(circle, #1c1208 0 16px, #b08a3a 17px 34px, transparent 35px); }}
    #ws-b-bench {{ {WOOD} filter: brightness(.7); }}
    #ws-b-lamp {{ position:absolute; inset:0; background: radial-gradient(ellipse 900px 800px at 25% 15%, rgba(255,226,170,.22), rgba(0,0,0,.55) 75%); }}
""", f"""
    <div id="ws-a" class="shot clip" data-start="0" data-duration="2.82">
      <div id="ws-a-cab" class="full"></div>
      <svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0"><path d="M 540 -10 L 540 400" stroke="#cbbf9f" stroke-width="7"/></svg>
      <div id="ws-a-swing" class="full">
        <div id="ws-a-tag" data-layout-allow-overflow>
          <div class="big">DELİL</div><div class="no">No. 0317</div><div class="rule"></div>
          <div class="sm">Daire 7'den</div><div class="sm">alındı</div>
        </div>
        <div id="ws-a-eye" style="left:504px;top:360px"></div>
      </div>
    </div>
    <div id="ws-b" class="shot clip" data-start="2.82" data-duration="3.3">
      <div id="ws-b-cam" class="full">
        <div id="ws-b-bench" class="full"></div>
        {tubes('ws', 470)}
        <svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">
          <g transform="translate(170 1340) rotate(-8)"><rect x="0" y="0" width="330" height="70" rx="30" fill="#a8742a"/><rect x="40" y="10" width="250" height="12" rx="6" fill="rgba(255,255,255,.18)"/>
          <rect x="328" y="24" width="420" height="22" rx="6" fill="#b9bcbf"/><rect x="740" y="20" width="40" height="30" rx="4" fill="#8d9093"/></g>
        </svg>
        <div id="ws-b-lamp"></div>
      </div>
    </div>
""", f"""
      tl.fromTo("#ws-a-swing", {{ rotation: 11 }}, {{ rotation: 0, duration: 2.6, ease: "elastic.out(1, 0.35)", transformOrigin: "50% 0%" }}, 0);
      tl.fromTo("#ws-b-cam", {{ scale: 1, x: 0 }}, {{ scale: 1.07, x: -20, duration: 3.3, ease: "sine.inOut", transformOrigin: "50% 45%" }}, 2.82);
""", d)

# ---------------- 8. again: clock + tubes ignite (49.39 - 56.05) ----------------
d = 6.66
ign = [4.85, 5.15, 5.45, 5.75]
files["again"] = scene("again", LED_CSS + TUBES_CSS + f"""
    #ag-a-wall {{ {PLASTER('#17120f', '#0f0b09')} }}
    #ag-a-blinds {{ position:absolute; right:-120px; top:120px; width:820px; height:900px;
      background: repeating-linear-gradient(-18deg, rgba(150,165,190,.07) 0 46px, transparent 46px 104px); }}
    #ag-a-table {{ position:absolute; left:0; right:0; top:1180px; bottom:0; {WOOD} box-shadow: inset 0 14px 18px rgba(0,0,0,.5); }}
    #ag-b-bench {{ {WOOD} filter: brightness(.38); }}
    #ag-b-dark {{ position:absolute; inset:0; background: radial-gradient(ellipse at 45% 40%, transparent 30%, rgba(0,0,0,.6) 85%); }}
""", f"""
    <div id="ag-a" class="shot clip" data-start="0" data-duration="3.7">
      <div id="ag-a-cam" class="full">
        <div id="ag-a-wall" class="full"></div><div id="ag-a-blinds"></div><div id="ag-a-table"></div>
        {clock_markup('ag', 580)}
      </div>
    </div>
    <div id="ag-b" class="shot clip" data-start="3.7" data-duration="2.96">
      <div id="ag-b-cam" class="full">
        <div id="ag-b-bench" class="full"></div>
        {tubes('ag', 470)}
        <div id="ag-b-dark"></div>
      </div>
    </div>
""", f"""
      tl.fromTo("#ag-a-cam", {{ scale: 1.04 }}, {{ scale: 1.16, duration: 3.7, ease: "sine.inOut", transformOrigin: "50% 48%" }}, 0);
{blink('#ag-colon', 0, 3.6)}
      tl.fromTo("#ag-b-cam", {{ scale: 1.06 }}, {{ scale: 1.0, duration: 2.96, ease: "sine.out", transformOrigin: "50% 45%" }}, 3.7);
""" + "\n".join(f'      tl.fromTo("#ag-f{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power2.out" }}, {t});\n'
                f'      tl.fromTo("#ag-h{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6, ease: "power1.out" }}, {t});' for i, t in enumerate(ign)), d)

# ---------------- 9. name: KERE + static + benimdi (56.05 - 61.90) ----------------
d = 5.85
files["name"] = scene("name", DIAL_CSS + """
    #nm-a-glass { position:absolute; inset:0; }
    #nm-a-vig { position:absolute; inset:0; background: radial-gradient(ellipse at 50% 45%, transparent 50%, rgba(60,25,5,.6) 100%); }
    #nm-a-strip { position:absolute; left:-700px; top:520px; }
    #nm-a-needle { left:535px; top:380px; height:640px; width:14px; border-radius:7px; }
    #nm-a-name { position:absolute; left:0; right:0; top:1080px; text-align:center; font-family:'Courier Prime'; font-weight:700; font-size:230px; line-height:1; color:#b3221a; }
    .tl { display:inline-block; }
    canvas.noise { position:absolute; left:0; top:0; width:1080px; height:1920px; image-rendering: pixelated; }
    #nm-c-ground { background:#0f0a07; }
    #nm-c-word { position:absolute; left:120px; right:180px; top:560px; text-align:center; font-family:Oswald; font-weight:700; font-size:180px; line-height:1; color:#ec3a2b; }
""", f"""
    <div id="nm-a" class="shot clip" data-start="0" data-duration="2.83">
      <div id="nm-a-glass" class="amber"></div>
      <div id="nm-a-strip" data-layout-ignore>{scale_strip(2600, 150, 250, start=90, step_px=300)}</div>
      <div id="nm-a-needle" class="needle"></div>
      <div id="nm-a-vig"></div>
      <div id="nm-a-name">{''.join(f'<span id="nm-a-l{i}" class="tl">{c}</span>' for i,c in enumerate('KERE'))}</div>
    </div>
    <div id="nm-b" class="shot clip" data-start="2.83" data-duration="0.97">
      <canvas class="noise" data-owner="name" width="270" height="480"></canvas>
    </div>
    <div id="nm-c" class="shot clip" data-start="3.8" data-duration="2.05">
      <div id="nm-c-ground" class="full"></div>
      <canvas id="nm-c-noise" class="noise" data-owner="name" width="270" height="480"></canvas>
      <div id="nm-c-word" data-var-text="son">benimdi.</div>
    </div>
""", NOISE_JS.replace("OWNER", "name") + """
      tl.fromTo("#nm-a-needle", { x: -30 }, { x: 30, duration: 0.06, ease: "none", yoyo: true, repeat: 46 }, 0);
      tl.fromTo("#nm-a-strip", { x: 0 }, { x: -90, duration: 2.83, ease: "none" }, 0);
""" + "\n".join(f'      tl.fromTo("#nm-a-l{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.02 }}, {2.42 + i*0.1:.2f});' for i in range(4)) + """
      tl.fromTo("#nm-c-noise", { opacity: 0.5 }, { opacity: 0.1, duration: 0.6, ease: "power2.out" }, 3.8);
      tl.fromTo("#nm-c-word", { opacity: 0 }, { opacity: 1, duration: 0.5, ease: "power1.out" }, 3.82);
""", d, [{"id":"son","type":"string","label":"Son kelime","default":"benimdi."}])

# ---------------- 10. endcard (61.90 - 65.50) ----------------
d = 3.6
files["endcard"] = scene("endcard", LED_CSS + f"""
    #ec-wood {{ {WOOD} }}
    #ec-vig {{ position:absolute; inset:0; background: radial-gradient(ellipse at 50% 42%, transparent 40%, rgba(0,0,0,.55) 100%); }}
    #ec-ep {{ position:absolute; left:100px; right:100px; top:1010px; text-align:center; color:#f2e8d8; font-family:Oswald; font-weight:700; font-size:84px; line-height:1; letter-spacing:.03em; }}
    #ec-next {{ position:absolute; left:100px; right:100px; top:1130px; text-align:center; color:#d6c3a4; font-family:Oswald; font-weight:500; font-size:58px; line-height:1; }}
""", f"""
    <div id="ec-wood" class="full"></div>
    <div id="ec-vig"></div>
    <div id="ec-cam" class="full">{clock_markup('ec', 360)}</div>
    <div id="ec-ep" data-var-text="bolum">BÖLÜM 1 · FREKANS</div>
    <div id="ec-next" data-var-text="sonraki">Bölüm 2 çok yakında</div>
""", "\n".join(f'      tl.fromTo("#ec-d{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.04 }}, {0.05 + i*0.13:.2f});' for i in range(4)) + """
      tl.fromTo("#ec-colon", { opacity: 0 }, { opacity: 1, duration: 0.04 }, 0.3);
      tl.fromTo("#ec-ep", { opacity: 0, scale: 1.06 }, { opacity: 1, scale: 1, duration: 0.35, ease: "power3.out" }, 0.75);
      tl.fromTo("#ec-next", { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power1.out" }, 1.2);
""", d, [{"id":"bolum","type":"string","label":"Bölüm adı","default":"BÖLÜM 1 · FREKANS"},{"id":"sonraki","type":"string","label":"Sonraki bölüm","default":"Bölüm 2 çok yakında"}])

# ---------------- global noise overlay ----------------
d = 65.5
bursts = [(3.18, 0.5, 0.45), (21.62, 0.32, 0.3), (49.36, 0.55, 0.3), (54.2, 0.35, 0.45)]
nb = []
for t, peak, dur in bursts:
    nb.append(f'      tl.set("#noise-cv", {{ opacity: {peak} }}, {t}); tl.set("#noise-cv", {{ opacity: {peak*0.4:.2f} }}, {t+0.06:.2f});')
    nb.append(f'      tl.set("#noise-cv", {{ opacity: {peak*0.8:.2f} }}, {t+0.11:.2f}); tl.to("#noise-cv", {{ opacity: 0.05, duration: {dur}, ease: "power2.out" }}, {t+0.15:.2f});')
files["noise"] = scene("noise", """
    #root { background: transparent; pointer-events: none; }
    canvas.noise { position:absolute; left:0; top:0; width:1080px; height:1920px; image-rendering: pixelated; opacity:.05; }
""", """
    <canvas id="noise-cv" class="noise" data-owner="noise" width="270" height="480" data-layout-ignore></canvas>
""", NOISE_JS.replace("OWNER", "noise") + '      tl.set("#noise-cv", { opacity: 0.05 }, 0);\n' + "\n".join(nb), d)

# ---------------- captions ----------------
G = [  # (metin, ilk kelime, son kelime)
    ("Saat üçü on yedi geçe...", 0, 4), ("bu radyo kendi kendine açılıyor.", 5, 9),
    ("Fişi takılı değil.", 10, 12), ("İçinde pil yok.", 13, 15),
    ("Ve her gece,", 16, 18), ("bir kadın sesi...", 19, 21), ("tek bir isim okuyor.", 22, 25),
    ("Geçen salı okuduğu isim...", 26, 29),
    ("Ertesi sabah Emre Kaya,", 30, 33), ("kırk yıldır kimsenin girmediği", 34, 37), ("bir dairede bulundu.", 38, 40),
    ("Yaşıyordu.", 41, 41), ("Ama tek kelime etmiyordu.", 42, 45),
    ("Altı gece.", 46, 47), ("Altı isim.", 48, 49), ("Altı kişi...", 50, 51), ("aynı dairede.", 52, 53),
    ("Polis radyoyu bana getirdi.", 54, 57), ("Ben, radyo tamircisiyim.", 58, 60),
    ("Dün gece,", 61, 62), ("saat üçü on yedi geçe...", 63, 67), ("atölyemde radyo açıldı.", 68, 71),
    ("Ve okuduğu isim...", 72, 74),
]
assert len(TR) == 77, len(TR)
groups = []
for text, a, b in G:
    s = ft(TR[a]["start"]); e = ft(min(TR[b]["end"], 62.2) if b == 74 else TR[b]["end"])
    groups.append([text, round(max(0.1, s - 0.04), 2), round(e, 2)])
for i in range(len(groups) - 1):  # kısa boşlukları doldur, çakışmayı önle
    nxt = groups[i + 1][1]
    if nxt - groups[i][2] < 0.6:
        groups[i][2] = round(nxt - 0.02, 2)
    else:
        groups[i][2] = round(groups[i][2] + 0.25, 2)
groups[-1][2] = round(groups[-1][2] + 0.1, 2)
cap_html = []; cap_js = []
for i, (text, s, e) in enumerate(groups):
    cid = f"cap-{i:02d}"
    cap_html.append(f'    <div id="{cid}" class="clip cap" data-start="{s}" data-duration="{round(e - s, 2)}"><span id="{cid}-t">{text}</span></div>')
    cap_js.append(f'      tl.fromTo("#{cid}-t", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1, ease: "power2.out" }}, {s});')
    cap_js.append(f'      tl.to("#{cid}-t", {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, {round(e - 0.1, 2)});')
files["captions"] = scene("captions", """
    #root { background: transparent; pointer-events: none; }
    .cap { position:absolute; left:120px; width:660px; bottom:692px; text-align:center; }
    .cap span { display:inline; font-family:Oswald; font-weight:700; font-size:62px; line-height:1.12; color:#f6f0e6;
      background: rgba(12,8,6,.62); padding: 4px 18px; -webkit-box-decoration-break: clone; box-decoration-break: clone;
      border-radius: 10px; }
""", "\n".join(cap_html), "\n".join(cap_js), 65.5)

os.makedirs(os.path.join(PROJ, "compositions"), exist_ok=True)
for k, v in files.items():
    open(os.path.join(PROJ, "compositions", f"{k}.html"), "w").write(v)
json.dump(groups, open(os.path.join(PROJ, "assets", "captions.json"), "w"), ensure_ascii=False, indent=1)
print("ok", len(files), "groups", len(groups))
