#!/usr/bin/env python3
"""03:17 - Bölüm 4 (103.17). Kullanım (proje klasöründen): python3 kaynak/sahneleri-uret.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PROJ, "..", "ortak"))
from kutuphane import *  # noqa
import ses
os.chdir(PROJ)

TEMPO = 1.12
da = ses.narration("kaynak/anlatim-ham.wav", "assets/audio/anlatim-a.wav", t0=0, t1=9.9, tempo=TEMPO)
db = ses.narration("kaynak/anlatim-ham.wav", "assets/audio/anlatim-b.wav", t0=9.85, tempo=TEMPO)
NA = Voice("kaynak/anlatim-transcript.json", 0, TEMPO)
FA = r2(NA.e(9) + 0.5)
fd = ses.radio_voice("kaynak/baba-ham.wav", "assets/audio/radyo-baba.wav", t1=43.0, seed=44)
F = Voice("kaynak/baba-transcript.json", FA, 1.0)
FB = r2(F.e(49) + 0.6)
NB = Voice("kaynak/anlatim-transcript.json", FB, TEMPO, trim=9.85)
K = r2(NB.e(39) + 0.4)
kd = ses.radio_voice("kaynak/radyo-sesi-ham.wav", "assets/audio/radyo-kadin.wav", t0=0.2, t1=3.25, seed=45)
END = r2(K + kd + 0.25)
ROOT = r2(END + 3.6)
ses.music("../ortak/muzik-tema.mp3", "assets/audio/muzik.mp3", ROOT, END)

NAMES7 = ["EMRE KAYA", "SELİN AKTAŞ", "MURAT DEMİR", "AYŞE KORKMAZ", "CAN ÖZTÜRK", "ZEYNEP ARSLAN", "KEREM AYDIN"]
B = [0, NA.s(5), FA, F.s(5), F.s(17), F.s(24), F.s(29), F.s(35), F.s(37), F.s(45), FB, NB.s(19), NB.s(22), NB.s(23), NB.s(30), K, END, ROOT]
NAMES = [f"s{i:02d}" for i in range(1, len(B))]
SC = {n: (r2(B[i]), r2(B[i+1] - B[i])) for i, n in enumerate(NAMES)}
L = lambda n, t: r2(t - SC[n][0])
out = []
def add(n, html): out.append((n, SC[n][0], SC[n][1], html))

add("s01", b_clock("s01", SC["s01"][1], hook="O SES BABAMINDI"))
add("s02", b_radio("s02", SC["s02"][1], mood="night", lit=True, pulse=True))
add("s03", b_dial("s03", SC["s03"][1], f_from=103.17, f_to=103.17, tremble=6))
n, d = "s04", SC["s04"][1]
add(n, b_paper(n, d, NAMES7[:6], times=[L(n, F.s(9)) + i * 0.75 for i in range(6)], paper="#e9e2cf", zoom=(0.0, 1.12, 40, 25, d)))
add("s05", b_door("s05", SC["s05"][1], night=True))
add("s06", b_people("s06", SC["s06"][1]))
n, d = "s07", SC["s07"][1]
add(n, b_paper(n, d, NAMES7, times=[None]*6 + [L(n, F.s(31))], strikes={i: 0.0 for i in range(6)},
               highlight=(6, L(n, F.s(31)), "#b3221a"), font=56, gap=74, top0=60))
n, d = "s08", SC["s08"][1]
add(n, b_bigtype(n, d, [("SENİ.", 600, 230, "#ec3a2b", "Oswald", 0.0)]))
n, d = "s09", SC["s09"][1]
add(n, b_photo(n, d, gone_t=L(n, F.s(43))))
n, d = "s10", SC["s10"][1]
add(n, b_paper(n, d, NAMES7, strikes={i: 0.0 for i in range(6)}, highlight=(6, 0.0, "#b3221a"), font=56, gap=74, top0=60,
               zoom=(0.0, 1.25, 30, 45, d),
               extra_html='<div id="s10-half" style="position:absolute;left:86px;top:530px;height:9px;width:0;background:#2a2520;border-radius:4px"></div>',
               extra_js=f'      tl.to("#s10-half", {{ width: 190, duration: 1.2, ease: "power1.in" }}, {r2(L(n, F.s(47)))});\n'))
add("s11", b_radio("s11", SC["s11"][1], mood="night", lit=True, pulse=True, push=(1.06, 1.0)))
add("s12", b_radio("s12", SC["s12"][1], mood="night", lit=True, chaos=0.1, push=(1.0, 1.04)))
add("s13", b_static("s13", SC["s13"][1]))
add("s14", b_dial("s14", SC["s14"][1], f_from=103.17, f_to=103.17, tremble=10, light_dim=0.2))
n, d = "s15", SC["s15"][1]
add(n, b_phone(n, d, mode="clock", t_switch=L(n, NB.s(36)), day=True))
n, d = "s16", SC["s16"][1]
add(n, b_dial(n, d, f_from=103.17, f_to=103.17, tremble=6, text="SIRA SENDE,\nKEREM.", text_size=90, text_top=820, red_from=10,
              text_times=[0.12 + i * 0.16 for i in range(10)] + [2.42 + i * 0.08 for i in range(6)]))
add("s17", b_endcard("s17", SC["s17"][1], "BÖLÜM 4 · 103.17", "Final bölümü çok yakında"))

G = [("Radyodan gelen ses...", NA, 0, 2), ("babamın sesiydi.", NA, 3, 4), ("Bir kayıt değildi.", NA, 5, 7), ("Beni duyuyordu.", NA, 8, 9),
     ("~Kerem... beni dinle.", F, 0, 2), ("~Vaktimiz az.", F, 3, 4), ("~Seksen beşte bu frekansı buldum.", F, 5, 8), ("~Her gece bir isim istedi.", F, 9, 13),
     ("~Ben de yazdım.", F, 14, 16), ("~Yazdığım her isim, ertesi sabah", F, 17, 20), ("~Daire 7'de bulundu.", F, 21, 23),
     ("~Altı isimden sonra durmak istedim.", F, 24, 28), ("~Ama frekans, yedinci ismi kendisi seçti.", F, 29, 34),
     ("~Seni korumak için kendi adımı verdim.", F, 36, 41), ("~Doksan beşte, ben gittim.", F, 42, 44), ("~Ama liste sahibini bekliyor, oğlum.", F, 45, 49),
     ("Söyledikleri,", NB, 10, 10), ("otuz yıldır içimde eksik olan", NB, 11, 15), ("her şeyi açıkladı.", NB, 16, 18), ("Sonra ses birden kesildi.", NB, 19, 22),
     ("Babamın yerine,", NB, 23, 24), ("o kadın sesi geri geldi.", NB, 25, 29), ("Ve telefonumun ekranında saat...", NB, 30, 33),
     ("gün ortasında...", NB, 34, 35), ("üçü on yedi oldu.", NB, 36, 39)]
groups = fit_groups([(t, v.s(a), v.e(b)) for t, v, a, b in G], K - 0.05)
# "Seni." büyük yazıyla ekranda: altyazı boşluğu bırak
groups = [g for g in groups]

audio = [("vo-a", "assets/audio/anlatim-a.wav", 0, da, 1, 10, None),
         ("vo-baba", "assets/audio/radyo-baba.wav", FA, fd, 1, 10, None),
         ("vo-b", "assets/audio/anlatim-b.wav", FB, db, 1, 10, None),
         ("vo-kadin", "assets/audio/radyo-kadin.wav", K, kd, 1, 10, None),
         ("fx-type", "assets/audio/typing.mp3", r2(SC["s04"][0] + L("s04", F.s(9)) - 0.3), 1.54, 0.22, 11, None),
         ("fx-cut", "assets/audio/static-burst-2.wav", r2(SC["s13"][0] - 0.02), 1.6, 0.4, 11, None),
         ("fx-end", "assets/audio/impact-bass-2.mp3", r2(END + 0.05 + 0.033 - 1.986), 2.59, 0.4, 12, None),
         ("music", "assets/audio/muzik.mp3", 0, ROOT, 1, 13, None)]
write_episode(PROJ, "03:17 · Bölüm 4 · 103.17", out, groups, audio, ROOT, K, [(FA - 0.05, 0.3, 0.3), (SC["s12"][0] + 0.1, 0.3, 0.3)])
print("ok", ROOT, {k: v for k, v in SC.items()})
