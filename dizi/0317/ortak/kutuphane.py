"""03:17 dizisi - ortak sahne kütüphanesi.

Bölüm 1'in üreticisindeki temel parçaları (LED saat, kadran, radyo dokuları, lambalar, parazit)
yükler ve üstüne tekrar kullanılabilir sahne kurucuları ekler. Her kurucu `scene()` ile tam bir
alt-kompozisyon HTML'i döndürür. Bölüm betikleri (bolum-0N/kaynak/sahneleri-uret.py) bunları
kullanarak sahneleri, altyazıları ve index.html'i üretir.
"""
import json, os, random, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EP1 = os.path.join(HERE, "..", "bolum-01", "kaynak", "sahneleri-uret.py")
_g = {"__file__": EP1, "__name__": "ep1_helpers"}
_argv = sys.argv
sys.argv = [EP1, ".", os.path.join(HERE, "..", "bolum-01", "kaynak", "anlatim-transcript.json")]
exec(compile(open(EP1).read().split("files = {}")[0], EP1, "exec"), _g)
sys.argv = _argv
_g["FONTS"] += "\n" + open(os.path.join(HERE, "caveat.css")).read()
_g["SEGS"].update({"2": "abdeg", "4": "bcfg", "5": "acdfg", "6": "acdefg", "8": "abcdefg", "9": "abcdfg"})

scene = _g["scene"]; led = _g["led"]; clock_markup = _g["clock_markup"]; blink = _g["blink"]
scale_strip = _g["scale_strip"]; tubes_markup = _g["tubes"]
WOOD = _g["WOOD"]; PLASTER = _g["PLASTER"]; LED_CSS = _g["LED_CSS"]; DIAL_CSS = _g["DIAL_CSS"]
TUBES_CSS = _g["TUBES_CSS"]; NOISE_JS = _g["NOISE_JS"]

def clock_markup2(prefix, top, text="03:17"):
    return f"""
      <div class="clockbody" style="top:{top}px">
        <div class="clockglass"><div id="{prefix}-led">{led(prefix, text)}</div></div>
        <div class="clockfoot"><i></i><i></i><i></i></div>
      </div>"""

WALLPAPER = ("background: radial-gradient(circle at 50% 50%, rgba(255,255,255,.06) 0 18px, transparent 19px) 0 0 / 110px 110px,"
             "radial-gradient(circle at 50% 50%, rgba(0,0,0,.08) 0 34px, transparent 35px) 55px 55px / 110px 110px, linear-gradient(180deg,#6c745f,#535a49);")
WALLPAPER_NIGHT = ("background: radial-gradient(circle at 50% 50%, rgba(255,255,255,.03) 0 18px, transparent 19px) 0 0 / 110px 110px,"
                   "linear-gradient(180deg,#2a2e25,#1b1e18);")
BEAM = "position:absolute; left:-260px; top:-200px; width:640px; height:2400px; background: linear-gradient(180deg, rgba(255,236,196,.26), rgba(255,236,196,.05)); transform: rotate(-24deg);"
CAP_LEFT, CAP_W = 120, 660  # TikTok güvenli sütun

def r2(x): return round(x, 2)

def dust_svg(seed, n=80, y0=150, y1=1750, alpha=(.15, .22, .3)):
    r = random.Random(seed)
    dots = "".join(f'<circle cx="{r.randint(10,1070)}" cy="{r.randint(y0,y1)}" r="{r.choice([1.5,2,2.5,3])}" fill="rgba(240,232,210,{r.choice(alpha)})"/>' for _ in range(n))
    return f'<svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0" data-layout-ignore>{dots}</svg>'

def typed(prefix, text, cls="tl"):
    out, i = [], 0
    for ch in text:
        if ch == "\n": out.append("<br>")
        elif ch == " ": out.append('<span class="sp"> </span>')
        else:
            out.append(f'<span id="{prefix}{i}" class="{cls}">{ch}</span>'); i += 1
    return "".join(out), i

def type_js(prefix, n, t0, step, extra=""):
    return "\n".join(f'      tl.fromTo("#{prefix}{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.02{extra} }}, {r2(t0 + i*step)});' for i in range(n))

TYPED_CSS = ".tl { display:inline-block; } .sp { display:inline-block; width:.6em; }"

# ------------------------------------------------------------------ LED saat
def b_clock(cid, d, hook=None, text="03:17", push=(1.0, 1.07), flicker_end=False, top=580):
    hook_html = f'<div id="{cid}-hook" data-var-text="hook">{hook}</div>' if hook else ""
    vars_ = [{"id": "hook", "type": "string", "label": "Açılış cümlesi", "default": hook}] if hook else None
    fl = ""
    if flicker_end:
        fl = (f'      tl.set("#{cid}-led", {{ opacity: 0.3 }}, {r2(d-0.3)}); tl.set("#{cid}-led", {{ opacity: 1 }}, {r2(d-0.24)});\n'
              f'      tl.set("#{cid}-led", {{ opacity: 0.4 }}, {r2(d-0.16)}); tl.set("#{cid}-led", {{ opacity: 1 }}, {r2(d-0.11)});')
    return scene(cid, LED_CSS + f"""
    #{cid}-wall {{ {PLASTER('#17120f', '#0f0b09')} }}
    #{cid}-blinds {{ position:absolute; right:-120px; top:120px; width:820px; height:900px;
      background: repeating-linear-gradient(-18deg, rgba(150,165,190,.07) 0 46px, transparent 46px 104px); }}
    #{cid}-table {{ position:absolute; left:0; right:0; top:{top+600}px; bottom:0; {WOOD} box-shadow: inset 0 14px 18px rgba(0,0,0,.5); }}
    #{cid}-hook {{ position:absolute; left:150px; right:200px; top:330px; text-align:center; color:#efe6d8;
      font-family:Oswald; font-weight:700; font-size:86px; line-height:1; letter-spacing:.01em; }}
""", f"""
    <div id="{cid}-cam" class="full">
      <div id="{cid}-wall" class="full"></div><div id="{cid}-blinds"></div><div id="{cid}-table"></div>
      {clock_markup2(cid, top, text)}
    </div>
    {hook_html}
""", f"""
      tl.fromTo("#{cid}-cam", {{ scale: {push[0]} }}, {{ scale: {push[1]}, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 48%" }}, 0);
{blink(f'#{cid}-colon', 0, d - 0.1)}
{fl}
""", d, vars_)

# ------------------------------------------------------------------ kadran: frekans ayarı
def strip_x(mhz, start=90, step_px=300):
    return 540 - (60 + (mhz - start) / 2 * step_px)

def b_dial(cid, d, f_from=96.0, f_to=103.17, move=(0.0, None), tremble=4, text=None, text_color="#2a1608",
           text_times=None, text_size=180, text_top=880, red_from=None, flicker=None, light_dim=None):
    """Kehribar kadran yakın çekim. move=(başlangıç, bitiş) saniyede f_from->f_to. text: kadranda daktilo yazısı."""
    m0, m1 = move[0], (move[1] if move[1] is not None else move[0] + 2.0)
    body_text, js_text = "", ""
    if text:
        h, n = typed(f"{cid}-l", text)
        body_text = f'<div id="{cid}-text" data-layout-allow-overflow>{h}</div>'
        times = text_times or [0.3 + i * 0.12 for i in range(n)]
        js_text = "\n".join(f'      tl.fromTo("#{cid}-l{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.02 }}, {r2(t)});' for i, t in enumerate(times[:n]))
        if red_from is not None:
            js_text += "\n" + "\n".join(f'      tl.set("#{cid}-l{i}", {{ color: "#b3221a" }}, 0);' for i in range(red_from, n))
    fl_js = ""
    if flicker:
        for t in flicker:
            fl_js += f'      tl.set("#{cid}-glass", {{ opacity: 0.35 }}, {r2(t)}); tl.set("#{cid}-glass", {{ opacity: 1 }}, {r2(t+0.06)});\n'
    dim_js = f'      tl.to("#{cid}-glass", {{ filter: "saturate(.35) brightness(.75)", duration: 0.8 }}, {light_dim});\n' if light_dim is not None else ""
    reps = max(0, int(d / 0.11) - 1)
    return scene(cid, DIAL_CSS + f"""
    #{cid}-glass {{ position:absolute; inset:0; }}
    #{cid}-vig {{ position:absolute; inset:0; background: radial-gradient(ellipse at 50% 45%, transparent 50%, rgba(60,25,5,.6) 100%); }}
    #{cid}-strip {{ position:absolute; left:0; top:300px; }}
    #{cid}-needle {{ left:535px; top:260px; height:500px; width:14px; border-radius:7px; }}
    #{cid}-text {{ position:absolute; left:{CAP_LEFT}px; width:{CAP_W}px; top:{text_top}px; text-align:center; font-family:'Courier Prime'; font-weight:700;
      font-size:{text_size}px; line-height:1.15; color:{text_color}; }}
    {TYPED_CSS.replace('.tl', f'#{cid}-text .tl').replace('.sp', f'#{cid}-text .sp')}
""", f"""
    <div id="{cid}-glass" class="full amber"></div>
    <div id="{cid}-strip" data-layout-ignore>{scale_strip(3400, 150, 250, start=90, step_px=300)}</div>
    <div id="{cid}-needle" class="needle"></div>
    <div id="{cid}-vig"></div>
    {body_text}
""", f"""
      tl.fromTo("#{cid}-strip", {{ x: {r2(strip_x(f_from))} }}, {{ x: {r2(strip_x(f_to))}, duration: {r2(max(0.1, m1-m0))}, ease: "power3.inOut" }}, {m0});
      tl.fromTo("#{cid}-needle", {{ x: -{tremble} }}, {{ x: {tremble}, duration: 0.11, ease: "sine.inOut", yoyo: true, repeat: {reps} }}, 0);
{js_text}
{fl_js}{dim_js}""", d)

# ------------------------------------------------------------------ radyo (oda içinde)
RADIO_CSS = f"""
    .cab {{ position:absolute; width:900px; height:960px;
      border-radius: 420px 420px 40px 40px / 300px 300px 40px 40px; {WOOD}
      box-shadow: 0 40px 70px rgba(0,0,0,.6), inset 0 0 0 14px rgba(30,16,7,.55), inset 0 24px 30px rgba(255,220,170,.10); transform-origin: 50% 100%; }}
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

def radio_markup(p, left=90, top=380, scale=1.0, dusty=False):
    return f"""
      <div class="cab" id="{p}-cab" style="left:{left}px;top:{top}px;transform:scale({scale})">
        <div class="dial"><div class="light amber" id="{p}-light"></div><div class="scale" id="{p}-scale" data-layout-ignore>{SMALL_SCALE}</div><div class="ndl needle" id="{p}-ndl"></div></div>
        <div class="grille"><i style="left:180px"></i><i style="left:289px"></i><i style="left:398px"></i></div>
        <div class="knob" style="left:110px"></div><div class="knob" style="right:110px"></div>
        {'<div class="dust"></div>' if dusty else ''}
      </div>"""

def light_on_js(p, t, needle_to=520, lit=True):
    if t is None:
        return f'      tl.set("#{p}-light", {{ opacity: {1 if lit else 0} }}, 0); tl.set("#{p}-ndl", {{ x: {needle_to if lit else 0} }}, 0);\n'
    return (f'      tl.set("#{p}-light", {{ opacity: 0 }}, 0);\n'
            f'      tl.set("#{p}-light", {{ opacity: 0.55 }}, {r2(t)}); tl.set("#{p}-light", {{ opacity: 0.05 }}, {r2(t+0.07)});\n'
            f'      tl.set("#{p}-light", {{ opacity: 0.75 }}, {r2(t+0.16)}); tl.set("#{p}-light", {{ opacity: 0.25 }}, {r2(t+0.23)});\n'
            f'      tl.to("#{p}-light", {{ opacity: 1, duration: 0.25, ease: "power2.out" }}, {r2(t+0.32)});\n'
            f'      tl.fromTo("#{p}-ndl", {{ x: 0 }}, {{ x: {needle_to}, duration: 1.0, ease: "power3.out" }}, {r2(t+0.3)});\n')

def b_radio(cid, d, mood="night", light_on=None, lit=False, needle_to=520, dusty=False, push=(1.0, 1.06), pulse=False, chaos=None):
    wall = WALLPAPER if mood == "day" else (PLASTER('#2c2f29', '#20231e') if mood == "workshop" else WALLPAPER_NIGHT)
    beam = f'<div id="{cid}-beam" style="{BEAM}"></div>' if mood == "day" else ""
    dark = '' if mood == "day" else f'<div class="full" style="background: radial-gradient(ellipse at 50% 40%, transparent 35%, rgba(0,0,0,.55) 90%)"></div>'
    js = f'      tl.set("#{cid}-scale", {{ scale: 0.5 }}, 0);\n' + light_on_js(cid, light_on, needle_to, lit)
    js += f'      tl.fromTo("#{cid}-cam", {{ scale: {push[0]} }}, {{ scale: {push[1]}, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 40%" }}, 0);\n'
    if pulse:
        js += f'      tl.fromTo("#{cid}-cab", {{ scale: 1 }}, {{ scale: 1.012, duration: 0.18, ease: "sine.inOut", yoyo: true, repeat: {max(0,int(d/0.18)-1)} }}, 0);\n'
    if chaos is not None:
        js += f'      tl.fromTo("#{cid}-ndl", {{ x: {needle_to-40} }}, {{ x: {needle_to+40}, duration: 0.05, yoyo: true, repeat: {max(0,int((d-chaos)/0.05)-1)}, ease: "none" }}, {chaos});\n'
        js += "".join(f'      tl.set("#{cid}-light", {{ opacity: {0.2 if k%2==0 else 1} }}, {r2(chaos + k*0.09)});\n' for k in range(int((d-chaos)/0.09)))
    return scene(cid, DIAL_CSS + RADIO_CSS + f"""
    #{cid}-wall {{ {wall} }}
    #{cid}-table {{ position:absolute; left:0; right:0; top:1330px; bottom:0; {WOOD} box-shadow: inset 0 16px 20px rgba(0,0,0,.4); {'filter: brightness(.55);' if mood!='day' else ''} }}
""", f"""
    <div id="{cid}-cam" class="full">
      <div id="{cid}-wall" class="full"></div><div id="{cid}-table"></div>
      {radio_markup(cid, dusty=dusty)}
      {beam}{dark}
      {dust_svg(len(cid)*97) if dusty else ''}
    </div>
""", js, d)

def b_two_radios(cid, d, tune_t=None, chaos=None, lit=False):
    js = ""
    for p, x in ((f"{cid}a", -70), (f"{cid}b", 450)):
        js += f'      tl.set("#{p}-scale", {{ scale: 0.5 }}, 0);\n'
        js += light_on_js(p, tune_t + (0 if p.endswith('a') else 0.25), 520, lit) if tune_t is not None else light_on_js(p, None, 520, lit)
        if chaos is not None:
            js += f'      tl.fromTo("#{p}-ndl", {{ x: 480 }}, {{ x: 560, duration: 0.05, yoyo: true, repeat: {max(0,int((d-chaos)/0.05)-1)}, ease: "none" }}, {chaos});\n'
            js += "".join(f'      tl.set("#{p}-light", {{ opacity: {0.15 if (k+(p[-1]=="b"))%2==0 else 1} }}, {r2(chaos + k*0.08)});\n' for k in range(int((d-chaos)/0.08)))
    js += f'      tl.fromTo("#{cid}-cam", {{ scale: 1 }}, {{ scale: 1.06, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 50%" }}, 0);\n'
    if chaos is not None:
        js += f'      tl.fromTo("#{cid}-shake", {{ x: -4 }}, {{ x: 4, duration: 0.04, yoyo: true, repeat: {max(0,int((d-chaos)/0.04)-1)}, ease: "none" }}, {chaos});\n'
    return scene(cid, DIAL_CSS + RADIO_CSS + f"""
    #{cid}-wall {{ {WALLPAPER_NIGHT} }}
    #{cid}-floor {{ position:absolute; left:0; right:0; top:1180px; bottom:0; {WOOD} filter: brightness(.45); }}
""", f"""
    <div id="{cid}-cam" class="full">
      <div id="{cid}-wall" class="full"></div><div id="{cid}-floor"></div>
      <div id="{cid}-shake" class="full">
        {radio_markup(cid+'a', left=-170, top=140, scale=0.5)}
        {radio_markup(cid+'b', left=350, top=140, scale=0.5)}
      </div>
      <div class="full" style="background: radial-gradient(ellipse at 50% 45%, transparent 35%, rgba(0,0,0,.6) 90%)"></div>
    </div>
""", js, d)

# ------------------------------------------------------------------ kâğıt / liste
PAPER_OLD = "#d6cba9"
def b_paper(cid, d, lines, times=None, strikes=None, highlight=None, zoom=None, font=64, top0=80, gap=96, extra_html="", extra_js="", paper=PAPER_OLD, line_left=100):
    """lines: kâğıttaki satırlar. times: her satırın belirdiği an (None = baştan görünür).
    strikes: {satır: an}  highlight: (satır, an, renk)  zoom: (an, ölçek, x%, y%, süre)"""
    html = []
    for i, ln in enumerate(lines):
        stk = f'<div class="stk" id="{cid}-s{i}"></div>' if strikes and i in strikes else ""
        html.append(f'<div id="{cid}-n{i}" class="nm" style="top:{top0 + i*gap}px">{ln}{stk}</div>')
    js = ""
    if times:
        js += "\n".join(f'      tl.fromTo("#{cid}-n{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.03 }}, {r2(t)});' for i, t in enumerate(times) if t is not None) + "\n"
    if strikes:
        js += "\n".join(f'      tl.fromTo("#{cid}-s{i}", {{ width: 0 }}, {{ width: {28 + int(font*0.61*len(lines[i]))}, duration: 0.22, ease: "power2.out" }}, {r2(t)});' for i, t in strikes.items()) + "\n"
    if highlight:
        i, t, col = highlight
        js += f'      tl.fromTo("#{cid}-n{i}", {{ color: "#26211b" }}, {{ color: "{col}", duration: 0.25 }}, {r2(t)});\n'
    if zoom:
        t, s, x, y, du = zoom
        js += f'      tl.fromTo("#{cid}-cam", {{ scale: 1, y: 0 }}, {{ scale: {s}, duration: {du}, ease: "power3.inOut", transformOrigin: "{x}% {y}%" }}, {r2(t)});\n'
    return scene(cid, f"""
    #{cid}-desk {{ {WOOD} }}
    #{cid}-paper {{ position:absolute; left:80px; top:300px; width:920px; height:1240px; background:{paper};
      background-image: radial-gradient(ellipse at 30% 20%, rgba(120,90,30,.12), transparent 60%), linear-gradient(90deg, transparent 49.6%, rgba(90,70,30,.25) 50%, transparent 50.4%),
        linear-gradient(180deg, transparent 49.7%, rgba(90,70,30,.22) 50%, transparent 50.3%);
      box-shadow: 0 30px 50px rgba(0,0,0,.55); }}
    #{cid}-paper .nm {{ position:absolute; left:{line_left}px; font-family:'Courier Prime'; font-weight:700; font-size:{font}px; line-height:1; color:#26211b; white-space:nowrap; }}
    #{cid}-paper .stk {{ position:absolute; left:-14px; top:{int(font*0.44)}px; height:9px; width:0; background:#2a2520; border-radius:4px; }}
""", f"""
    <div id="{cid}-desk" class="full"></div>
    <div id="{cid}-cam" class="full">
      <div id="{cid}-paper">{''.join(html)}{extra_html}</div>
    </div>
""", js + extra_js, d)

# ------------------------------------------------------------------ büyük yazı
def b_bigtype(cid, d, items, ground="dark"):
    """items: [(metin, top, px, renk, font, an, id)]"""
    bg = f"{WOOD} filter: brightness(.55);" if ground == "dark" else f"{WOOD}"
    html, js = [], []
    for k, (txt, top, px, col, fam, t, *rest) in enumerate(items):
        iid = f"{cid}-i{k}"
        html.append(f'<div id="{iid}" style="position:absolute;left:{CAP_LEFT}px;width:{CAP_W}px;top:{top}px;text-align:center;font-family:{fam};font-weight:700;font-size:{px}px;line-height:1;color:{col}">{txt}</div>')
        if t is not None:
            js.append(f'      tl.fromTo("#{iid}", {{ opacity: 0, scale: 1.2 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "power4.out" }}, {r2(t)});')
    return scene(cid, f"    #{cid}-g {{ {bg} }}\n", f'    <div id="{cid}-g" class="full"></div>\n    ' + "\n    ".join(html), "\n".join(js), d)

# ------------------------------------------------------------------ lambalar
def b_tubes(cid, d, mood="bench", ignite=None, explode=None, paper=None, push=(1.0, 1.08)):
    bench_f = {"bench": ".8", "dark": ".38"}[mood]
    js = f'      tl.fromTo("#{cid}-cam", {{ scale: {push[0]} }}, {{ scale: {push[1]}, duration: {d}, ease: "sine.inOut", transformOrigin: "47% 38%" }}, 0);\n'
    if ignite is not None:
        for i, t in enumerate(ignite):
            js += (f'      tl.fromTo("#{cid}-f{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power2.out" }}, {r2(t)});\n'
                   f'      tl.fromTo("#{cid}-h{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6, ease: "power1.out" }}, {r2(t)});\n')
    if explode is not None:
        for i, t in enumerate(explode):
            js += (f'      tl.set("#{cid}-f{i}", {{ opacity: 1 }}, 0); tl.set("#{cid}-h{i}", {{ opacity: 1 }}, 0);\n'
                   f'      tl.set("#{cid}-x{i}", {{ opacity: 1 }}, {r2(t)}); tl.to("#{cid}-x{i}", {{ opacity: 0, duration: 0.25 }}, {r2(t+0.05)});\n'
                   f'      tl.set("#{cid}-f{i}", {{ opacity: 0 }}, {r2(t+0.05)}); tl.set("#{cid}-h{i}", {{ opacity: 0 }}, {r2(t+0.05)});\n'
                   f'      tl.set("#{cid}-k{i}", {{ opacity: 1 }}, {r2(t+0.05)});\n'
                   f'      tl.to("#{cid}-shake", {{ x: -9, duration: 0.04, yoyo: true, repeat: 1, ease: "none" }}, {r2(t)});\n')
    paper_html = ""
    if paper:
        paper_html = f'<div id="{cid}-paper" style="position:absolute;left:440px;top:520px;width:150px;height:260px;background:linear-gradient(90deg,#d9cfb3 0 48%,#c8bd9f 50%,#d9cfb3 52%);box-shadow:0 8px 14px rgba(0,0,0,.45)"></div>'
        js += f'      tl.fromTo("#{cid}-paper", {{ y: 0, rotation: -4 }}, {{ y: -170, rotation: -9, duration: 1.4, ease: "power2.inOut" }}, {r2(paper)});\n'
    xs = [150, 320, 490, 660]
    flashes = "".join(f'<div id="{cid}-x{i}" style="position:absolute;left:{x-60}px;top:380px;width:252px;height:430px;border-radius:50%;opacity:0;background:radial-gradient(circle, rgba(255,255,240,.95), rgba(255,230,180,.4) 40%, transparent 70%)"></div>'
                      f'<svg id="{cid}-k{i}" style="position:absolute;left:{x}px;top:470px;opacity:0" width="132" height="330" viewBox="0 0 132 330"><path d="M20 60 L60 120 L40 170 L80 230 M60 120 L100 140 M80 230 L110 260" stroke="rgba(230,240,245,.75)" stroke-width="3" fill="none"/></svg>'
                      for i, x in enumerate(xs)) if explode else ""
    return scene(cid, TUBES_CSS + f"""
    #{cid}-bench {{ {WOOD} filter: brightness({bench_f}); }}
    #{cid}-light {{ position:absolute; inset:0; background: radial-gradient(ellipse 900px 900px at 30% 20%, rgba(255,236,196,{'.2' if mood=='bench' else '0'}), rgba(0,0,0,{'.45' if mood=='bench' else '.6'}) 80%); }}
""", f"""
    <div id="{cid}-cam" class="full">
      <div id="{cid}-bench" class="full"></div>
      <div id="{cid}-shake" class="full">{tubes_markup(cid, 470)}
      {paper_html}{flashes}</div>
      <div id="{cid}-light"></div>
    </div>
""", js, d)

# ------------------------------------------------------------------ duvar saati
def b_wallclock(cid, d, hm=(3, 17), jump=None, push=(1.0, 1.25), night=False):
    h, m = hm
    ha = (h + m/60) * 30; ma = m * 6
    js = f'      tl.fromTo("#{cid}-cam", {{ scale: {push[0]} }}, {{ scale: {push[1]}, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 32%" }}, 0);\n'
    if jump is None:
        js += f'      tl.fromTo("#{cid}-sec", {{ rotation: 208 }}, {{ rotation: 210.5, duration: 0.5, ease: "power4.out", yoyo: true, repeat: {max(0,int(d/0.5)-1)}, svgOrigin: "290 290" }}, 0);\n'
    else:
        js += (f'      tl.fromTo("#{cid}-sec", {{ rotation: 208 }}, {{ rotation: 210.5, duration: 0.5, ease: "power4.out", yoyo: true, repeat: {max(0,int(jump/0.5)-1)}, svgOrigin: "290 290" }}, 0);\n'
               f'      tl.set("#{cid}-min", {{ opacity: 0 }}, {r2(jump)}); tl.set("#{cid}-min2", {{ opacity: 1 }}, {r2(jump)});\n'
               f'      tl.to("#{cid}-sec", {{ rotation: "+=" + {r2((d-jump)*6)}, duration: {r2(d-jump)}, ease: "none", svgOrigin: "290 290" }}, {r2(jump)});\n')
    wall = WALLPAPER_NIGHT if night else WALLPAPER
    beam = "" if night else f'<div style="{BEAM}"></div>'
    return scene(cid, f"""
    #{cid}-wall {{ {wall} }}
    #{cid}-clock {{ position:absolute; left:250px; top:330px; width:580px; height:580px; border-radius:50%;
      background: radial-gradient(circle, #ebe5d6 0 62%, #d9d1bd 66%, #3a2414 67% 76%, #241508 77%); box-shadow: 0 30px 50px rgba(0,0,0,.45); }}
""", f"""
    <div id="{cid}-cam" class="full">
      <div id="{cid}-wall" class="full"></div>
      <div id="{cid}-clock">
        <svg class="full" width="580" height="580" viewBox="0 0 580 580" style="position:absolute;left:0;top:0">
          {''.join(f'<rect x="284" y="78" width="12" height="{44 if k%3==0 else 22}" fill="#2a241d" transform="rotate({k*30} 290 290)"/>' for k in range(12))}
          <rect x="282" y="160" width="16" height="140" rx="8" fill="#1e1a15" transform="rotate({ha} 290 290)"/>
          <rect id="{cid}-min" x="285" y="100" width="10" height="200" rx="5" fill="#1e1a15" transform="rotate({ma} 290 290)"/>
          <rect id="{cid}-min2" x="285" y="100" width="10" height="200" rx="5" fill="#1e1a15" opacity="0" transform="rotate({ma+6} 290 290)"/>
          <g id="{cid}-sec"><rect x="288" y="92" width="4" height="230" fill="#a8231a"/></g>
          <circle cx="290" cy="290" r="16" fill="#1e1a15"/>
        </svg>
      </div>
      {beam}
      {'<div class="full" style="background: radial-gradient(ellipse at 50% 30%, transparent 30%, rgba(0,0,0,.65) 85%)"></div>' if night else ''}
      {dust_svg(len(cid)*31)}
    </div>
""", js, d)

# ------------------------------------------------------------------ kapı
def b_door(cid, d, open_t=None, night=False, push=(1.0, 1.08)):
    wall = PLASTER('#3b3f36', '#2a2d26') if night else PLASTER('#8d8a7c', '#6f6c60')
    TAPE = "POLİS · GİRMEYİNİZ · " * 4
    js = f'      tl.fromTo("#{cid}-cam", {{ scale: {push[0]} }}, {{ scale: {push[1]}, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 40%" }}, 0);\n'
    if open_t is not None:
        js += f'      tl.fromTo("#{cid}-door", {{ rotationY: 0 }}, {{ rotationY: -26, duration: 1.4, ease: "power2.inOut", transformPerspective: 1600 }}, {r2(open_t)});\n'
    return scene(cid, f"""
    #{cid}-wall {{ {wall} }}
    #{cid}-frame {{ position:absolute; left:220px; top:330px; width:640px; height:1260px; background:#0b0806; box-shadow: 0 0 0 22px #3a2414, 0 30px 60px rgba(0,0,0,.45); }}
    #{cid}-door {{ position:absolute; left:0; top:0; width:640px; height:1260px; transform-origin: 0 50%;
      background: repeating-linear-gradient(90deg, rgba(0,0,0,.16) 0 2px, transparent 2px 21px), linear-gradient(180deg,#5a3720,#3f2615); }}
    #{cid}-door .panel {{ position:absolute; left:70px; right:70px; border-radius:6px; box-shadow: inset 6px 6px 10px rgba(0,0,0,.45), inset -4px -4px 8px rgba(255,210,160,.08); }}
    #{cid}-plate {{ position:absolute; left:240px; top:130px; width:160px; height:120px; border-radius:50%;
      background: radial-gradient(ellipse at 40% 30%, #f0d48a, #a07c2c 75%); box-shadow: 0 6px 10px rgba(0,0,0,.5);
      font-family:Oswald; font-weight:700; font-size:92px; line-height:120px; text-align:center; color:#2b1d0c; }}
    #{cid}-knob {{ position:absolute; left:540px; top:640px; width:64px; height:64px; border-radius:50%;
      background: radial-gradient(circle at 35% 30%, #f3d98f, #8a6a22 75%); box-shadow: 0 8px 12px rgba(0,0,0,.5); }}
    #{cid}-cam .tape {{ position:absolute; height:90px; background:#efc31a; color:#141210; overflow:hidden; white-space:nowrap;
      font-family:Oswald; font-weight:700; font-size:46px; line-height:90px; letter-spacing:.04em; box-shadow: 0 10px 16px rgba(0,0,0,.35); }}
""", f"""
    <div id="{cid}-cam" class="full">
      <div id="{cid}-wall" class="full"></div>
      <div id="{cid}-frame"><div id="{cid}-door">
        <div class="panel" style="top:300px;height:380px"></div><div class="panel" style="top:760px;height:420px"></div>
        <div id="{cid}-plate">7</div><div id="{cid}-knob"></div>
      </div></div>
      <div class="tape" data-layout-ignore style="left:-120px;top:900px;width:520px;transform:rotate(-13deg)">{TAPE}</div>
      <div class="tape" data-layout-ignore style="left:780px;top:1180px;width:420px;transform:rotate(68deg)">{TAPE}</div>
      {'<div class="full" style="background: radial-gradient(ellipse at 50% 40%, transparent 30%, rgba(0,0,0,.6) 85%)"></div>' if night else ''}
    </div>
""", js, d)

# ------------------------------------------------------------------ altı kişi (siluet)
def person(x, y, s, pid, eyes=False):
    e = (f'<g id="{pid}-eyes" opacity="0"><circle cx="{x-18*s}" cy="{y+2*s}" r="{5*s}" fill="#d8d2c2"/><circle cx="{x+18*s}" cy="{y+2*s}" r="{5*s}" fill="#d8d2c2"/></g>') if eyes else ""
    return (f'<g fill="#0b0a09"><ellipse cx="{x}" cy="{y}" rx="{70*s}" ry="{86*s}"/>'
            f'<path d="M {x-40*s} {y+70*s} L {x+40*s} {y+70*s} L {x+50*s} {y+118*s} C {x+150*s} {y+128*s}, {x+200*s} {y+180*s}, {x+212*s} {y+260*s} L {x+230*s} {y+400*s} L {x-230*s} {y+400*s} L {x-212*s} {y+260*s} C {x-200*s} {y+180*s}, {x-150*s} {y+128*s}, {x-50*s} {y+118*s} Z"/></g>{e}')

def b_people(cid, d, turn_t=None, light=0.35, push=(1.0, 1.08), whisper_t=None):
    pos = [(220, 620, .62), (540, 600, .62), (860, 620, .62), (300, 1000, .8), (780, 1000, .8)]
    pos = [(170, 640, .55), (420, 620, .55), (660, 620, .55), (910, 640, .55), (300, 980, .72), (780, 980, .72)]
    people = "".join(person(x, y, s, f"{cid}-p{i}", eyes=True) for i, (x, y, s) in enumerate(pos))
    js = f'      tl.fromTo("#{cid}-cam", {{ scale: {push[0]} }}, {{ scale: {push[1]}, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 45%" }}, 0);\n'
    if turn_t is not None:
        js += "".join(f'      tl.to("#{cid}-p{i}-eyes", {{ opacity: 1, duration: 0.08 }}, {turn_t});\n' for i in range(6))
        js += f'      tl.fromTo("#{cid}-cam", {{ x: 0 }}, {{ x: -10, duration: 0.05, yoyo: true, repeat: 3, ease: "none" }}, {turn_t});\n'
    return scene(cid, f"""
    #{cid}-wall {{ {WALLPAPER_NIGHT} }}
    #{cid}-light {{ position:absolute; left:560px; top:300px; width:420px; height:640px; background: linear-gradient(180deg, rgba(200,205,220,{light}), rgba(200,205,220,{light/3:.2f})); transform: skewY(-12deg); }}
    #{cid}-floor {{ position:absolute; left:0; right:0; top:1380px; bottom:0; background: linear-gradient(180deg,#141210,#0a0908); }}
""", f"""
    <div id="{cid}-cam" class="full">
      <div id="{cid}-wall" class="full"></div><div id="{cid}-light"></div><div id="{cid}-floor"></div>
      <svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">{people}</svg>
    </div>
""", js, d)

# ------------------------------------------------------------------ parazit
def b_static(cid, d, word=None, word_t=None, color="#ec3a2b"):
    w = (f'<div id="{cid}-ground" class="full" style="background:#0f0a07;opacity:0"></div>'
         f'<div id="{cid}-word" style="position:absolute;left:{CAP_LEFT}px;width:{CAP_W}px;top:600px;text-align:center;font-family:Oswald;font-weight:700;font-size:170px;line-height:1;color:{color};opacity:0">{word}</div>') if word else ""
    js = NOISE_JS.replace("OWNER", cid)
    if word:
        js += (f'      tl.to("#{cid}-ground", {{ opacity: 0.85, duration: 0.5 }}, {r2(word_t)});\n'
               f'      tl.to("#{cid}-word", {{ opacity: 1, duration: 0.5 }}, {r2(word_t)});\n')
    return scene(cid, "    canvas.noise { position:absolute; left:0; top:0; width:1080px; height:1920px; image-rendering: pixelated; }\n",
                 f'    <canvas class="noise" data-owner="{cid}" width="270" height="480"></canvas>\n    {w}', js, d)

# ------------------------------------------------------------------ telefon
def b_phone(cid, d, mode="clock", t_switch=None, day=True, extra_js=""):
    """mode clock: kilit ekranı saati 12:41 -> 03:17 (t_switch). mode app: radyo uygulaması (t_switch açılır).
    mode name: 'ŞİMDİ OKUNUYOR' + gizli isim -> 'SEN.' (t_switch)."""
    bg = WALLPAPER if day else WALLPAPER_NIGHT
    if mode == "clock":
        screen = (f'<div id="{cid}-a" class="ph-big">12:41</div><div id="{cid}-b" class="ph-big" style="color:#ff3b2b;opacity:0">03:17</div>'
                  f'<div class="ph-small">Salı, 25 Kasım</div>')
        js = (f'      tl.set("#{cid}-a", {{ opacity: 0 }}, {r2(t_switch)}); tl.set("#{cid}-b", {{ opacity: 1 }}, {r2(t_switch)});\n'
              f'      tl.fromTo("#{cid}-phone", {{ x: -6 }}, {{ x: 6, duration: 0.04, yoyo: true, repeat: 5, ease: "none" }}, {r2(t_switch)});\n')
    elif mode == "app":
        screen = (f'<div class="ph-small" style="top:200px">RADYO</div><div id="{cid}-f" class="ph-big" style="font-size:150px;top:330px;opacity:.25">103.17</div>'
                  f'<div class="ph-small" style="top:520px">FM</div><div id="{cid}-play" class="ph-play"></div>')
        js = (f'      tl.set("#{cid}-scr", {{ opacity: 0.15 }}, 0); tl.set("#{cid}-scr", {{ opacity: 1 }}, {r2(t_switch)});\n'
              f'      tl.set("#{cid}-f", {{ opacity: 1, color: "#ffb347" }}, {r2(t_switch)});\n')
    else:
        screen = (f'<div class="ph-small" style="top:240px">ŞİMDİ OKUNUYOR</div>'
                  f'<div id="{cid}-bars" style="position:absolute;left:60px;right:60px;top:380px;height:120px;background:repeating-linear-gradient(90deg,#e8e2d4 0 70px,transparent 70px 90px)"></div>'
                  f'<div id="{cid}-name" class="ph-big" style="top:350px;color:#ff3b2b;opacity:0">SEN.</div>')
        js = (f'      tl.fromTo("#{cid}-bars", {{ opacity: 1 }}, {{ opacity: 0.4, duration: 0.2, yoyo: true, repeat: {max(0,int(t_switch/0.2)-1)}, ease: "none" }}, 0);\n'
              f'      tl.set("#{cid}-bars", {{ opacity: 0 }}, {r2(t_switch)}); tl.set("#{cid}-name", {{ opacity: 1 }}, {r2(t_switch)});\n')
    js += f'      tl.fromTo("#{cid}-cam", {{ scale: 1 }}, {{ scale: 1.08, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 40%" }}, 0);\n' + extra_js
    return scene(cid, f"""
    #{cid}-g {{ {bg} }}
    #{cid}-table {{ position:absolute; left:0; right:0; top:1150px; bottom:0; {WOOD} {'' if day else 'filter:brightness(.4);'} }}
    #{cid}-phone {{ position:absolute; left:250px; top:330px; width:580px; height:1100px; border-radius:70px; background:#0c0c0d;
      box-shadow: 0 40px 70px rgba(0,0,0,.55), inset 0 0 0 4px #2a2a2c; }}
    #{cid}-scr {{ position:absolute; left:26px; top:26px; right:26px; bottom:26px; border-radius:50px; overflow:hidden;
      background: linear-gradient(180deg,#1c2430,#0d1117); }}
    #{cid}-scr .ph-big {{ position:absolute; left:0; right:0; top:230px; text-align:center; font-family:Oswald; font-weight:500; font-size:190px; line-height:1; color:#e8e2d4; }}
    #{cid}-scr .ph-small {{ position:absolute; left:0; right:0; top:470px; text-align:center; font-family:Oswald; font-weight:500; font-size:46px; color:#b9c0c8; letter-spacing:.06em; }}
    #{cid}-scr .ph-play {{ position:absolute; left:214px; top:680px; width:100px; height:100px; border-radius:50%; background:#e8e2d4; }}
""", f"""
    <div id="{cid}-cam" class="full">
      <div id="{cid}-g" class="full"></div><div id="{cid}-table"></div>
      <div id="{cid}-phone"><div id="{cid}-scr" data-layout-allow-overflow>{screen}</div></div>
      {'' if day else '<div class="full" style="background: radial-gradient(ellipse at 50% 40%, transparent 35%, rgba(0,0,0,.6) 85%)"></div>'}
    </div>
""", js, d)

# ------------------------------------------------------------------ kapanış
def b_endcard(cid, d, ep_text, next_text, led_text="03:17"):
    return scene(cid, LED_CSS + f"""
    #{cid}-wood {{ {WOOD} }}
    #{cid}-vig {{ position:absolute; inset:0; background: radial-gradient(ellipse at 50% 42%, transparent 40%, rgba(0,0,0,.55) 100%); }}
    #{cid}-ep {{ position:absolute; left:100px; right:100px; top:1010px; text-align:center; color:#f2e8d8; font-family:Oswald; font-weight:700; font-size:80px; line-height:1; letter-spacing:.03em; }}
    #{cid}-next {{ position:absolute; left:100px; right:100px; top:1130px; text-align:center; color:#d6c3a4; font-family:Oswald; font-weight:500; font-size:58px; line-height:1; }}
""", f"""
    <div id="{cid}-wood" class="full"></div>
    <div id="{cid}-vig"></div>
    <div id="{cid}-cam" class="full">{clock_markup2(cid, 360, led_text)}</div>
    <div id="{cid}-ep" data-var-text="bolum">{ep_text}</div>
    <div id="{cid}-next" data-var-text="sonraki">{next_text}</div>
""", "\n".join(f'      tl.fromTo("#{cid}-d{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.04 }}, {0.05 + i*0.13:.2f});' for i in range(4)) + f"""
      tl.fromTo("#{cid}-colon", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.04 }}, 0.3);
      tl.fromTo("#{cid}-ep", {{ opacity: 0, scale: 1.06 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "power3.out" }}, 0.75);
      tl.fromTo("#{cid}-next", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power1.out" }}, 1.2);
""", d, [{"id": "bolum", "type": "string", "label": "Bölüm adı", "default": ep_text}, {"id": "sonraki", "type": "string", "label": "Sonraki", "default": next_text}])

# ------------------------------------------------------------------ altyazı + parazit katmanı + index
def captions_html(groups, end):
    cap_html, cap_js = [], []
    for i, (text, s0, e0) in enumerate(groups):
        cid = f"cap-{i:02d}"
        cls = "clip cap f" if text.startswith("~") else "clip cap"
        text = text.lstrip("~")
        cap_html.append(f'    <div id="{cid}" class="{cls}" data-start="{s0}" data-duration="{r2(e0 - s0)}"><span id="{cid}-t">{text}</span></div>')
        cap_js.append(f'      tl.fromTo("#{cid}-t", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1, ease: "power2.out" }}, {s0});')
        cap_js.append(f'      tl.to("#{cid}-t", {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, {r2(e0 - 0.1)});')
    return scene("captions", """
    #root { background: transparent; pointer-events: none; }
    .cap { position:absolute; left:120px; width:660px; bottom:692px; text-align:center; }
    .cap span { display:inline; font-family:Oswald; font-weight:700; font-size:62px; line-height:1.12; color:#f6f0e6;
      background: rgba(12,8,6,.62); padding: 4px 18px; -webkit-box-decoration-break: clone; box-decoration-break: clone; border-radius: 10px; }
    .cap.f span { color:#ffd38a; font-style: italic; }
""", "\n".join(cap_html), "\n".join(cap_js), end)

def fit_groups(groups, hard_end):
    """[(metin, başla, bitir)] -> kısa boşlukları doldurur, çakışmayı önler."""
    g = [[t, r2(max(0.1, s - 0.04)), r2(e)] for t, s, e in groups]
    g.sort(key=lambda x: x[1])
    for i in range(len(g) - 1):
        nxt = g[i + 1][1]
        g[i][2] = r2(nxt - 0.02) if nxt - g[i][2] < 0.6 else r2(min(g[i][2] + 0.25, nxt - 0.02))
    g[-1][2] = r2(min(g[-1][2] + 0.25, hard_end))
    return g

def noise_html(bursts, root_dur):
    nb = []
    for t, peak, du in bursts:
        nb.append(f'      tl.set("#noise-cv", {{ opacity: {peak} }}, {r2(t)}); tl.set("#noise-cv", {{ opacity: {peak*0.4:.2f} }}, {r2(t+0.06)});')
        nb.append(f'      tl.set("#noise-cv", {{ opacity: {peak*0.8:.2f} }}, {r2(t+0.11)}); tl.to("#noise-cv", {{ opacity: 0.05, duration: {du}, ease: "power2.out" }}, {r2(t+0.15)});')
    return scene("noise", """
    #root { background: transparent; pointer-events: none; }
    canvas.noise { position:absolute; left:0; top:0; width:1080px; height:1920px; image-rendering: pixelated; opacity:.05; }
""", """
    <canvas id="noise-cv" class="noise" data-owner="noise" width="270" height="480" data-layout-ignore></canvas>
""", NOISE_JS.replace("OWNER", "noise") + '      tl.set("#noise-cv", { opacity: 0.05 }, 0);\n' + "\n".join(nb), root_dur)

def write_episode(proj, title, scenes, groups, audio, root_dur, cap_end, bursts):
    """scenes: [(id, start, dur, html)]  audio: [(id, src, start, dur, vol, lane, media_start)]"""
    os.makedirs(os.path.join(proj, "compositions"), exist_ok=True)
    for sid, s0, du, html in scenes:
        open(os.path.join(proj, "compositions", f"{sid}.html"), "w").write(html)
    open(os.path.join(proj, "compositions", "captions.html"), "w").write(captions_html(groups, cap_end))
    open(os.path.join(proj, "compositions", "noise.html"), "w").write(noise_html(bursts, root_dur))
    hosts = "\n".join(
        f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{s0}" data-duration="{du}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>'
        for sid, s0, du, _ in scenes)
    auds = "\n".join(
        f'      <audio id="{aid}" class="clip" src="{src}" data-start="{s0}"{f" data-media-start={chr(34)}{ms}{chr(34)}" if ms else ""} data-duration="{du}" data-track-index="{lane}" data-volume="{vol}"></audio>'
        for aid, src, s0, du, vol, lane, ms in audio)
    idx = f"""<!doctype html>
<html lang="tr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>{title}</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #120c09; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{root_dur}" data-width="1080" data-height="1920">
{hosts}
      <div id="noise" data-composition-id="noise" data-composition-src="compositions/noise.html" data-start="0" data-duration="{root_dur}" data-track-index="2" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 5"></div>
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{cap_end}" data-track-index="3" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index: 6"></div>
{auds}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
    open(os.path.join(proj, "index.html"), "w").write(idx)
    fdir = os.path.join(proj, "assets", "fonts"); os.makedirs(fdir, exist_ok=True)
    for src_dir in (os.path.join(HERE, "..", "bolum-01", "assets", "fonts"), os.path.join(HERE, "fonts")):
        for f in os.listdir(src_dir):
            shutil.copy(os.path.join(src_dir, f), fdir)

class Voice:
    """Bir ses klibinin kelime zamanlarını filmdeki zamana çevirir."""
    def __init__(self, transcript, start, tempo=1.0, trim=0.0):
        self.w = json.load(open(transcript)); self.start = start; self.tempo = tempo; self.trim = trim
    def t(self, x): return r2(self.start + (x - self.trim) / self.tempo)
    def s(self, i): return self.t(self.w[i]["start"])
    def e(self, i): return self.t(self.w[i]["end"])

# ------------------------------------------------------------------ fotoğraf (baba)
def b_photo(cid, d, caption="Selim, 1984", dark_t=None, gone_t=None):
    js = f'      tl.fromTo("#{cid}-cam", {{ scale: 1.08 }}, {{ scale: 1, duration: {d}, ease: "sine.out", transformOrigin: "50% 40%" }}, 0);\n'
    if dark_t is not None:
        js += f'      tl.to("#{cid}-img", {{ filter: "sepia(.6) brightness(.45)", duration: 1.2, ease: "power1.inOut" }}, {r2(dark_t)});\n'
    if gone_t is not None:
        js += f'      tl.to("#{cid}-man", {{ opacity: 0, duration: 1.0, ease: "power1.inOut" }}, {r2(gone_t)});\n'
    return scene(cid, f"""
    #{cid}-desk {{ {WOOD} filter: brightness(.6); }}
    #{cid}-photo {{ position:absolute; left:180px; top:300px; width:720px; height:740px; background:#efe8d8; box-shadow: 0 30px 50px rgba(0,0,0,.55); transform: rotate(-3deg); }}
    #{cid}-img {{ position:absolute; left:40px; top:40px; width:640px; height:540px; overflow:hidden;
      background: radial-gradient(ellipse at 50% 30%, #c9a679, #7b5a36 75%); filter: sepia(.6); }}
    #{cid}-cap {{ position:absolute; left:0; right:0; top:590px; text-align:center; font-family:Caveat; font-weight:600; font-size:96px; color:#2b2218; }}
""", f"""
    <div id="{cid}-desk" class="full"></div>
    <div id="{cid}-cam" class="full">
      <div id="{cid}-photo"><div id="{cid}-img">
        <svg width="640" height="540" viewBox="0 0 640 620">
          <g id="{cid}-man" fill="#3a2614"><ellipse cx="300" cy="250" rx="80" ry="98"/>
          <path d="M 250 330 L 350 330 L 362 380 C 470 392, 520 450, 540 540 L 560 620 L 40 620 L 60 540 C 80 450, 130 392, 238 380 Z"/></g>
          <g transform="translate(450 420) scale(.22)"><rect x="0" y="0" width="900" height="960" rx="60" fill="#5a3a22"/><rect x="80" y="220" width="740" height="240" rx="20" fill="#e0b060"/></g>
        </svg></div>
        <div id="{cid}-cap">{caption}</div>
      </div>
    </div>
""", js, d)
