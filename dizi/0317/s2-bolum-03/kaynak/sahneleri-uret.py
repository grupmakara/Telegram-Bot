#!/usr/bin/env python3
"""03:17 Sezon 2 · Bölüm 3 (Kule). Kullanım (proje klasöründen): python3 kaynak/sahneleri-uret.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PROJ, "..", "ortak"))
from kutuphane2 import *  # noqa
import ses
os.chdir(PROJ)

T = 1.06; TRIM = 10.9  # kayıt başındaki talimat cümlesi kesilir
nd = ses.narration("kaynak/anlatim-ham.wav", "assets/audio/anlatim.wav", t0=TRIM, tempo=T)
N = Voice("kaynak/anlatim-transcript.json", 0, T, trim=TRIM)
END = r2(N.e(93) + 0.8); ROOT = r2(END + 3.6)
ses.music("../ortak/muzik-tema.mp3", "assets/audio/muzik.mp3", ROOT, END)

B = [0, N.s(32), N.s(43), N.s(59), N.s(70), N.s(76), r2(N.s(93) - 0.15), END, ROOT]
NAMES = [f"s{i:02d}" for i in range(1, len(B))]
SC = {n: (r2(B[i]), r2(B[i+1] - B[i])) for i, n in enumerate(NAMES)}
L = lambda n, t: r2(t - SC[n][0])
out = []
def add(n, html): out.append((n, SC[n][0], SC[n][1], html))

add("s01", b_clock("s01", SC["s01"][1], hook="SİNYALİN KAYNAĞI"))
n, d = "s02", SC["s02"][1]; add(n, b_appinfo(n, d, sign_t=L(n, N.s(41))))
add("s03", b_tower("s03", SC["s03"][1]))
add("s04", b_console("s04", SC["s04"][1], man=False, mic_on=False, calendar=True, cal_zoom=True, push=(1.0, 1.35)))
n, d = "s05", SC["s05"][1]; add(n, b_console(n, d, man=False, mic_on=True, calendar=True))
n, d = "s06", SC["s06"][1]; add(n, b_console(n, d, man="back", mic_on=True, calendar=True, push=(1.0, 1.15)))
n, d = "s07", SC["s07"][1]
add(n, b_bigtype(n, d, [("BABA?", 620, 230, "#ffd38a", "Oswald", L(n, N.s(93)))]))
add("s08", b_endcard("s08", SC["s08"][1], "KULE", "Bölüm 4 çok yakında"))

G = [("Kerem'le uygulamanın kaynağını aradık.", N, 28, 31), ("Hiçbir mağazada yoktu.", N, 32, 34), ("Geliştiricisi yoktu.", N, 35, 36),
     ("Sadece bir imza vardı: S. A.", N, 37, 42), ("Sinyal, şehrin dışındaki", N, 43, 45), ("eski bir radyo kulesinden geliyordu.", N, 46, 50),
     ("Seksenlerde kapatılmış bir kule.", N, 51, 54), ("Gece yarısı kuleye tırmandık.", N, 55, 58), ("Verici odasının kapısı açıktı.", N, 59, 62),
     ("Duvarda bir takvim asılıydı:", N, 63, 66), ("24 Kasım 1985.", N, 67, 69), ("Masadaki mikrofonun kırmızı ışığı yanıyordu.", N, 70, 73),
     ("Yayın sürüyordu.", N, 74, 75), ("Ve mikrofonun önünde,", N, 76, 78), ("sırtı bize dönük bir adam oturuyordu.", N, 79, 84),
     ("Kerem titreyen bir sesle", N, 85, 88), ("tek bir kelime söyledi...", N, 89, 92)]
groups = fit_groups([(t, v.s(a), v.e(b)) for t, v, a, b in G], END - 0.05)
audio = [("vo", "assets/audio/anlatim.wav", 0, nd, 1, 10, None),
         ("fx-air", "assets/audio/static-burst-1.wav", r2(SC["s05"][0]), 0.9, 0.25, 11, None),
         ("fx-end", "assets/audio/impact-bass-2.mp3", r2(END + 0.05 + 0.033 - 1.986), 2.59, 0.4, 12, None),
         ("music", "assets/audio/muzik.mp3", 0, ROOT, 1, 13, None)]
write_episode(PROJ, "03:17 · Sezon 2 · Bölüm 3 · Kule", out, groups, audio, ROOT, END, [])
print("ok", ROOT, SC)
