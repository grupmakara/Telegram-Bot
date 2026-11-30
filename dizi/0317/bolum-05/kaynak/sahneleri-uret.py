#!/usr/bin/env python3
"""03:17 - Bölüm 5 (Son Frekans, sezon finali). Kullanım (proje klasöründen): python3 kaynak/sahneleri-uret.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PROJ, "..", "ortak"))
from kutuphane import *  # noqa
import ses
os.chdir(PROJ)

TEMPO = 1.12
nd = ses.narration("kaynak/anlatim-ham.wav", "assets/audio/anlatim.wav", tempo=TEMPO)
N = Voice("kaynak/anlatim-transcript.json", 0, TEMPO)
END = r2(N.e(109) + 0.6)
ROOT = r2(END + 3.8)
ses.music("../ortak/muzik-tema.mp3", "assets/audio/muzik.mp3", ROOT, END)

B = [0, N.s(3), N.s(7), N.s(21), N.s(27), N.s(30), N.s(38), N.s(47), N.s(51), N.s(56), N.s(66), N.s(70), N.s(79), N.s(89), N.s(96), N.s(105), END, ROOT]
NAMES = [f"s{i:02d}" for i in range(1, len(B))]
SC = {n: (r2(B[i]), r2(B[i+1] - B[i])) for i, n in enumerate(NAMES)}
L = lambda n, t: r2(t - SC[n][0])
out = []
def add(n, html): out.append((n, SC[n][0], SC[n][1], html))

add("s01", b_clock("s01", SC["s01"][1], hook="SON FREKANS"))
add("s02", b_dial("s02", SC["s02"][1], f_from=99.0, f_to=103.17, move=(0.0, 1.6), tremble=4))

n, d = "s03", SC["s03"][1]
t1 = L(n, N.s(14))
add(n, scene(n, f"""
    #{n}-lid {{ {WOOD} filter: brightness(.7); }}
    #{n}-note {{ position:absolute; left:150px; top:340px; width:780px; height:700px; background:#ece3cc; box-shadow: 0 20px 36px rgba(0,0,0,.5); transform: rotate(-2deg); }}
    #{n}-a {{ position:absolute; left:50px; right:50px; top:70px; text-align:center; font-family:Caveat; font-weight:600; font-size:96px; line-height:1.15; color:#1f2a44; }}
    #{n}-ghost {{ position:absolute; right:40px; bottom:30px; font-family:Caveat; font-weight:600; font-size:64px; color:rgba(31,42,68,.18); transform: scaleX(-1); }}
""", f"""
    <div id="{n}-lid" class="full"></div>
    <div id="{n}-cam" class="full"><div id="{n}-note"><div id="{n}-ghost" data-layout-ignore>103.17</div>
      <div id="{n}-a" data-var-text="kural">İki radyo aynı frekansta çalarsa, kapı kapanır.</div></div></div>
""", f"""
      tl.fromTo("#{n}-note", {{ rotationY: 180 }}, {{ rotationY: 0, duration: 0.8, ease: "power3.out", transformPerspective: 1600 }}, 0.1);
      tl.fromTo("#{n}-a", {{ clipPath: "inset(0 0 100% 0)" }}, {{ clipPath: "inset(0 0 0% 0)", duration: 2.8, ease: "none" }}, {t1});
      tl.fromTo("#{n}-cam", {{ scale: 1 }}, {{ scale: 1.08, duration: {d}, ease: "sine.inOut", transformOrigin: "50% 40%" }}, 0);
""", d, [{"id": "kural", "type": "string", "label": "Not", "default": "İki radyo aynı frekansta çalarsa, kapı kapanır."}]))

add("s04", b_clock("s04", SC["s04"][1], text="03:16", push=(1.04, 1.14)))
add("s05", b_door("s05", SC["s05"][1], open_t=0.2, night=True))
add("s06", b_people("s06", SC["s06"][1], light=0.25))
n, d = "s07", SC["s07"][1]
add(n, b_two_radios(n, d, tune_t=L(n, N.s(45))))
add("s08", b_clock("s08", SC["s08"][1], text="03:17", push=(1.0, 1.12)))
n, d = "s09", SC["s09"][1]
add(n, b_dial(n, d, f_from=103.17, f_to=103.17, tremble=8, text="KEREM AY", text_size=118, text_top=860, red_from=0,
              text_times=[L(n, N.s(53)) + i * 0.24 for i in range(7)]))
n, d = "s10", SC["s10"][1]
add(n, b_two_radios(n, d, lit=True, chaos=0.4))
n, d = "s11", SC["s11"][1]
ex = [L(n, N.s(67)) + i * 0.34 for i in range(4)]
add(n, b_tubes(n, d, mood="dark", explode=ex, push=(1.05, 1.0)))
n, d = "s12", SC["s12"][1]
add(n, b_wallclock(n, d, hm=(3, 17), jump=L(n, N.s(77)), night=True, push=(1.0, 1.2)))
n, d = "s13", SC["s13"][1]
add(n, b_people(n, d, turn_t=L(n, N.s(81)), light=0.3, push=(1.0, 1.15)))

n, d = "s14", SC["s14"][1]
add(n, scene(n, f"""
    #{n}-sky {{ background: linear-gradient(180deg, #8c9aa3 0%, #c7b49a 55%, #e0c39d 70%); }}
    #{n}-sea {{ position:absolute; left:0; right:0; top:900px; bottom:0;
      background: repeating-linear-gradient(180deg, rgba(255,255,255,.06) 0 3px, transparent 3px 26px), linear-gradient(180deg,#4a636b,#22343b); }}
    #{n}-clip {{ position:absolute; left:0; right:0; top:0; height:930px; overflow:hidden; }}
    #{n}-radio {{ position:absolute; left:440px; top:700px; width:200px; height:210px; border-radius: 90px 90px 12px 12px / 70px 70px 12px 12px; {WOOD} }}
    #{n}-radio i {{ position:absolute; left:20px; right:20px; top:50px; height:50px; border-radius:6px; background:#2b1d12; }}
    .ring {{ position:absolute; left:340px; top:900px; width:400px; height:60px; border-radius:50%; border:4px solid rgba(240,235,225,.55); opacity:0; }}
""", f"""
    <div id="{n}-sky" class="full"></div>
    <div id="{n}-sea"></div>
    <div id="{n}-clip"><div id="{n}-radio"><i></i></div></div>
    <div id="{n}-r1" class="ring"></div><div id="{n}-r2" class="ring"></div>
""", f"""
      tl.fromTo("#{n}-radio", {{ y: -620, rotation: -30 }}, {{ y: 0, rotation: 12, duration: 0.9, ease: "power2.in" }}, 0.3);
      tl.to("#{n}-radio", {{ y: 260, rotation: 20, duration: 1.6, ease: "power1.out" }}, 1.2);
      tl.fromTo("#{n}-r1", {{ opacity: .9, scale: .3 }}, {{ opacity: 0, scale: 1.6, duration: 2.2, ease: "power1.out" }}, 1.2);
      tl.fromTo("#{n}-r2", {{ opacity: .7, scale: .2 }}, {{ opacity: 0, scale: 1.3, duration: 2.2, ease: "power1.out" }}, 1.6);
      tl.fromTo("#{n}-sea", {{ y: 0 }}, {{ y: 6, duration: 1.4, ease: "sine.inOut", yoyo: true, repeat: {max(0, int(d / 1.4) - 1)} }}, 0);
""", d))

n, d = "s15", SC["s15"][1]
add(n, b_phone(n, d, mode="app", t_switch=L(n, N.s(104)), day=False))
n, d = "s16", SC["s16"][1]
add(n, b_phone(n, d, mode="name", t_switch=L(n, N.s(108)), day=False))
add("s17", b_endcard("s17", SC["s17"][1], "SEZON 1 FİNALİ", "Sezon 2 çok yakında", led_text="03:18"))

G = [("Kaçmak işe yaramazdı.", 0, 2), ("Frekans her radyoda vardı.", 3, 6), ("Babamın notunun arkasında", 7, 9), ("bir cümle daha buldum:", 10, 13),
     ("İki radyo aynı frekansta çalarsa,", 14, 18), ("kapı kapanır.", 19, 20), ("Saat üçü on altıda,", 21, 23), ("iki radyoyla Daire 7'ye girdim.", 24, 29),
     ("Altı kişi oradaydı.", 30, 32), ("Duvara dönük, kıpırdamadan oturuyorlardı.", 33, 36), ("Dinliyorlardı.", 37, 37),
     ("İki radyoyu yan yana koydum.", 38, 42), ("İkisini de 103.17'ye çevirdim.", 43, 46), ("Saat üçü on yedi oldu.", 47, 50),
     ("Kadın sesi adımı okumaya başladı.", 51, 55), ("Ve iki radyo...", 56, 58), ("birbirini duydu.", 59, 61), ("Ses kendi içine döndü.", 62, 65),
     ("Lambalar bir bir patladı.", 66, 69), ("Duvardaki saat,", 70, 71), ("kırk yıldır ilk kez,", 72, 75), ("üçü on sekizi gösterdi.", 76, 78),
     ("Altı kişi aynı anda bana döndü.", 79, 84), ("Emre Kaya fısıldadı:", 85, 87), ("Teşekkürler.", 88, 88), ("Ertesi sabah,", 89, 90),
     ("iki radyoyu da denize attım.", 91, 95), ("Ama dün gece,", 96, 98), ("telefonumdaki radyo uygulaması", 99, 101),
     ("kendi kendine açıldı.", 102, 104), ("Ve okuduğu isim...", 105, 107), ("seninkiydi.", 108, 109)]
groups = fit_groups([(t, N.s(a), N.e(b)) for t, a, b in G], END - 0.05)

audio = [("vo", "assets/audio/anlatim.wav", 0, nd, 1, 10, None),
         ("fx-tune", "assets/audio/static-burst-1.wav", r2(SC["s07"][0] + L("s07", N.s(45))), 0.9, 0.3, 11, None),
         ("fx-chaos", "assets/audio/static-burst-2.wav", r2(SC["s10"][0] + 0.4), 1.6, 0.35, 11, None),
         ("fx-pop", "assets/audio/impact-bass-1.mp3", r2(SC["s11"][0] + ex[0] + 0.033 - 0.073), 1.6, 0.3, 11, None),
         ("fx-end", "assets/audio/impact-bass-2.mp3", r2(END + 0.05 + 0.033 - 1.986), 2.59, 0.4, 12, None),
         ("music", "assets/audio/muzik.mp3", 0, ROOT, 1, 13, None)]
bursts = [(SC["s10"][0] + 0.4, 0.35, 0.6), (SC["s10"][0] + 3.0, 0.45, 0.6), (SC["s10"][0] + 6.0, 0.55, 0.8)]
write_episode(PROJ, "03:17 · Bölüm 5 · Son Frekans", out, groups, audio, ROOT, END, bursts)
print("ok", ROOT, {k: v for k, v in SC.items()})
