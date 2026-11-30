"""03:17 Sezon 2 - ek sahne kurucuları (telefon uygulaması, dükkân, şehir, kule, verici odası, kaset...).
kutuphane.py'deki her şeyi de dışa verir: `from kutuphane2 import *`."""
from kutuphane import *  # noqa
from kutuphane import _g  # noqa

AMBER = "#ffb347"
RED = "#ff3b2b"

# ------------------------------------------------------------------ telefon kabuğu
PHONE_CSS = """
    #{c}-table {{ position:absolute; left:0; right:0; top:1150px; bottom:0; {wood} filter:brightness(.35); }}
    #{c}-phone {{ position:absolute; left:250px; top:300px; width:580px; height:1100px; border-radius:70px; background:#0c0c0d;
      box-shadow: 0 40px 70px rgba(0,0,0,.55), inset 0 0 0 4px #2a2a2c; }}
    #{c}-scr {{ position:absolute; left:26px; top:26px; right:26px; bottom:26px; border-radius:50px; overflow:hidden;
      background: linear-gradient(180deg,#1c2430,#0d1117); }}
    #{c}-scr .t {{ position:absolute; left:0; right:0; text-align:center; font-family:Oswald; color:#e8e2d4; }}
"""
def phone_scene(c, d, screen, css="", js="", ground=None, shake_t=None, push=(1.0, 1.08)):
    g = ground or WALLPAPER_NIGHT
    j = f'      tl.fromTo("#{c}-cam", {{ scale: {push[0]} }}, {{ scale: {push[1]}, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 40%" }}, 0);\n'
    if shake_t is not None:
        for t in (shake_t if isinstance(shake_t, (list, tuple)) else [shake_t]):
            j += f'      tl.to("#{c}-phone", {{ x: 7, duration: 0.04, yoyo: true, repeat: 9, ease: "none" }}, {r2(t)});\n'
    return scene(c, PHONE_CSS.format(c=c, wood=WOOD) + f"    #{c}-g {{ {g} }}\n" + css, f"""
    <div id="{c}-cam" class="full">
      <div id="{c}-g" class="full"></div><div id="{c}-table"></div>
      <div id="{c}-phone"><div id="{c}-scr" data-layout-allow-overflow>{screen}</div></div>
      <div class="full" style="background: radial-gradient(ellipse at 50% 40%, transparent 35%, rgba(0,0,0,.6) 85%)"></div>
    </div>
""", j + js, d)

def b_lock(c, d, time_text="03:17", sub="Salı, 24 Kasım", buzz_t=None, red=True, ground=None):
    scr = (f'<div class="t" style="top:230px;font-weight:500;font-size:190px;line-height:1;color:{RED if red else "#e8e2d4"}">{time_text}</div>'
           f'<div class="t" style="top:470px;font-weight:500;font-size:46px;color:#b9c0c8;letter-spacing:.06em">{sub}</div>')
    return phone_scene(c, d, scr, shake_t=buzz_t, ground=ground)

def wave_bars(c, n=14, top=440, on_t=0.0, d=5.0):
    bars = "".join(f'<div id="{c}-w{i}" style="position:absolute;left:{70 + i*28}px;top:{top}px;width:16px;height:120px;border-radius:8px;background:{AMBER};transform-origin:50% 50%;opacity:.0"></div>' for i in range(n))
    js = ""
    for i in range(n):
        dur = 0.12 + (i * 37 % 7) * 0.03
        js += (f'      tl.set("#{c}-w{i}", {{ opacity: .9 }}, {r2(on_t)});\n'
               f'      tl.fromTo("#{c}-w{i}", {{ scaleY: {0.15 + (i*13 % 5)*0.08:.2f} }}, {{ scaleY: {0.55 + (i*7 % 5)*0.1:.2f}, duration: {dur:.2f}, ease: "sine.inOut", yoyo: true, repeat: {max(0, int(max(0.1, d - on_t) / dur) - 1)} }}, {r2(on_t)});\n')
    return bars, js

def b_app(c, d, on_t=None, name=None, name_t=None, zoom=False):
    """Radyo uygulaması: on_t'de ekran açılır, 103.17 ve dalga; name_t'de 'ŞİMDİ OKUNUYOR' + isim yazılır."""
    bars, bjs = wave_bars(c, on_t=(on_t or 0.0), d=d)
    nh, nn = typed(f"{c}-n", name or "")
    scr = (f'<div id="{c}-ui" class="full">'
           f'<div class="t" style="top:100px;font-weight:500;font-size:44px;color:#b9c0c8;letter-spacing:.1em">RADYO</div>'
           f'<div class="t" style="top:170px;font-weight:700;font-size:170px;line-height:1;color:{AMBER}">103.17</div>'
           f'<div class="t" style="top:350px;font-weight:500;font-size:46px;color:#b9c0c8">FM</div>{bars}'
           + (f'<div id="{c}-now" class="t" style="top:600px;font-weight:500;font-size:40px;color:#b9c0c8;letter-spacing:.08em;opacity:0">ŞİMDİ OKUNUYOR</div>'
              f'<div class="t" style="top:655px;font-family:\'Courier Prime\';font-weight:700;font-size:62px;color:#f3ece0">{nh}</div>' if name else "")
           + '</div>')
    js = bjs
    if on_t is not None:
        js += f'      tl.set("#{c}-ui", {{ opacity: 0 }}, 0); tl.set("#{c}-ui", {{ opacity: .4 }}, {r2(on_t)}); tl.set("#{c}-ui", {{ opacity: .1 }}, {r2(on_t+.08)}); tl.to("#{c}-ui", {{ opacity: 1, duration: .3 }}, {r2(on_t+.16)});\n'
    if name:
        js += f'      tl.set("#{c}-now", {{ opacity: 1 }}, {r2(name_t - 0.3)});\n' + type_js(f"{c}-n", nn, name_t, 0.11)
    css = f"    #{c}-scr .tl {{ display:inline-block; }} #{c}-scr .sp {{ display:inline-block; width:.6em; }}\n"
    return phone_scene(c, d, scr, css=css, js=js, shake_t=on_t, push=(1.0, 1.22) if zoom else (1.0, 1.08))

ICON_COLORS = ["#4a6b8a", "#6b8a4a", "#8a4a6b", "#8a7a4a", "#4a8a84", "#6a5a8a", "#8a5a4a", "#5a6a6a"]
def b_delete(c, d, del_t, off_t, on_t):
    icons = ""
    for k in range(16):
        x = 60 + (k % 4) * 120; y = 160 + (k // 4) * 150
        if k == 5:
            icons += (f'<div id="{c}-app" style="position:absolute;left:{x}px;top:{y}px;width:92px;height:92px;border-radius:22px;background:{AMBER};'
                      f'font-family:Oswald;font-weight:700;font-size:30px;line-height:92px;text-align:center;color:#2a1608">103</div>')
        else:
            icons += f'<div style="position:absolute;left:{x}px;top:{y}px;width:92px;height:92px;border-radius:22px;background:{ICON_COLORS[k % 8]};opacity:.8"></div>'
    scr = f'<div id="{c}-home" class="full">{icons}</div><div id="{c}-off" class="full" style="background:#000;opacity:0"></div>'
    js = (f'      tl.fromTo("#{c}-app", {{ rotation: -6 }}, {{ rotation: 6, duration: .08, yoyo: true, repeat: {max(1, int((del_t - 0.2) / .08))}, ease: "none" }}, 0.2);\n'
          f'      tl.to("#{c}-app", {{ scale: 0, opacity: 0, duration: .25, ease: "power3.in" }}, {r2(del_t)});\n'
          f'      tl.set("#{c}-off", {{ opacity: 1 }}, {r2(off_t)}); tl.set("#{c}-off", {{ opacity: 0 }}, {r2(on_t)});\n'
          f'      tl.set("#{c}-app", {{ scale: 1, opacity: 1, rotation: 0 }}, {r2(on_t)});\n')
    return phone_scene(c, d, scr, js=js)

def b_message(c, d, slide_t, lines, line_times, sender="Bilinmeyen numara"):
    body = "".join(f'<div id="{c}-m{i}" style="font-family:Oswald;font-weight:500;font-size:44px;line-height:1.25;color:#1c1f24;opacity:0">{ln}</div>' for i, ln in enumerate(lines))
    scr = (f'<div class="t" style="top:120px;font-weight:500;font-size:130px;line-height:1;color:#e8e2d4">03:19</div>'
           f'<div id="{c}-card" style="position:absolute;left:24px;right:24px;top:330px;border-radius:30px;background:#e9e6df;padding:30px 30px 34px;box-shadow:0 20px 40px rgba(0,0,0,.4)">'
           f'<div style="font-family:Oswald;font-weight:700;font-size:36px;color:#5a5f66;letter-spacing:.04em;margin-bottom:12px">{sender}</div>{body}</div>')
    js = f'      tl.fromTo("#{c}-card", {{ y: -520, opacity: 0 }}, {{ y: 0, opacity: 1, duration: .45, ease: "power3.out" }}, {r2(slide_t)});\n'
    js += "".join(f'      tl.to("#{c}-m{i}", {{ opacity: 1, duration: .15 }}, {r2(t)});\n' for i, t in enumerate(line_times))
    return phone_scene(c, d, scr, js=js, shake_t=slide_t)

def b_applist(c, d, rows, row_times, marks=None, push=(1.0, 1.05)):
    """rows: [(isim, durum)]  marks: {satır: (an, renk)}"""
    html = "".join(f'<div id="{c}-r{i}" style="position:absolute;left:30px;right:30px;top:{200 + i*78}px;height:70px;border-bottom:2px solid rgba(255,255,255,.08);'
                   f'font-family:\'Courier Prime\';font-weight:700;font-size:36px;line-height:70px;color:#e8e2d4;white-space:nowrap">'
                   f'<span style="color:#7c858f">{i+1}.</span> {n}<span id="{c}-s{i}" style="float:right;font-family:Oswald;font-weight:700;font-size:34px;color:{RED}">{s}</span></div>'
                   for i, (n, s) in enumerate(rows))
    scr = (f'<div class="t" style="top:100px;font-weight:700;font-size:50px;color:{AMBER};letter-spacing:.06em">LİSTE · 103.17</div>{html}')
    js = "".join(f'      tl.fromTo("#{c}-r{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: .1 }}, {r2(t)});\n' for i, t in enumerate(row_times) if t is not None)
    for i, (t, col) in (marks or {}).items():
        js += f'      tl.to("#{c}-r{i}", {{ color: "{col}", backgroundColor: "rgba(255,179,71,.10)", duration: .25 }}, {r2(t)});\n'
    return phone_scene(c, d, scr, js=js, push=push)

def b_appinfo(c, d, sign_t):
    rows = [("Uygulama", "Radyo"), ("Sürüm", "—"), ("Geliştirici", "—"), ("Mağaza", "Bulunamadı"), ("İmza", "S. A.")]
    html = "".join(f'<div id="{c}-r{i}" style="position:absolute;left:36px;right:36px;top:{250 + i*104}px;height:84px;border-bottom:2px solid rgba(255,255,255,.08);'
                   f'font-family:Oswald;font-weight:500;font-size:40px;line-height:84px;color:#9aa3ad">{a}<span style="float:right;color:{AMBER if a == "İmza" else "#e8e2d4"};font-weight:700">{b}</span></div>'
                   for i, (a, b) in enumerate(rows))
    scr = f'<div class="t" style="top:130px;font-weight:700;font-size:56px;color:#e8e2d4">Uygulama bilgisi</div>{html}'
    js = f'      tl.fromTo("#{c}-r4", {{ opacity: 0 }}, {{ opacity: 1, duration: .2 }}, {r2(sign_t)});\n'
    js += f'      tl.fromTo("#{c}-r4", {{ scale: 1.15 }}, {{ scale: 1, duration: .35, ease: "power3.out" }}, {r2(sign_t)});\n'
    return phone_scene(c, d, scr, js=js, push=(1.0, 1.15))

# ------------------------------------------------------------------ hastane koridoru
def b_corridor(c, d):
    lights = "".join(f'<rect x="{540 - w/2}" y="{y}" width="{w}" height="{h}" fill="rgba(235,245,240,.85)"/>' for y, w, h in [(180, 520, 40), (420, 300, 24), (560, 180, 14), (640, 110, 9), (690, 70, 6)])
    doors = "".join(f'<polygon points="{p}" fill="#2c3a38"/>' for p in ["40,520 200,600 200,1250 40,1500", "1040,520 880,600 880,1250 1040,1500", "300,700 360,725 360,1000 300,1030", "780,700 720,725 720,1000 780,1030"])
    return scene(c, f"""
    #{c}-g {{ background:#0f1615; }}
""", f"""
    <div id="{c}-cam" class="full">
      <div id="{c}-g" class="full"></div>
      <svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">
        <polygon points="0,0 1080,0 640,720 440,720" fill="#3b4a47"/>
        <polygon points="0,0 440,720 440,900 0,1920" fill="#4e6662"/>
        <polygon points="1080,0 640,720 640,900 1080,1920" fill="#46605b"/>
        <polygon points="440,900 640,900 1080,1920 0,1920" fill="#5d6e69"/>
        <rect x="440" y="720" width="200" height="180" fill="#18201f"/>
        {lights}{doors}
        <polygon points="440,900 640,900 760,1200 320,1200" fill="rgba(235,245,240,.08)"/>
      </svg>
      <div class="full" style="background: radial-gradient(ellipse at 50% 38%, transparent 30%, rgba(0,0,0,.55) 90%)"></div>
    </div>
""", f'      tl.fromTo("#{c}-cam", {{ scale: 1 }}, {{ scale: 1.25, duration: {d}, ease: "sine.in", transformOrigin: "50% 42%" }}, 0);\n', d)

# ------------------------------------------------------------------ gazete kupürü / kayıp ilanı
def b_clipping(c, d, head, sub, photo=True, stamp=None, stamp_t=None, push=(1.0, 1.1)):
    ph = (f'<svg width="440" height="380" viewBox="0 0 640 620" style="position:absolute;left:150px;top:250px;background:#bdb4a2">'
          f'<g fill="#3a352d"><ellipse cx="320" cy="250" rx="80" ry="98"/><path d="M 270 330 L 370 330 L 382 380 C 490 392, 540 450, 560 540 L 580 620 L 60 620 L 80 540 C 100 450, 150 392, 258 380 Z"/></g></svg>') if photo else ""
    st = (f'<div id="{c}-stamp" style="position:absolute;left:140px;top:420px;padding:6px 30px;border:10px solid {RED};color:{RED};font-family:Oswald;font-weight:700;'
          f'font-size:120px;line-height:1.1;transform:rotate(-10deg);opacity:0;mix-blend-mode:multiply">{stamp}</div>') if stamp else ""
    js = f'      tl.fromTo("#{c}-cam", {{ scale: {push[0]} }}, {{ scale: {push[1]}, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 40%" }}, 0);\n'
    if stamp:
        js += f'      tl.fromTo("#{c}-stamp", {{ opacity: 0, scale: 1.8 }}, {{ opacity: .9, scale: 1, duration: .14, ease: "power3.in" }}, {r2(stamp_t)});\n'
    return scene(c, f"""
    #{c}-desk {{ {WOOD} filter: brightness(.6); }}
    #{c}-paper {{ position:absolute; left:120px; top:320px; width:740px; height:740px; background:#e4ddcb; box-shadow:0 30px 50px rgba(0,0,0,.55); transform: rotate(-2deg);
      background-image: repeating-linear-gradient(180deg, transparent 0 46px, rgba(0,0,0,.04) 46px 48px); }}
    #{c}-h {{ position:absolute; left:40px; right:40px; top:30px; font-family:Oswald; font-weight:700; font-size:66px; line-height:1.05; color:#1d1a17; }}
    #{c}-s {{ position:absolute; left:40px; right:40px; top:650px; font-family:'Courier Prime'; font-weight:700; font-size:32px; color:#3a352d; }}
""", f"""
    <div id="{c}-desk" class="full"></div>
    <div id="{c}-cam" class="full"><div id="{c}-paper"><div id="{c}-h">{head}</div>{ph}{st}<div id="{c}-s">{sub}</div></div></div>
""", js, d)

# ------------------------------------------------------------------ dükkân önü / içi
def b_storefront(c, d):
    return scene(c, f"""
    #{c}-wall {{ {PLASTER('#2e2a25', '#1b1916')} }}
    #{c}-shut {{ position:absolute; left:120px; top:640px; width:840px; height:820px; background: repeating-linear-gradient(180deg, #7b7f82 0 22px, #5d6164 22px 26px, #8a8e91 26px 28px); box-shadow: 0 0 0 16px #2a2724; }}
    #{c}-sign {{ position:absolute; left:120px; top:440px; width:840px; height:150px; background:#2f4a46; box-shadow: 0 0 0 10px #1b2a28;
      font-family:Oswald; font-weight:700; font-size:96px; line-height:150px; text-align:center; color:#e6d9b8; letter-spacing:.08em; }}
    #{c}-lamp {{ position:absolute; left:-200px; top:-100px; width:1000px; height:1500px; background: radial-gradient(ellipse 420px 900px at 50% 0%, rgba(255,214,150,.22), transparent 75%); }}
    #{c}-street {{ position:absolute; left:0; right:0; top:1460px; bottom:0; background: linear-gradient(180deg,#1d1b19,#0d0c0b); }}
""", f"""
    <div id="{c}-cam" class="full">
      <div id="{c}-wall" class="full"></div><div id="{c}-sign" data-var-text="tabela">RADYO TAMİR</div><div id="{c}-shut"></div><div id="{c}-street"></div><div id="{c}-lamp"></div>
      <div class="full" style="background: radial-gradient(ellipse at 50% 45%, transparent 35%, rgba(0,0,0,.6) 90%)"></div>
    </div>
""", f'      tl.fromTo("#{c}-cam", {{ scale: 1 }}, {{ scale: 1.1, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 40%" }}, 0);\n', d, [{"id": "tabela", "type": "string", "label": "Tabela", "default": "RADYO TAMİR"}])

def mini_radio(x, y, s=0.2, lit=False):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:900px;height:960px;transform:scale({s});transform-origin:0 0;'
            f'border-radius:420px 420px 40px 40px/300px 300px 40px 40px;{WOOD}">'
            f'<div style="position:absolute;left:80px;top:220px;width:740px;height:240px;border-radius:20px;background:{"#e9a84a" if lit else "#2b1d12"}"></div>'
            f'<div style="position:absolute;left:150px;top:510px;width:600px;height:300px;border-radius:22px;background:#6b4f34"></div></div>')

def b_shelves(c, d, man=False, lit_t=None):
    radios = ""
    for row, y in enumerate([300, 620, 940]):
        for k in range(5):
            radios += mini_radio(40 + k * 205, y + 40, 0.2)
    shelf = "".join(f'<div style="position:absolute;left:0;right:0;top:{y + 232}px;height:26px;background:linear-gradient(180deg,#5a3c24,#3a2616)"></div>' for y in [300, 620, 940])
    man_svg = (f'<svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">'
               f'<g fill="#0b0a09"><ellipse cx="540" cy="1170" rx="62" ry="76"/><path d="M 500 1230 L 580 1230 L 590 1270 C 690 1280, 740 1330, 752 1400 L 760 1460 L 320 1460 L 328 1400 C 340 1330, 390 1280, 490 1270 Z"/></g></svg>') if man else ""
    counter = '<div style="position:absolute;left:0;right:0;top:1400px;height:520px;background:linear-gradient(180deg,#4a3020,#24170e);box-shadow:0 -10px 30px rgba(0,0,0,.5)"></div>'
    lamp = f'<div id="{c}-lamp" class="full" style="background: radial-gradient(ellipse 500px 420px at 50% 62%, rgba(255,214,150,.30), transparent 75%)"></div>'
    js = f'      tl.fromTo("#{c}-cam", {{ scale: 1.12, y: -40 }}, {{ scale: 1.0, y: 0, duration: {d}, ease: "sine.out", transformOrigin: "50% 50%" }}, 0);\n'
    if lit_t is not None:
        js += f'      tl.fromTo("#{c}-lamp", {{ opacity: 0 }}, {{ opacity: 1, duration: .4 }}, {r2(lit_t)});\n'
    return scene(c, f"    #{c}-wall {{ {PLASTER('#2a2621', '#151310')} }}\n", f"""
    <div id="{c}-cam" class="full">
      <div id="{c}-wall" class="full"></div>{radios}{shelf}{lamp}{man_svg}{counter}
      <div class="full" style="background: radial-gradient(ellipse at 50% 55%, transparent 30%, rgba(0,0,0,.6) 90%)"></div>
    </div>
""", js, d)

# ------------------------------------------------------------------ şehir (pencereler)
def b_city(c, d, flicker_t=None, phones=False, push=(1.0, 1.08)):
    import random
    rnd = random.Random(1990)
    bl, wins = "", []
    x = 0
    while x < 1080:
        w = rnd.randint(110, 200); h = rnd.randint(500, 1100); top = 1500 - h
        bl += f'<rect x="{x}" y="{top}" width="{w-6}" height="{h}" fill="#0e1116"/>'
        for wy in range(top + 40, 1460, 70):
            for wx in range(x + 18, x + w - 30, 44):
                if rnd.random() < 0.45:
                    wins.append((wx, wy))
        x += w
    lit = "".join(f'<rect class="{c}-win" x="{wx}" y="{wy}" width="22" height="32" fill="{AMBER if (i % 5 or not phones) else "#9fd0ff"}" opacity=".85"/>' for i, (wx, wy) in enumerate(wins))
    js = f'      tl.fromTo("#{c}-cam", {{ scale: {push[0]} }}, {{ scale: {push[1]}, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 60%" }}, 0);\n'
    if flicker_t is not None:
        for k, (o, dt) in enumerate([(0.1, 0), (1, .08), (0.05, .2), (0.8, .3), (0.0, .45), (0.9, .9)]):
            js += f'      tl.set(".{c}-win", {{ opacity: {o} }}, {r2(flicker_t + dt)});\n'
    return scene(c, f"    #{c}-sky {{ background: linear-gradient(180deg,#05070b 0%,#0d1420 55%,#1b2230 80%); }}\n", f"""
    <div id="{c}-cam" class="full">
      <div id="{c}-sky" class="full"></div>
      {dust_svg(77, n=70, y0=40, y1=700, alpha=(.25, .4, .6))}
      <svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">{bl}{lit}
        <rect x="0" y="1500" width="1080" height="420" fill="#07090c"/></svg>
    </div>
""", js, d)

# ------------------------------------------------------------------ radyo kulesi
def b_tower(c, d, climb=True):
    lat = ""
    for i in range(12):
        y0 = 1700 - i * 120; y1 = y0 - 120
        w0 = 260 - i * 18; w1 = 260 - (i + 1) * 18
        lat += (f'<line x1="{540-w0}" y1="{y0}" x2="{540-w1}" y2="{y1}"/><line x1="{540+w0}" y1="{y0}" x2="{540+w1}" y2="{y1}"/>'
                f'<line x1="{540-w0}" y1="{y0}" x2="{540+w1}" y2="{y1}"/><line x1="{540+w0}" y1="{y0}" x2="{540-w1}" y2="{y1}"/>'
                f'<line x1="{540-w1}" y1="{y1}" x2="{540+w1}" y2="{y1}"/>')
    js = (f'      tl.fromTo("#{c}-cam", {{ y: {-500 if climb else 0} }}, {{ y: {300 if climb else 0}, duration: {d}, ease: "sine.inOut" }}, 0);\n'
          f'      tl.fromTo("#{c}-beacon", {{ opacity: 1 }}, {{ opacity: .15, duration: .5, yoyo: true, repeat: {max(0, int(d / .5) - 1)}, ease: "steps(1)" }}, 0);\n')
    return scene(c, f"    #{c}-sky {{ background: linear-gradient(180deg,#04060a 0%,#0b1220 60%,#1a2232 100%); }}\n", f"""
    <div id="{c}-sky" class="full"></div>
    <div id="{c}-cam" class="full" data-layout-allow-overflow>
      {dust_svg(1985, n=90, y0=-400, y1=1200, alpha=(.25, .45, .7))}
      <svg class="full" width="1080" height="2400" viewBox="0 -480 1080 2400" style="position:absolute;left:0;top:-480px">
        <g stroke="#1d232c" stroke-width="9" fill="none">{lat}</g>
        <line x1="540" y1="260" x2="540" y2="60" stroke="#1d232c" stroke-width="12"/>
        <circle id="{c}-beacon" cx="540" cy="52" r="16" fill="#ff3b2b"/>
        <rect x="0" y="1700" width="1080" height="400" fill="#05070a"/>
        <rect x="420" y="1560" width="240" height="140" fill="#11151b"/><rect x="510" y="1610" width="60" height="90" fill="#e7b25a" opacity=".55"/>
      </svg>
    </div>
""", js, d)

# ------------------------------------------------------------------ verici odası
def b_console(c, d, man="back", turn_t=None, mic_on=True, mic_on_t=None, fade_t=None, calendar=False, cal_zoom=False, push=(1.0, 1.08)):
    meters = "".join(f'<div style="position:absolute;left:{140 + k*230}px;top:1010px;width:180px;height:120px;border-radius:10px;background:#e9dcc0;box-shadow:inset 0 0 0 6px #2a2a2a;overflow:hidden">'
                     f'<div id="{c}-m{k}" style="position:absolute;left:88px;top:20px;width:4px;height:96px;background:#1a1a1a;transform-origin:50% 100%"></div></div>' for k in range(4))
    knobs = "".join(f'<div style="position:absolute;left:{150 + k*110}px;top:1200px;width:70px;height:70px;border-radius:50%;background:radial-gradient(circle,#2b2b2b 0 35%,#121212 36%)"></div>' for k in range(8))
    back = (f'<g id="{c}-back"><ellipse cx="540" cy="780" rx="74" ry="90"/><path d="M 500 850 L 580 850 L 590 900 C 690 910, 740 960, 752 1040 L 760 1110 L 320 1110 L 328 1040 C 340 960, 390 910, 490 900 Z"/></g>')
    front = (f'<g id="{c}-front" opacity="0"><ellipse cx="540" cy="780" rx="74" ry="90"/><ellipse cx="540" cy="790" rx="50" ry="62" fill="#3b3128" opacity=".9"/>'
             f'<path d="M 500 850 L 580 850 L 590 900 C 690 910, 740 960, 752 1040 L 760 1110 L 320 1110 L 328 1040 C 340 960, 390 910, 490 900 Z"/></g>')
    fig = f'<svg id="{c}-man" class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0"><g fill="#0b0a09" transform="translate(0 -150)">{back if man else ""}{front if man else ""}</g></svg>' if man else ""
    cal = (f'<div style="position:absolute;left:640px;top:460px;width:230px;height:300px;background:#e6dfcf;box-shadow:0 12px 20px rgba(0,0,0,.5)">'
           f'<div style="height:64px;background:#7d2a1f;color:#efe6d6;font-family:Oswald;font-weight:700;font-size:40px;line-height:64px;text-align:center">KASIM</div>'
           f'<div style="text-align:center;font-family:Oswald;font-weight:700;font-size:150px;line-height:170px;color:#1d1a17">24</div>'
           f'<div style="text-align:center;font-family:Oswald;font-weight:500;font-size:44px;color:#1d1a17">1985</div></div>') if calendar else ""
    mic = (f'<svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">'
           f'<rect x="530" y="880" width="20" height="160" fill="#2a2a2a"/><rect x="470" y="1030" width="140" height="22" rx="10" fill="#1a1a1a"/>'
           f'<rect x="488" y="760" width="104" height="150" rx="52" fill="#3a3a3c"/><rect x="498" y="770" width="84" height="130" rx="42" fill="none" stroke="#6a6a6c" stroke-width="4" stroke-dasharray="6 6"/></svg>'
           f'<div id="{c}-air" style="position:absolute;left:380px;top:330px;width:320px;height:96px;border-radius:12px;background:#3a1210;'
           f'font-family:Oswald;font-weight:700;font-size:56px;line-height:96px;text-align:center;color:#6a2a24;letter-spacing:.08em">YAYINDA</div>')
    js = f'      tl.fromTo("#{c}-cam", {{ scale: {push[0]} }}, {{ scale: {push[1]}, duration: {d}, ease: "sine.inOut", transformOrigin: "{"70% 30%" if cal_zoom else "50% 45%"}" }}, 0);\n'
    for k in range(4):
        js += f'      tl.fromTo("#{c}-m{k}", {{ rotation: -30 }}, {{ rotation: {10 + k*6}, duration: {0.18 + k*0.05:.2f}, yoyo: true, repeat: {max(0, int(d / (0.18 + k*0.05)) - 1)}, ease: "sine.inOut" }}, 0);\n'
    air_on = "background:#c4231b;color:#fff1e6" if True else ""
    if mic_on and mic_on_t is None:
        js += f'      tl.set("#{c}-air", {{ backgroundColor: "#c4231b", color: "#fff1e6" }}, 0);\n'
    elif mic_on_t is not None:
        js += f'      tl.set("#{c}-air", {{ backgroundColor: "#c4231b", color: "#fff1e6" }}, {r2(mic_on_t)});\n'
    if man and turn_t is not None:
        js += f'      tl.set("#{c}-back", {{ opacity: 0 }}, {r2(turn_t)}); tl.set("#{c}-front", {{ opacity: 1 }}, {r2(turn_t)});\n'
    if man and fade_t is not None:
        js += f'      tl.to("#{c}-man", {{ opacity: 0, filter: "blur(14px)", duration: 1.6, ease: "power1.in" }}, {r2(fade_t)});\n'
    return scene(c, f"""
    #{c}-wall {{ {PLASTER('#2a2d2b', '#191b1a')} }}
    #{c}-desk {{ position:absolute; left:0; right:0; top:1110px; bottom:0; background: linear-gradient(180deg,#5b5f62,#2b2e30); box-shadow: 0 -8px 20px rgba(0,0,0,.5); }}
    #{c}-panel {{ position:absolute; left:100px; right:100px; top:980px; height:180px; background:#3a3d40; border-radius:10px; }}
""", f"""
    <div id="{c}-cam" class="full">
      <div id="{c}-wall" class="full"></div>{cal}
      <div id="{c}-panel"></div>{meters}
      <div id="{c}-desk"></div>{knobs}{fig}{mic}
      <div class="full" style="background: radial-gradient(ellipse at 50% 45%, transparent 35%, rgba(0,0,0,.6) 90%)"></div>
    </div>
""", js, d)

# ------------------------------------------------------------------ kaset
def b_cassette(c, d, label="", label_t=None, spin_t=None, push=(1.0, 1.12)):
    js = f'      tl.fromTo("#{c}-cam", {{ scale: {push[0]} }}, {{ scale: {push[1]}, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 45%" }}, 0);\n'
    if label_t is not None:
        js += f'      tl.fromTo("#{c}-lab", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 1.2, ease: "none" }}, {r2(label_t)});\n'
    if spin_t is not None:
        reps = max(0, int((d - spin_t) / 1.2))
        js += (f'      tl.fromTo("#{c}-a", {{ rotation: 0 }}, {{ rotation: 360, duration: 1.2, ease: "none", repeat: {reps}, svgOrigin: "380 830" }}, {r2(spin_t)});\n'
               f'      tl.fromTo("#{c}-b", {{ rotation: 0 }}, {{ rotation: 360, duration: 1.2, ease: "none", repeat: {reps}, svgOrigin: "700 830" }}, {r2(spin_t)});\n')
    reel = lambda rid, cx: (f'<g id="{c}-{rid}"><circle cx="{cx}" cy="830" r="70" fill="#e8e2d4"/><circle cx="{cx}" cy="830" r="26" fill="#2a2a2a"/>'
                            + "".join(f'<rect x="{cx-5}" y="{830-60}" width="10" height="30" fill="#2a2a2a" transform="rotate({a} {cx} 830)"/>' for a in (0, 60, 120, 180, 240, 300)) + '</g>')
    return scene(c, f"    #{c}-desk {{ {WOOD} filter: brightness(.55); }}\n", f"""
    <div id="{c}-desk" class="full"></div>
    <div id="{c}-cam" class="full">
      <svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">
        <rect x="140" y="560" width="800" height="520" rx="34" fill="#1d1d1f"/>
        <rect x="200" y="610" width="680" height="150" rx="12" fill="#e6dcc3"/>
        <rect x="290" y="760" width="500" height="140" rx="60" fill="#0d0d0e"/>
        {reel('a', 380)}{reel('b', 700)}
        <rect x="300" y="960" width="480" height="80" rx="10" fill="#2a2a2c"/>
      </svg>
      <div id="{c}-lab" style="position:absolute;left:210px;top:615px;width:660px;height:140px;text-align:center;font-family:Caveat;font-weight:600;font-size:92px;line-height:140px;color:#1f2a44">{label}</div>
    </div>
""", js, d)
