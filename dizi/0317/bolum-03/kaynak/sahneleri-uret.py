#!/usr/bin/env python3
"""03:17 - Bölüm 3 (Babamın Adı). Kullanım (proje klasöründen): python3 kaynak/sahneleri-uret.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PROJ, "..", "ortak"))
from kutuphane import *  # noqa
import ses
os.chdir(PROJ)

TEMPO = 1.12
nd = ses.narration("kaynak/anlatim-ham.wav", "assets/audio/anlatim.wav", tempo=TEMPO)
N = Voice("kaynak/anlatim-transcript.json", 0, TEMPO)
FATHER_T = r2(N.e(87) + 0.35)
fd = ses.radio_voice("kaynak/baba-ham.wav", "assets/audio/radyo-baba.wav", seed=33)
END = r2(FATHER_T + fd + 0.3)
ROOT = r2(END + 3.6)
ses.music("../ortak/muzik-tema.mp3", "assets/audio/muzik.mp3", ROOT, END)

PAPER = "#e9e2cf"
BRK_CSS = f""".brk {{ position:relative; display:inline-block; }}
    .brk::after {{ content:""; position:absolute; right:6%; bottom:30%; width:34%; height:7%; background:var(--paper, {PAPER}); transform: rotate(-28deg); }}"""

def letters(prefix, text, broken=True):
    out, i = [], 0
    for ch in text:
        if ch == " ": out.append('<span class="sp"> </span>'); continue
        cls = "tl brk" if (broken and ch == "A") else "tl"
        out.append(f'<span id="{prefix}{i}" class="{cls}">{ch}</span>'); i += 1
    return "".join(out), i

# ---- sahne sınırları
B = [0, N.s(3), N.s(9), N.s(19), N.s(27), N.s(31), N.s(38), N.s(43), N.s(48), N.s(56), N.s(72), r2(N.s(81) - 0.4), FATHER_T, END, ROOT]
NAMES = ["s01", "s02", "s03", "s04", "s05", "s06", "s07", "s08", "s09", "s10", "s11", "s12", "s13", "s14"]
SC = {n: (r2(B[i]), r2(B[i+1] - B[i])) for i, n in enumerate(NAMES)}
L = lambda n, t: r2(t - SC[n][0])
out = []
def add(n, html): out.append((n, SC[n][0], SC[n][1], html))

# 1 LED + kanca
add("s01", b_clock("s01", SC["s01"][1], hook="BU YAZIYI TANIYORUM"))

# 2 kırık A (makro)
n, d = "s02", SC["s02"][1]
add(n, scene(n, f"""
    #{n}-paper {{ background:{PAPER}; background-image: radial-gradient(ellipse at 40% 30%, rgba(120,90,30,.10), transparent 60%); --paper:{PAPER}; }}
    #{n}-a {{ position:absolute; left:{CAP_LEFT}px; width:{CAP_W}px; top:330px; text-align:center; font-family:'Courier Prime'; font-weight:700; font-size:680px; line-height:1; color:#26211b; }}
    {BRK_CSS}
""", f"""
    <div id="{n}-paper" class="full"></div>
    <div id="{n}-cam" class="full"><div id="{n}-a" data-layout-allow-overflow><span class="brk">A</span></div>
      <svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">
        <ellipse id="{n}-ring" cx="600" cy="770" rx="125" ry="100" fill="none" stroke="#b0261c" stroke-width="12" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" opacity="0"/>
      </svg></div>
""", f"""
      tl.fromTo("#{n}-cam", {{ scale: 1.15 }}, {{ scale: 1, duration: {d}, ease: "sine.out", transformOrigin: "60% 45%" }}, 0);
      tl.set("#{n}-ring", {{ opacity: 1 }}, {L(n, N.s(6))});
      tl.to("#{n}-ring", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 0.6, ease: "power2.inOut" }}, {L(n, N.s(6))});
""", d))

# 3 daktilo (yakın)
def typewriter_markup(p, sheet_text_html=""):
    rows = []
    for r, (cnt, y) in enumerate([(10, 1080), (10, 1170), (9, 1260), (7, 1350)]):
        x0 = 540 - (cnt - 1) * 46
        for k in range(cnt):
            rows.append(f'<g id="{p}-k{r}{k}"><circle cx="{x0 + k*92}" cy="{y}" r="36" fill="#141414"/><circle cx="{x0 + k*92}" cy="{y-4}" r="28" fill="#e6dcc3"/></g>')
    return f"""
      <div id="{p}-sheet" style="position:absolute;left:230px;top:300px;width:620px;height:520px;background:{PAPER};--paper:{PAPER};box-shadow:0 10px 20px rgba(0,0,0,.35)">{sheet_text_html}</div>
      <svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">
        <rect x="150" y="760" width="780" height="90" rx="45" fill="#121212"/><rect x="120" y="785" width="40" height="40" rx="8" fill="#2a2a2a"/><rect x="920" y="785" width="40" height="40" rx="8" fill="#2a2a2a"/>
        <path d="M 110 860 L 970 860 L 1030 1470 L 50 1470 Z" fill="#2f3b33"/>
        <path d="M 110 860 L 970 860 L 980 900 L 100 900 Z" fill="#3e4d43"/>
        {''.join(rows)}
        <rect x="300" y="1410" width="480" height="40" rx="20" fill="#141414"/>
      </svg>"""

n, d = "s03", SC["s03"][1]
presses = [(r, k, 0.4 + j*0.33) for j, (r, k) in enumerate([(1, 2), (0, 4), (2, 6), (1, 7), (0, 1), (2, 3), (1, 5), (3, 2), (0, 8), (2, 1), (1, 3), (0, 6), (3, 4), (1, 8), (2, 5), (0, 2), (1, 1), (2, 7), (0, 5), (1, 6), (3, 1), (0, 3), (2, 2)]) if 0.4 + j*0.33 < d - 0.3]
add(n, scene(n, f"    #{n}-desk {{ {WOOD} filter: brightness(.7); }}\n", f"""
    <div id="{n}-desk" class="full"></div>
    <div id="{n}-cam" class="full">{typewriter_markup(n)}</div>
""", f'      tl.fromTo("#{n}-cam", {{ scale: 1 }}, {{ scale: 1.1, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 60%" }}, 0);\n' +
   "\n".join(f'      tl.fromTo("#{n}-k{r}{k}", {{ y: 0 }}, {{ y: 10, duration: 0.06, yoyo: true, repeat: 1, ease: "power2.in" }}, {r2(t)});' for r, k, t in presses), d))

# 4 fotoğraf
n, d = "s04", SC["s04"][1]
add(n, scene(n, f"""
    #{n}-desk {{ {WOOD} filter: brightness(.6); }}
    #{n}-photo {{ position:absolute; left:180px; top:300px; width:720px; height:740px; background:#efe8d8; box-shadow: 0 30px 50px rgba(0,0,0,.55); transform: rotate(-3deg); }}
    #{n}-img {{ position:absolute; left:40px; top:40px; width:640px; height:540px; overflow:hidden;
      background: radial-gradient(ellipse at 50% 30%, #c9a679, #7b5a36 75%); filter: sepia(.6); }}
    #{n}-cap {{ position:absolute; left:0; right:0; top:590px; text-align:center; font-family:Caveat; font-weight:600; font-size:96px; color:#2b2218; }}
""", f"""
    <div id="{n}-desk" class="full"></div>
    <div id="{n}-cam" class="full">
      <div id="{n}-photo"><div id="{n}-img">
        <svg width="640" height="620" viewBox="0 0 640 620">
          <g fill="#3a2614"><ellipse cx="300" cy="250" rx="80" ry="98"/>
          <path d="M 250 330 L 350 330 L 362 380 C 470 392, 520 450, 540 540 L 560 620 L 40 620 L 60 540 C 80 450, 130 392, 238 380 Z"/></g>
          <g transform="translate(450 420) scale(.22)"><rect x="0" y="0" width="900" height="960" rx="60" fill="#5a3a22"/><rect x="80" y="220" width="740" height="240" rx="20" fill="#e0b060"/></g>
        </svg></div>
        <div id="{n}-cap" data-var-text="foto">Selim, 1984</div>
      </div>
    </div>
""", f"""
      tl.fromTo("#{n}-cam", {{ scale: 1.08 }}, {{ scale: 1, duration: {d}, ease: "sine.out", transformOrigin: "50% 40%" }}, 0);
      tl.to("#{n}-img", {{ filter: "sepia(.6) brightness(.45)", duration: 1.2, ease: "power1.inOut" }}, {L(n, N.s(26))});
""", d, [{"id": "foto", "type": "string", "label": "Fotoğraf notu", "default": "Selim, 1984"}]))

# 5 bodrum
n, d = "s05", SC["s05"][1]
boxes = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>' for x, y, w, h, c in [(40, 1050, 300, 240, "#3a2a1c"), (60, 840, 260, 210, "#4a3524"), (760, 1000, 280, 290, "#3f2e1f"), (790, 800, 220, 200, "#33261a")])
add(n, scene(n, f"""
    #{n}-wall {{ {PLASTER('#262420', '#141311')} }}
    #{n}-floor {{ position:absolute; left:0; right:0; top:1290px; bottom:0; background: linear-gradient(180deg,#1a1714,#0c0b0a); }}
    #{n}-cone {{ position:absolute; left:140px; top:380px; width:800px; height:1100px; background: radial-gradient(ellipse 380px 620px at 50% 0%, rgba(255,214,150,.35), transparent 75%); }}
""", f"""
    <div id="{n}-cam" class="full">
      <div id="{n}-wall" class="full"></div><div id="{n}-floor"></div>
      <svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">{boxes}
        <g id="{n}-chest"><rect x="330" y="1080" width="420" height="230" rx="10" fill="#4f3420"/><rect x="330" y="1040" width="420" height="70" rx="14" fill="#5d3e27"/>
        <rect x="330" y="1040" width="30" height="270" fill="#8a7a5a"/><rect x="720" y="1040" width="30" height="270" fill="#8a7a5a"/><rect x="520" y="1100" width="40" height="40" fill="#b09a5c"/></g>
      </svg>
      <div id="{n}-swing" class="full">
        <div id="{n}-cone"></div>
        <svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0"><line x1="540" y1="0" x2="540" y2="330" stroke="#111" stroke-width="5"/>
          <ellipse cx="540" cy="370" rx="34" ry="46" fill="#ffe2a8"/><rect x="522" y="318" width="36" height="22" fill="#6b6b6b"/></svg>
      </div>
    </div>
""", f"""
      tl.fromTo("#{n}-swing", {{ rotation: 5 }}, {{ rotation: -5, duration: 1.2, ease: "sine.inOut", yoyo: true, repeat: {max(0, int(d/1.2))}, transformOrigin: "540px 0px" }}, 0);
      tl.fromTo("#{n}-cam", {{ scale: 1 }}, {{ scale: 1.1, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 62%" }}, 0);
""", d))

# 6 sandık açılıyor
n, d = "s06", SC["s06"][1]
add(n, scene(n, f"""
    #{n}-floor {{ background: linear-gradient(180deg,#1c1815,#0d0b09); }}
    #{n}-cone {{ position:absolute; inset:0; background: radial-gradient(ellipse 600px 700px at 50% 35%, rgba(255,214,150,.22), transparent 75%); }}
    #{n}-box {{ position:absolute; left:120px; top:760px; width:840px; height:480px; background: repeating-linear-gradient(90deg, rgba(0,0,0,.18) 0 3px, transparent 3px 28px), linear-gradient(180deg,#5a3c24,#3d2716); box-shadow: 0 30px 50px rgba(0,0,0,.6); }}
    #{n}-in {{ position:absolute; left:40px; top:30px; right:40px; height:300px; background:#140e09; overflow:hidden; }}
    #{n}-lid {{ position:absolute; left:120px; top:620px; width:840px; height:160px; transform-origin: 50% 100%;
      background: repeating-linear-gradient(90deg, rgba(0,0,0,.18) 0 3px, transparent 3px 28px), linear-gradient(180deg,#6a4a2e,#4b311d); box-shadow: 0 -6px 16px rgba(0,0,0,.4); }}
    .cnr {{ position:absolute; width:46px; height:46px; background:#8a7a5a; }}
""", f"""
    <div id="{n}-floor" class="full"></div>
    <div id="{n}-cam" class="full">
      <div id="{n}-box"><div id="{n}-in">
        <svg width="760" height="300" viewBox="0 0 760 300"><path d="M 120 40 L 640 40 L 690 300 L 70 300 Z" fill="#2f3b33"/><rect x="170" y="10" width="420" height="50" rx="25" fill="#121212"/>
        {''.join(f'<circle cx="{170 + k*46}" cy="{150 + r*60}" r="16" fill="#e6dcc3"/>' for r in range(2) for k in range(10))}</svg></div>
        <div class="cnr" style="left:0;bottom:0"></div><div class="cnr" style="right:0;bottom:0"></div>
      </div>
      <div id="{n}-lid"><div class="cnr" style="left:0;top:0"></div><div class="cnr" style="right:0;top:0"></div></div>
      <div id="{n}-cone"></div>
    </div>
""", f"""
      tl.fromTo("#{n}-lid", {{ rotationX: 0, y: 0 }}, {{ rotationX: 82, y: -20, duration: 1.4, ease: "power2.inOut", transformPerspective: 1400 }}, 0.5);
      tl.fromTo("#{n}-cam", {{ scale: 1 }}, {{ scale: 1.14, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 55%" }}, 0);
""", d))

# 7 daktiloda isim yazılıyor
n, d = "s07", SC["s07"][1]
h, cnt = letters(f"{n}-l", "KEREM AYDIN")
add(n, scene(n, f"""
    #{n}-desk {{ {WOOD} filter: brightness(.6); }}
    #{n}-txt {{ position:absolute; left:20px; right:20px; top:300px; text-align:center; font-family:'Courier Prime'; font-weight:700; font-size:84px; color:#26211b; white-space:nowrap; }}
    {TYPED_CSS} {BRK_CSS}
""", f"""
    <div id="{n}-desk" class="full"></div>
    <div id="{n}-cam" class="full">{typewriter_markup(n, f'<div id="{n}-txt" data-layout-allow-overflow>{h}</div>')}</div>
""", f'      tl.fromTo("#{n}-cam", {{ scale: 1.25 }}, {{ scale: 1.35, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 30%" }}, 0);\n' + type_js(f"{n}-l", cnt, L(n, N.s(41)), 0.13), d))

# 8 kırık A karşılaştırma
n, d = "s08", SC["s08"][1]
h, cnt = letters(f"{n}-l", "AYDIN")
add(n, scene(n, f"""
    #{n}-paper {{ background:{PAPER}; --paper:{PAPER}; }}
    #{n}-txt {{ position:absolute; left:{CAP_LEFT}px; width:{CAP_W}px; top:500px; text-align:center; font-family:'Courier Prime'; font-weight:700; font-size:180px; color:#26211b; }}
    {TYPED_CSS} {BRK_CSS}
""", f"""
    <div id="{n}-paper" class="full"></div>
    <div id="{n}-cam" class="full"><div id="{n}-txt" data-layout-allow-overflow>{h}</div>
      <svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">
        <ellipse id="{n}-ring" cx="262" cy="622" rx="58" ry="50" fill="none" stroke="#b0261c" stroke-width="11" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" opacity="0"/></svg></div>
""", f"""
      tl.fromTo("#{n}-cam", {{ scale: 1 }}, {{ scale: 1.2, duration: {d}, ease: "sine.inOut", transformOrigin: "36% 36%" }}, 0);
      tl.set("#{n}-ring", {{ opacity: 1 }}, {L(n, N.s(45))});
      tl.to("#{n}-ring", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 0.6, ease: "power2.inOut" }}, {L(n, N.s(45))});
""", d))

# 9 eski liste + baş harfler
n, d = "s09", SC["s09"][1]
NAMES7 = ["EMRE KAYA", "SELİN AKTAŞ", "MURAT DEMİR", "AYŞE KORKMAZ", "CAN ÖZTÜRK", "ZEYNEP ARSLAN", "KEREM AYDIN"]
add(n, b_paper(n, d, NAMES7 + ["", "24 KASIM 1985", "— S. A."], times=[None]*7 + [None, None, L(n, N.s(51))],
               strikes={i: 0.0 for i in range(6)}, highlight=(6, 0.0, "#b3221a"), font=56, gap=74, top0=60,
               zoom=(0.0, 1.18, 30, 75, d)))

# 10 kapağın içindeki not (el yazısı)
n, d = "s10", SC["s10"][1]
t1 = L(n, N.s(65)); t2 = L(n, N.s(70))
add(n, scene(n, f"""
    #{n}-lid {{ {WOOD} filter: brightness(.75); }}
    #{n}-note {{ position:absolute; left:170px; top:420px; width:740px; height:640px; background:#ece3cc; box-shadow: 0 20px 36px rgba(0,0,0,.5); transform: rotate(2deg); }}
    #{n}-a, #{n}-b {{ position:absolute; left:0; right:0; text-align:center; font-family:Caveat; font-weight:600; color:#1f2a44; }}
    #{n}-a {{ top:110px; font-size:200px; }} #{n}-b {{ top:380px; font-size:120px; }}
    #{n}-pin {{ position:absolute; left:528px; top:396px; width:28px; height:28px; border-radius:50%; background: radial-gradient(circle at 40% 35%, #e05b4b, #8a1f15); }}
""", f"""
    <div id="{n}-lid" class="full"></div>
    <div id="{n}-cam" class="full"><div id="{n}-note"><div id="{n}-a" data-var-text="frekans">103.17</div><div id="{n}-b">Asla açma.</div></div><div id="{n}-pin"></div></div>
""", f"""
      tl.fromTo("#{n}-a", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 1.4, ease: "none" }}, {t1});
      tl.fromTo("#{n}-b", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 1.0, ease: "none" }}, {t2});
      tl.fromTo("#{n}-cam", {{ scale: 1 }}, {{ scale: 1.1, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 40%" }}, 0);
""", d, [{"id": "frekans", "type": "string", "label": "Frekans", "default": "103.17"}]))

# 11 LED 03:16
add("s11", b_clock("s11", SC["s11"][1], text="03:16", push=(1.04, 1.16)))
# 12 kadran 103.17'ye
n, d = "s12", SC["s12"][1]
add(n, b_dial(n, d, f_from=97.0, f_to=103.17, move=(0.2, L(n, N.e(87)) - 0.2), tremble=3))
# 13 babanın sesi
n, d = "s13", SC["s13"][1]
add(n, b_dial(n, d, f_from=103.17, f_to=103.17, tremble=6, text="KEREM...\nOĞLUM.", text_size=130, text_top=820,
              text_times=[0.05 + i*0.09 for i in range(8)] + [3.69 + i*0.1 for i in range(6)]))
# 14 kapanış
add("s14", b_endcard("s14", SC["s14"][1], "BÖLÜM 3 · BABAMIN ADI", "Bölüm 4 çok yakında"))

# ---- altyazılar
G = [("Kâğıttaki harfleri tanıdım.", 0, 2), ("Her A harfinin sağ ayağı kırıktı.", 3, 8), ("Bu, bir daktilonun izidir.", 9, 12),
     ("Her daktilonun kendi parmak izi vardır.", 13, 18), ("Babam, Selim Aydın,", 19, 21), ("radyo tamircisiydi.", 22, 22),
     ("Ben beş yaşındayken öldü.", 23, 26), ("Annem eşyalarını bodrumda saklıyordu.", 27, 30), ("Tozlu bir sandığın içinde...", 31, 34),
     ("onun daktilosu duruyordu.", 35, 37), ("Bir kâğıt taktım.", 38, 40), ("Adımı yazdım.", 41, 42), ("A harflerinin sağ ayağı...", 43, 46),
     ("kırıktı.", 47, 47), ("Listeyi babam yazmıştı.", 48, 50), ("Ben doğmadan beş yıl önce.", 51, 55), ("Sandığın kapağının içinde,", 56, 58),
     ("onun el yazısıyla bir not vardı.", 59, 64), ("103.17. Asla açma.", 65, 71), ("O gece, saat üçü on yediye", 72, 77),
     ("bir dakika kala...", 78, 80), ("radyoyu 103.17'ye çevirdim.", 81, 87)]
groups = fit_groups([(t, N.s(a), N.e(b)) for t, a, b in G], FATHER_T - 0.05)

audio = [("vo", "assets/audio/anlatim.wav", 0, nd, 1, 10, None),
         ("vo-baba", "assets/audio/radyo-baba.wav", FATHER_T, fd, 1, 10, None),
         ("fx-type", "assets/audio/typing.mp3", r2(SC["s07"][0] + L("s07", N.s(41)) - 0.3), 1.54, 0.25, 11, None),
         ("fx-tune", "assets/audio/static-burst-1.wav", r2(SC["s12"][0] + 0.2), 0.9, 0.25, 11, None),
         ("fx-end", "assets/audio/impact-bass-2.mp3", r2(END + 0.05 + 0.033 - 1.986), 2.59, 0.4, 12, None),
         ("music", "assets/audio/muzik.mp3", 0, ROOT, 1, 13, None)]
write_episode(PROJ, "03:17 · Bölüm 3 · Babamın Adı", out, groups, audio, ROOT, FATHER_T, [(SC["s13"][0] - 0.05, 0.3, 0.3)])
print("ok", ROOT, {k: v for k, v in SC.items()})
