#!/usr/bin/env python3
"""03:17 - Bölüm 2 (Daire 7) sahnelerini üretir.
Kullanım (proje klasöründen): python3 kaynak/sahneleri-uret.py . kaynak/anlatim-transcript.json
Ortak parçalar (LED saat, radyo, lambalar, dokular) Bölüm 1'in üreticisinden alınır."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EP1 = os.path.join(HERE, "..", "..", "bolum-01", "kaynak", "sahneleri-uret.py")
src = open(EP1).read()
helpers = src.split("files = {}")[0]
g = {"__file__": EP1, "__name__": "ep1_helpers"}
exec(compile(helpers, EP1, "exec"), g)
globals().update({k: v for k, v in g.items() if not k.startswith("__")})

PROJ = sys.argv[1]
TR = json.load(open(sys.argv[2]))
assert len(TR) == 92, len(TR)
TEMPO = 1.15
def ft(t):
    return t / TEMPO
def ws(i): return ft(TR[i]["start"])
def we(i): return ft(TR[i]["end"])

ROOT_DUR = 77.0
RADIO_VOICE = 69.9
END_START = 73.4

# sahne sınırları (anlatımdaki kelimelere bağlı)
B = [0, ws(4), ws(7), ws(16), ws(25), ws(40), ws(48), ws(56), ws(66), ws(77), ws(81), RADIO_VOICE, END_START, ROOT_DUR]
B = [round(x, 2) for x in B]
NAMES_SC = ["clock2", "kere", "blanks", "door", "room", "radio2", "back", "list", "date", "born", "radioon", "hello", "endcard2"]
SC = {n: (B[i], round(B[i + 1] - B[i], 2)) for i, n in enumerate(NAMES_SC)}
def L(name, t):  # global -> sahne yerel zamanı
    return round(t - SC[name][0], 2)

files = {}

RADIO_CSS = f"""
    .cab {{ position:absolute; left:90px; top:380px; width:900px; height:960px;
      border-radius: 420px 420px 40px 40px / 300px 300px 40px 40px; {WOOD}
      box-shadow: 0 40px 70px rgba(0,0,0,.6), inset 0 0 0 14px rgba(30,16,7,.55), inset 0 24px 30px rgba(255,220,170,.10); }}
    .cab .dial {{ position:absolute; left:80px; top:220px; width:740px; height:240px; border-radius:20px; overflow:hidden;
      background:#2b1d12; box-shadow: inset 0 0 0 8px #1e1208, 0 3px 0 rgba(255,230,190,.12); }}
    .cab .light {{ position:absolute; inset:0; opacity:0; }}
    .cab .scale {{ position:absolute; left:0; top:0; transform-origin:0 0; }}
    .cab .ndl {{ left:40px; top:24px; height:192px; }}
    .cab .grille {{ position:absolute; left:150px; top:510px; width:600px; height:300px; border-radius:22px;
      background: repeating-linear-gradient(0deg, #7b5d3e 0 3px, #684c32 3px 6px), #6b4f34;
      box-shadow: inset 0 0 0 8px #2e1a0c, inset 0 10px 24px rgba(0,0,0,.45); }}
    .cab .grille i {{ position:absolute; top:8px; bottom:8px; width:22px; background: linear-gradient(90deg,#2a170a,#4a2c16,#2a170a); }}
    .cab .knob {{ position:absolute; top:850px; width:130px; height:130px; border-radius:50%;
      background: radial-gradient(circle, #2b211b 0 34%, transparent 35%), repeating-conic-gradient(#17110d 0 7deg, #2c221c 7deg 14deg);
      box-shadow: 0 10px 16px rgba(0,0,0,.55), inset 0 3px 0 rgba(255,255,255,.08); }}
    .cab .dust {{ position:absolute; inset:0; border-radius:inherit; background: linear-gradient(180deg, rgba(200,190,170,.20), rgba(200,190,170,.06) 40%, transparent 70%); }}
"""
SMALL_SCALE = (scale_strip(1700, 120, 150, start=88, step_px=150).replace('font-size:116px', 'font-size:64px')
               .replace('height="110"', 'height="54"').replace('height="70"', 'height="34"').replace('height="40"', 'height="20"'))

def radio_markup(p, dusty=False):
    return f"""
      <div class="cab" id="{p}-cab">
        <div class="dial"><div class="light amber" id="{p}-light"></div><div class="scale" id="{p}-scale" data-layout-ignore>{SMALL_SCALE}</div><div class="ndl needle" id="{p}-ndl"></div></div>
        <div class="grille"><i style="left:180px"></i><i style="left:289px"></i><i style="left:398px"></i></div>
        <div class="knob" style="left:110px"></div><div class="knob" style="right:110px"></div>
        {'<div class="dust"></div>' if dusty else ''}
      </div>"""

DAY_WALL = PLASTER('#8d8a7c', '#6f6c60')
WALLPAPER = ("background: radial-gradient(circle at 50% 50%, rgba(255,255,255,.06) 0 18px, transparent 19px) 0 0 / 110px 110px,"
             "radial-gradient(circle at 50% 50%, rgba(0,0,0,.08) 0 34px, transparent 35px) 55px 55px / 110px 110px, linear-gradient(180deg,#6c745f,#535a49);")
import random
def dust_svg(seed, n=80, y0=150, y1=1750):
    r = random.Random(seed)
    dots = "".join(f'<circle cx="{r.randint(10,1070)}" cy="{r.randint(y0,y1)}" r="{r.choice([1.5,2,2.5,3])}" fill="rgba(240,232,210,{r.choice([.15,.22,.3])})"/>' for _ in range(n))
    return f'<svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0" data-layout-ignore>{dots}</svg>'

def typed(prefix, text, cls="tl"):
    out, i = [], 0
    for ch in text:
        if ch == "\n":
            out.append("<br>")
        elif ch == " ":
            out.append('<span class="sp"> </span>')
        else:
            out.append(f'<span id="{prefix}{i}" class="{cls}">{ch}</span>'); i += 1
    return "".join(out), i

# ---------------- 1. clock2 ----------------
s, d = SC["clock2"]
files["clock2"] = scene("clock2", LED_CSS + f"""
    #c2-wall {{ {PLASTER('#17120f', '#0f0b09')} }}
    #c2-blinds {{ position:absolute; right:-120px; top:120px; width:820px; height:900px;
      background: repeating-linear-gradient(-18deg, rgba(150,165,190,.07) 0 46px, transparent 46px 104px); }}
    #c2-table {{ position:absolute; left:0; right:0; top:1180px; bottom:0; {WOOD} box-shadow: inset 0 14px 18px rgba(0,0,0,.5); }}
    #c2-hook {{ position:absolute; left:150px; right:200px; top:330px; text-align:center; color:#efe6d8;
      font-family:Oswald; font-weight:700; font-size:86px; line-height:1; letter-spacing:.01em; }}
""", f"""
    <div id="c2-cam" class="full">
      <div id="c2-wall" class="full"></div><div id="c2-blinds"></div><div id="c2-table"></div>
      {clock_markup('c2', 580)}
    </div>
    <div id="c2-hook" data-var-text="hook">BU GECE SIRA BENDE</div>
""", f"""
      tl.fromTo("#c2-cam", {{ scale: 1 }}, {{ scale: 1.07, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 48%" }}, 0);
{blink('#c2-colon', 0, d - 0.1)}
""", d, [{"id": "hook", "type": "string", "label": "Açılış cümlesi", "default": "BU GECE SIRA BENDE"}])

# ---------------- 2. kere (recap) ----------------
s, d = SC["kere"]
st = L("kere", we(5))  # "parazit" bitince parazit
files["kere"] = scene("kere", DIAL_CSS + """
    #ke-glass { position:absolute; inset:0; }
    #ke-vig { position:absolute; inset:0; background: radial-gradient(ellipse at 50% 45%, transparent 50%, rgba(60,25,5,.6) 100%); }
    #ke-strip { position:absolute; left:-700px; top:300px; }
    #ke-needle { left:535px; top:260px; height:460px; width:14px; border-radius:7px; }
    #ke-name { position:absolute; left:120px; width:660px; top:790px; text-align:center; font-family:'Courier Prime'; font-weight:700; font-size:200px; line-height:1; color:#b3221a; }
    canvas.noise { position:absolute; left:0; top:0; width:1080px; height:1920px; image-rendering: pixelated; }
""", f"""
    <div id="ke-a" class="shot clip" data-start="0" data-duration="{st}">
      <div id="ke-glass" class="amber"></div>
      <div id="ke-strip" data-layout-ignore>{scale_strip(2600, 150, 250, start=90, step_px=300)}</div>
      <div id="ke-needle" class="needle"></div>
      <div id="ke-vig"></div>
      <div id="ke-name">KERE</div>
    </div>
    <div id="ke-b" class="shot clip" data-start="{st}" data-duration="{round(d - st, 2)}">
      <canvas class="noise" data-owner="kere" width="270" height="480"></canvas>
    </div>
""", NOISE_JS.replace("OWNER", "kere") + f"""
      tl.fromTo("#ke-needle", {{ x: -20 }}, {{ x: 20, duration: 0.07, ease: "none", yoyo: true, repeat: {int(st / 0.07) - 1} }}, 0);
      tl.fromTo("#ke-name", {{ opacity: 1 }}, {{ opacity: 0.35, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }}, {round(st - 0.6, 2)});
""", d)

# ---------------- 3. blanks ----------------
s, d = SC["blanks"]
kt = L("blanks", ws(14))  # "kalanını"
files["blanks"] = scene("blanks", DIAL_CSS + """
    #bl-glass { position:absolute; inset:0; }
    #bl-vig { position:absolute; inset:0; background: radial-gradient(ellipse at 50% 45%, transparent 50%, rgba(60,25,5,.6) 100%); }
    #bl-name { position:absolute; left:120px; width:660px; top:560px; text-align:center; font-family:'Courier Prime'; font-weight:700; font-size:150px; line-height:1.15; color:#2a1608; letter-spacing:.02em; }
    #bl-name .r { color:#b3221a; }
    .bk { display:inline-block; margin: 0 .06em; }
""", f"""
    <div id="bl-glass" class="full amber"></div>
    <div id="bl-vig"></div>
    <div id="bl-name" data-layout-allow-overflow><span class="r">KERE</span><span id="bl-b0" class="bk">_</span><br>{''.join(f'<span id="bl-b{i}" class="bk">_</span>' for i in range(1, 6))}</div>
""", f"""
      tl.fromTo("#bl-name", {{ scale: 1.08 }}, {{ scale: 1, duration: {d}, ease: "sine.out", transformOrigin: "50% 40%" }}, 0);
""" + "\n".join(f'      tl.fromTo("#bl-b{i}", {{ opacity: 0.25 }}, {{ opacity: 1, duration: 0.12, yoyo: true, repeat: 7, ease: "none" }}, {round(kt + i * 0.05, 2)});' for i in range(6)), d)

# ---------------- 4. door (day) ----------------
s, d = SC["door"]
ot = L("door", ws(22))  # "kapı"
TAPE = "POLİS · GİRMEYİNİZ · " * 4
files["door"] = scene("door", f"""
    #dr-wall {{ {DAY_WALL} }}
    #dr-sun {{ position:absolute; left:-200px; top:150px; width:700px; height:1500px; background: linear-gradient(180deg, rgba(255,240,205,.22), rgba(255,240,205,.08)); transform: skewX(-16deg); }}
    #dr-frame {{ position:absolute; left:220px; top:330px; width:640px; height:1260px; background:#0b0806; box-shadow: 0 0 0 22px #3a2414, 0 30px 60px rgba(0,0,0,.45); }}
    #dr-door {{ position:absolute; left:0; top:0; width:640px; height:1260px; transform-origin: 0 50%;
      background: repeating-linear-gradient(90deg, rgba(0,0,0,.16) 0 2px, transparent 2px 21px), linear-gradient(180deg,#5a3720,#3f2615); }}
    .panel {{ position:absolute; left:70px; right:70px; border-radius:6px; box-shadow: inset 6px 6px 10px rgba(0,0,0,.45), inset -4px -4px 8px rgba(255,210,160,.08); }}
    #dr-plate {{ position:absolute; left:240px; top:130px; width:160px; height:120px; border-radius:50%;
      background: radial-gradient(ellipse at 40% 30%, #f0d48a, #a07c2c 75%); box-shadow: 0 6px 10px rgba(0,0,0,.5);
      font-family:Oswald; font-weight:700; font-size:92px; line-height:120px; text-align:center; color:#2b1d0c; }}
    #dr-knob {{ position:absolute; left:540px; top:640px; width:64px; height:64px; border-radius:50%;
      background: radial-gradient(circle at 35% 30%, #f3d98f, #8a6a22 75%); box-shadow: 0 8px 12px rgba(0,0,0,.5); }}
    .tape {{ position:absolute; height:90px; background:#efc31a; color:#141210; overflow:hidden; white-space:nowrap;
      font-family:Oswald; font-weight:700; font-size:46px; line-height:90px; letter-spacing:.04em; box-shadow: 0 10px 16px rgba(0,0,0,.35); }}
""", f"""
    <div id="dr-cam" class="full">
      <div id="dr-wall" class="full"></div>
      <div id="dr-sun"></div>
      <div id="dr-frame">
        <div id="dr-door">
          <div class="panel" style="top:300px;height:380px"></div><div class="panel" style="top:760px;height:420px"></div>
          <div id="dr-plate" data-var-text="daire">7</div><div id="dr-knob"></div>
        </div>
      </div>
      <div class="tape" data-layout-ignore style="left:-120px;top:900px;width:520px;transform:rotate(-13deg)">{TAPE}</div>
      <div class="tape" data-layout-ignore style="left:780px;top:1180px;width:420px;transform:rotate(68deg)">{TAPE}</div>
    </div>
""", f"""
      tl.fromTo("#dr-cam", {{ scale: 1 }}, {{ scale: 1.08, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 40%" }}, 0);
      tl.fromTo("#dr-door", {{ rotationY: 0 }}, {{ rotationY: -24, duration: 1.6, ease: "power2.inOut", transformPerspective: 1600 }}, {round(ot + 0.2, 2)});
""", d, [{"id": "daire", "type": "string", "label": "Kapı numarası", "default": "7"}])

# ---------------- 5. room ----------------
s, d = SC["room"]
ct = L("room", ws(34))  # "Duvar saati"
files["room"] = scene("room", f"""
    #rm-wall {{ {WALLPAPER} }}
    #rm-beam {{ position:absolute; left:-260px; top:-200px; width:640px; height:2400px; background: linear-gradient(180deg, rgba(255,236,196,.30), rgba(255,236,196,.06)); transform: rotate(-24deg); }}
    #rm-clock {{ position:absolute; left:250px; top:330px; width:580px; height:580px; border-radius:50%;
      background: radial-gradient(circle, #ebe5d6 0 62%, #d9d1bd 66%, #3a2414 67% 76%, #241508 77%); box-shadow: 0 30px 50px rgba(0,0,0,.45); }}
    #rm-sheet {{ position:absolute; left:80px; top:1000px; width:920px; height:300px; border-radius: 60px 60px 10px 10px;
      background: linear-gradient(180deg, #d8d2c4, #b9b2a3); box-shadow: 0 -10px 30px rgba(0,0,0,.25) inset; }}
""", f"""
    <div id="rm-cam" class="full">
      <div id="rm-wall" class="full"></div>
      <div id="rm-clock">
        <svg class="full" width="580" height="580" viewBox="0 0 580 580" style="position:absolute;left:0;top:0">
          {''.join(f'<rect x="284" y="78" width="12" height="{44 if k%3==0 else 22}" fill="#2a241d" transform="rotate({k*30} 290 290)"/>' for k in range(12))}
          <rect x="282" y="160" width="16" height="140" rx="8" fill="#1e1a15" transform="rotate(98.5 290 290)"/>
          <rect x="285" y="100" width="10" height="200" rx="5" fill="#1e1a15" transform="rotate(102 290 290)"/>
          <g id="rm-sec"><rect x="288" y="92" width="4" height="230" fill="#a8231a"/></g>
          <circle cx="290" cy="290" r="16" fill="#1e1a15"/>
        </svg>
      </div>
      <div id="rm-beam"></div>
      {dust_svg(85)}
    </div>
""", f"""
      tl.fromTo("#rm-cam", {{ scale: 1.0, y: 60 }}, {{ scale: 1.04, y: 30, duration: {ct}, ease: "sine.inOut", transformOrigin: "50% 40%" }}, 0);
      tl.to("#rm-cam", {{ scale: 1.32, y: 120, duration: {round(d - ct, 2)}, ease: "power2.inOut", transformOrigin: "50% 32%" }}, {ct});
      tl.fromTo("#rm-sec", {{ rotation: 208 }}, {{ rotation: 210.5, duration: 0.5, ease: "power4.out", yoyo: true, repeat: {int(d / 0.5) - 1}, svgOrigin: "290 290" }}, 0);
""", d)

# ---------------- 6. radio2 (dusty, daylight) ----------------
s, d = SC["radio2"]
files["radio2"] = scene("radio2", DIAL_CSS + RADIO_CSS + f"""
    #r2-wall {{ {WALLPAPER} }}
    #r2-table {{ position:absolute; left:0; right:0; top:1330px; bottom:0; {WOOD} box-shadow: inset 0 16px 20px rgba(0,0,0,.4); }}
    #r2-beam {{ position:absolute; left:-260px; top:-200px; width:640px; height:2400px; background: linear-gradient(180deg, rgba(255,236,196,.26), rgba(255,236,196,.05)); transform: rotate(-24deg); }}
""", f"""
    <div id="r2-cam" class="full">
      <div id="r2-wall" class="full"></div><div id="r2-table"></div>
      {radio_markup('r2', dusty=True)}
      <div id="r2-beam"></div>
      {dust_svg(1958)}
    </div>
""", f"""
      tl.set("#r2-scale", {{ scale: 0.5 }}, 0);
      tl.fromTo("#r2-cam", {{ scale: 1.12 }}, {{ scale: 1.0, duration: {d}, ease: "sine.out", transformOrigin: "50% 45%" }}, 0);
""", d)

# ---------------- 7. back (tubes + folded paper) ----------------
s, d = SC["back"]
pt = L("back", ws(50))  # "Lambaların"
files["back"] = scene("back", TUBES_CSS + f"""
    #bk-bench {{ {WOOD} filter: brightness(.8); }}
    #bk-light {{ position:absolute; inset:0; background: radial-gradient(ellipse 900px 900px at 30% 20%, rgba(255,236,196,.20), rgba(0,0,0,.45) 80%); }}
    #bk-paper {{ position:absolute; left:440px; top:520px; width:150px; height:260px; background: linear-gradient(90deg, #d9cfb3 0 48%, #c8bd9f 50%, #d9cfb3 52%);
      box-shadow: 0 8px 14px rgba(0,0,0,.45); }}
""", f"""
    <div id="bk-cam" class="full">
      <div id="bk-bench" class="full"></div>
      {tubes('bk', 470)}
      <div id="bk-paper"></div>
      <div id="bk-light"></div>
    </div>
""", f"""
      tl.fromTo("#bk-cam", {{ scale: 1 }}, {{ scale: 1.18, duration: {d}, ease: "sine.inOut", transformOrigin: "47% 38%" }}, 0);
      tl.fromTo("#bk-paper", {{ y: 0, rotation: -4 }}, {{ y: -170, rotation: -9, duration: 1.4, ease: "power2.inOut" }}, {round(pt + 0.4, 2)});
""", d)

# ---------------- 8. list ----------------
s, d = SC["list"]
NAMES7 = ["EMRE KAYA", "SELİN AKTAŞ", "MURAT DEMİR", "AYŞE KORKMAZ", "CAN ÖZTÜRK", "ZEYNEP ARSLAN", "KEREM AYDIN"]
strike0 = L("list", ws(58))
k7 = L("list", ws(62))
files["list"] = scene("list", f"""
    #ls-desk {{ {WOOD} }}
    #ls-paper {{ position:absolute; left:80px; top:300px; width:920px; height:1240px; background:#d6cba9;
      background-image: radial-gradient(ellipse at 30% 20%, rgba(120,90,30,.12), transparent 60%), linear-gradient(90deg, transparent 49.6%, rgba(90,70,30,.25) 50%, transparent 50.4%),
        linear-gradient(180deg, transparent 49.7%, rgba(90,70,30,.22) 50%, transparent 50.3%);
      box-shadow: 0 30px 50px rgba(0,0,0,.55); }}
    .nm {{ position:absolute; left:100px; font-family:'Courier Prime'; font-weight:700; font-size:64px; line-height:1; color:#26211b; white-space:nowrap; }}
    .stk {{ position:absolute; left:-14px; top:28px; height:9px; width:0; background:#2a2520; border-radius:4px; }}
""", f"""
    <div id="ls-desk" class="full"></div>
    <div id="ls-cam" class="full">
      <div id="ls-paper">
        {''.join(f'<div id="ls-n{i}" class="nm" style="top:{80 + i*96}px">{n}{"<div class=stk id=ls-s%d></div>" % i if i < 6 else ""}</div>' for i,n in enumerate(NAMES7))}
      </div>
    </div>
""", "\n".join(f'      tl.fromTo("#ls-s{i}", {{ width: 0 }}, {{ width: {60 + 39*len(NAMES7[i])}, duration: 0.22, ease: "power2.out" }}, {round(strike0 + i*0.36, 2)});' for i in range(6)) + f"""
      tl.fromTo("#ls-cam", {{ scale: 1, y: 0 }}, {{ scale: 1.55, y: -120, duration: 1.2, ease: "power3.inOut", transformOrigin: "40% 66%" }}, {round(k7 - 0.9, 2)});
      tl.fromTo("#ls-n6", {{ color: "#26211b" }}, {{ color: "#b3221a", duration: 0.25, ease: "power1.out" }}, {k7});
""", d)

# ---------------- 9. date ----------------
s, d = SC["date"]
dt0 = L("date", ws(69))
DATE = "24 KASIM\n1985"
dhtml, dn = typed("dt-l", DATE)
files["date"] = scene("date", f"""
    #dt-desk {{ {WOOD} }}
    #dt-paper {{ position:absolute; left:-40px; top:200px; width:1160px; height:1300px; background:#d6cba9;
      background-image: radial-gradient(ellipse at 60% 70%, rgba(120,90,30,.14), transparent 60%); box-shadow: 0 30px 50px rgba(0,0,0,.55); }}
    #dt-rule {{ position:absolute; left:160px; right:160px; top:520px; height:6px; background:#26211b; opacity:.7; }}
    #dt-text {{ position:absolute; left:160px; width:660px; top:600px; text-align:center; font-family:'Courier Prime'; font-weight:700; font-size:130px; line-height:1.2; color:#26211b; white-space:nowrap; }}
    .tl {{ display:inline-block; }} .sp {{ display:inline-block; width:.6em; }}
""", f"""
    <div id="dt-desk" class="full"></div>
    <div id="dt-cam" class="full">
      <div id="dt-paper"><div id="dt-rule"></div><div id="dt-text" data-layout-allow-overflow>{dhtml}</div></div>
    </div>
""", f"""
      tl.fromTo("#dt-cam", {{ scale: 1.06 }}, {{ scale: 1, duration: {d}, ease: "sine.out", transformOrigin: "50% 45%" }}, 0);
""" + "\n".join(f'      tl.fromTo("#dt-l{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.02 }}, {round(dt0 + i * 0.3, 2)});' for i in range(dn)), d)

# ---------------- 10. born ----------------
s, d = SC["born"]
b1 = L("born", ws(78))
files["born"] = scene("born", f"""
    #bn-desk {{ {WOOD} filter: brightness(.6); }}
    #bn-a {{ position:absolute; left:0; right:0; top:420px; text-align:center; font-family:'Courier Prime'; font-weight:700; font-size:150px; line-height:1; color:#8f8574; }}
    #bn-a s {{ text-decoration-thickness: 10px; text-decoration-color: #8f8574; }}
    #bn-b {{ position:absolute; left:0; right:0; top:680px; text-align:center; font-family:Oswald; font-weight:700; font-size:300px; line-height:1; color:#ec3a2b; }}
    #bn-l1, #bn-l2 {{ position:absolute; left:0; right:0; text-align:center; font-family:Oswald; font-weight:500; font-size:52px; color:#d6c3a4; letter-spacing:.06em; }}
""", f"""
    <div id="bn-desk" class="full"></div>
    <div id="bn-l1" style="top:340px">LİSTE</div>
    <div id="bn-a">1985</div>
    <div id="bn-l2" style="top:620px">BEN</div>
    <div id="bn-b">1990</div>
""", f"""
      tl.fromTo("#bn-b", {{ opacity: 0, scale: 1.25 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "power4.out" }}, {b1});
      tl.fromTo("#bn-l2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {b1});
""", d)

# ---------------- 11. radioon (daylight, turns on) ----------------
s, d = SC["radioon"]
on = L("radioon", ws(91) - 0.1)  # "açıldı"
files["radioon"] = scene("radioon", DIAL_CSS + RADIO_CSS + f"""
    #ro-wall {{ {WALLPAPER} }}
    #ro-table {{ position:absolute; left:0; right:0; top:1330px; bottom:0; {WOOD} box-shadow: inset 0 16px 20px rgba(0,0,0,.4); }}
    #ro-beam {{ position:absolute; left:-260px; top:-200px; width:640px; height:2400px; background: linear-gradient(180deg, rgba(255,236,196,.26), rgba(255,236,196,.05)); transform: rotate(-24deg); }}
""", f"""
    <div id="ro-cam" class="full">
      <div id="ro-wall" class="full"></div><div id="ro-table"></div>
      {radio_markup('ro', dusty=True)}
      <div id="ro-beam"></div>
      {dust_svg(1990)}
    </div>
""", f"""
      tl.set("#ro-scale", {{ scale: 0.5 }}, 0);
      tl.fromTo("#ro-cam", {{ scale: 1 }}, {{ scale: 1.12, duration: {d}, ease: "sine.in", transformOrigin: "50% 36%" }}, 0);
      tl.set("#ro-light", {{ opacity: 0 }}, 0);
      tl.set("#ro-light", {{ opacity: 0.55 }}, {on}); tl.set("#ro-light", {{ opacity: 0.05 }}, {round(on + 0.07, 2)});
      tl.set("#ro-light", {{ opacity: 0.75 }}, {round(on + 0.16, 2)}); tl.set("#ro-light", {{ opacity: 0.25 }}, {round(on + 0.23, 2)});
      tl.to("#ro-light", {{ opacity: 1, duration: 0.25, ease: "power2.out" }}, {round(on + 0.32, 2)});
      tl.fromTo("#ro-ndl", {{ x: 0 }}, {{ x: 440, duration: 1.0, ease: "power3.out" }}, {round(on + 0.3, 2)});
""", d)

# ---------------- 12. hello ----------------
s, d = SC["hello"]
HELLO = "HOŞ GELDİN,\nKEREM."
hhtml, hn = typed("he-l", HELLO)
# radyo sesi: "Hoş geldin," 0.02-2.25, "Kerem" 2.40-3.25 (sahne içi)
times = [0.1 + i * 0.2 for i in range(10)] + [2.42 + i * 0.15 for i in range(hn - 10)]
files["hello"] = scene("hello", DIAL_CSS + """
    #he-glass { position:absolute; inset:0; }
    #he-vig { position:absolute; inset:0; background: radial-gradient(ellipse at 50% 45%, transparent 50%, rgba(60,25,5,.6) 100%); }
    #he-text { position:absolute; left:120px; width:660px; top:600px; text-align:center; font-family:'Courier Prime'; font-weight:700; font-size:86px; line-height:1.25; color:#2a1608; }
    #he-text .tl { display:inline-block; } #he-text .sp { display:inline-block; width:.6em; }
""", f"""
    <div id="he-glass" class="full amber"></div>
    <div id="he-vig"></div>
    <div id="he-text" data-layout-allow-overflow data-var-text="selam">{hhtml}</div>
""", f"""
      tl.fromTo("#he-text", {{ scale: 1 }}, {{ scale: 1.06, duration: {d}, ease: "none", transformOrigin: "50% 45%" }}, 0);
""" + "\n".join(f'      tl.fromTo("#he-l{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.02 }}, {round(t, 2)});' for i, t in enumerate(times))
  + "\n" + "\n".join(f'      tl.to("#he-l{i}", {{ color: "#b3221a", duration: 0.15 }}, 2.4);' for i in range(10, hn)), d)

# ---------------- 13. endcard2 ----------------
s, d = SC["endcard2"]
files["endcard2"] = scene("endcard2", LED_CSS + f"""
    #e2-wood {{ {WOOD} }}
    #e2-vig {{ position:absolute; inset:0; background: radial-gradient(ellipse at 50% 42%, transparent 40%, rgba(0,0,0,.55) 100%); }}
    #e2-ep {{ position:absolute; left:100px; right:100px; top:1010px; text-align:center; color:#f2e8d8; font-family:Oswald; font-weight:700; font-size:84px; line-height:1; letter-spacing:.03em; }}
    #e2-next {{ position:absolute; left:100px; right:100px; top:1130px; text-align:center; color:#d6c3a4; font-family:Oswald; font-weight:500; font-size:58px; line-height:1; }}
""", f"""
    <div id="e2-wood" class="full"></div>
    <div id="e2-vig"></div>
    <div id="e2-cam" class="full">{clock_markup('e2', 360)}</div>
    <div id="e2-ep" data-var-text="bolum">BÖLÜM 2 · DAİRE 7</div>
    <div id="e2-next" data-var-text="sonraki">Bölüm 3 çok yakında</div>
""", "\n".join(f'      tl.fromTo("#e2-d{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.04 }}, {0.05 + i*0.13:.2f});' for i in range(4)) + """
      tl.fromTo("#e2-colon", { opacity: 0 }, { opacity: 1, duration: 0.04 }, 0.3);
      tl.fromTo("#e2-ep", { opacity: 0, scale: 1.06 }, { opacity: 1, scale: 1, duration: 0.35, ease: "power3.out" }, 0.75);
      tl.fromTo("#e2-next", { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power1.out" }, 1.2);
""", d, [{"id": "bolum", "type": "string", "label": "Bölüm adı", "default": "BÖLÜM 2 · DAİRE 7"}, {"id": "sonraki", "type": "string", "label": "Sonraki bölüm", "default": "Bölüm 3 çok yakında"}])

# ---------------- noise overlay ----------------
bursts = [(round(SC["kere"][0] + st, 2), 0.0, 0.0), (round(SC["radioon"][0] + on, 2), 0.4, 0.4), (round(RADIO_VOICE - 0.05, 2), 0.3, 0.3)]
nb = []
for t, peak, dur in bursts:
    if peak == 0: continue
    nb.append(f'      tl.set("#noise-cv", {{ opacity: {peak} }}, {t}); tl.set("#noise-cv", {{ opacity: {peak*0.4:.2f} }}, {t+0.06:.2f});')
    nb.append(f'      tl.set("#noise-cv", {{ opacity: {peak*0.8:.2f} }}, {t+0.11:.2f}); tl.to("#noise-cv", {{ opacity: 0.05, duration: {dur}, ease: "power2.out" }}, {t+0.15:.2f});')
files["noise"] = scene("noise", """
    #root { background: transparent; pointer-events: none; }
    canvas.noise { position:absolute; left:0; top:0; width:1080px; height:1920px; image-rendering: pixelated; opacity:.05; }
""", """
    <canvas id="noise-cv" class="noise" data-owner="noise" width="270" height="480" data-layout-ignore></canvas>
""", NOISE_JS.replace("OWNER", "noise") + '      tl.set("#noise-cv", { opacity: 0.05 }, 0);\n' + "\n".join(nb), ROOT_DUR)

# ---------------- captions ----------------
G = [("Radyo adımı okumaya başlamıştı.", 0, 3), ("Sonra parazit kesti.", 4, 6), ("Bu gece,", 7, 8), ("saat üçü on yedi geçe...", 9, 13),
     ("kalanını okuyacak.", 14, 15), ("Bu yüzden sabah,", 16, 18), ("Daire 7'ye gittim.", 19, 21), ("Kapı kilitli değildi.", 22, 24),
     ("İçeride her şey,", 25, 28), ("kırk yıl önce bırakıldığı gibiydi.", 29, 33), ("Duvar saati", 34, 35), ("üçü on yediyi gösteriyordu.", 36, 39),
     ("Masanın üstünde,", 40, 41), ("aynı radyodan bir tane daha vardı.", 42, 47), ("Arkasını açtım.", 48, 49), ("Lambaların arasında,", 50, 51),
     ("katlanmış bir kâğıt vardı.", 52, 55), ("Yedi isim.", 56, 57), ("Altısının üstü çizilmiş.", 58, 60), ("Yedincisi...", 61, 61),
     ("Kerem Aydın.", 62, 63), ("Benim adım.", 64, 65), ("Kâğıdın altındaki tarih:", 66, 68), ("24 Kasım 1985.", 69, 76),
     ("Ben, doksan yılında doğdum.", 77, 80), ("Ve tam o anda...", 81, 84), ("gün ortasında...", 85, 86), ("masadaki radyo kendi kendine açıldı.", 87, 91)]
groups = []
for text, a, b in G:
    groups.append([text, round(max(0.1, ws(a) - 0.04), 2), round(we(b), 2)])
for i in range(len(groups) - 1):
    nxt = groups[i + 1][1]
    groups[i][2] = round(nxt - 0.02, 2) if nxt - groups[i][2] < 0.6 else round(groups[i][2] + 0.25, 2)
groups[-1][2] = round(min(groups[-1][2] + 0.2, RADIO_VOICE - 0.05), 2)
cap_html, cap_js = [], []
for i, (text, s0, e0) in enumerate(groups):
    cid = f"cap-{i:02d}"
    cap_html.append(f'    <div id="{cid}" class="clip cap" data-start="{s0}" data-duration="{round(e0 - s0, 2)}"><span id="{cid}-t">{text}</span></div>')
    cap_js.append(f'      tl.fromTo("#{cid}-t", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1, ease: "power2.out" }}, {s0});')
    cap_js.append(f'      tl.to("#{cid}-t", {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, {round(e0 - 0.1, 2)});')
files["captions"] = scene("captions", """
    #root { background: transparent; pointer-events: none; }
    .cap { position:absolute; left:120px; width:660px; bottom:692px; text-align:center; }
    .cap span { display:inline; font-family:Oswald; font-weight:700; font-size:62px; line-height:1.12; color:#f6f0e6;
      background: rgba(12,8,6,.62); padding: 4px 18px; -webkit-box-decoration-break: clone; box-decoration-break: clone; border-radius: 10px; }
""", "\n".join(cap_html), "\n".join(cap_js), END_START)

for k, v in files.items():
    open(os.path.join(PROJ, "compositions", f"{k}.html"), "w").write(v)

# ---------------- index.html ----------------
hosts = "\n".join(
    f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{SC[n][0]}" data-duration="{SC[n][1]}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>'
    for n in NAMES_SC)
on_abs = round(SC["radioon"][0] + on, 2)
kere_static = round(SC["kere"][0] + st, 2)
date_type = round(SC["date"][0] + dt0, 2)
idx = f"""<!doctype html>
<html lang="tr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>03:17 · Bölüm 2 · Daire 7</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #120c09; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{ROOT_DUR}" data-width="1080" data-height="1920">
      <!-- Sahneler (tek şerit, arka arkaya) -->
{hosts}

      <!-- Analog parazit katmanı ve altyazılar -->
      <div id="noise" data-composition-id="noise" data-composition-src="compositions/noise.html" data-start="0" data-duration="{ROOT_DUR}" data-track-index="2" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 5"></div>
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{END_START}" data-track-index="3" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index: 6"></div>

      <!-- Ses: anlatıcı + radyodaki kadın sesi (Gemini TTS) -->
      <audio id="vo" class="clip" src="assets/audio/anlatim.wav" data-start="0" data-duration="69.34" data-track-index="10" data-volume="1"></audio>
      <audio id="vo-radio" class="clip" src="assets/audio/radyo-hosgeldin.wav" data-start="{RADIO_VOICE}" data-duration="3.3" data-track-index="10" data-volume="1"></audio>

      <!-- Efektler -->
      <audio id="fx-static-1" class="clip" src="assets/audio/static-burst-1.wav" data-start="{round(kere_static - 0.02, 2)}" data-duration="0.9" data-track-index="11" data-volume="0.3"></audio>
      <audio id="fx-whoosh" class="clip" src="assets/audio/whoosh-short.mp3" data-start="{round(SC['door'][0] - 0.13, 2)}" data-duration="0.57" data-track-index="11" data-volume="0.3"></audio>
      <audio id="fx-type" class="clip" src="assets/audio/typing.mp3" data-start="{round(date_type - 0.3, 2)}" data-duration="1.54" data-track-index="11" data-volume="0.25"></audio>
      <audio id="fx-on" class="clip" src="assets/audio/static-burst-1.wav" data-start="{round(on_abs - 0.02, 2)}" data-duration="0.9" data-track-index="11" data-volume="0.3"></audio>
      <audio id="fx-end" class="clip" src="assets/audio/impact-bass-2.mp3" data-start="{round(END_START + 0.05 + 0.033 - 1.986, 2)}" data-duration="2.59" data-track-index="12" data-volume="0.4"></audio>

      <!-- Müzik: HeyGen müzik kataloğu (08ad1999, dizinin teması); sesin ~11 dB altında, kapanışta yükselir -->
      <audio id="music" class="clip" src="assets/audio/muzik.wav" data-start="0" data-duration="{ROOT_DUR}" data-track-index="13" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
open(os.path.join(PROJ, "index.html"), "w").write(idx)
print("ok", {k: v for k, v in SC.items()})
