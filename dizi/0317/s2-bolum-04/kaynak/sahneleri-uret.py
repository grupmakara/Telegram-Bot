#!/usr/bin/env python3
"""03:17 Sezon 2 · Bölüm 4 (Okuyucu). Deniz (Kore) + Selim (Algenib). Kullanım: python3 kaynak/sahneleri-uret.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PROJ, "..", "ortak"))
from kutuphane2 import *  # noqa
import ses
os.chdir(PROJ)

T = 1.05
nd = ses.narration("kaynak/anlatim-ham.wav", "assets/audio/anlatim.wav", tempo=T)
N = Voice("kaynak/anlatim-transcript.json", 0, T)
END = r2(N.e(58) + 0.7); ROOT = r2(END + 3.6)
ses.music("../ortak/muzik-tema.mp3", "assets/audio/muzik.mp3", ROOT, END)

B = [0, N.s(3), N.s(5), N.s(11), N.s(24), N.s(33), N.s(44), END, ROOT]
NAMES = [f"s{i:02d}" for i in range(1, len(B))]
SC = {n: (r2(B[i]), r2(B[i+1] - B[i])) for i, n in enumerate(NAMES)}
L = lambda n, t: r2(t - SC[n][0])
out = []
def add(n, html): out.append((n, SC[n][0], SC[n][1], html))

add("s01", b_clock("s01", SC["s01"][1], hook="O SES BENİMDİ"))
n, d = "s02", SC["s02"][1]; add(n, b_console(n, d, man="back", turn_t=0.25, calendar=True, push=(1.1, 1.2)))
n, d = "s03", SC["s03"][1]; add(n, b_photo(n, d, caption="Selim, 1984"))
n, d = "s04", SC["s04"][1]; add(n, b_console(n, d, man="back", turn_t=0.0, calendar=True, push=(1.15, 1.25)))
n, d = "s05", SC["s05"][1]; add(n, b_app(n, d, name="DENİZ YALIN", name_t=0.6))
n, d = "s06", SC["s06"][1]
add(n, b_dial(n, d, f_from=103.17, f_to=103.17, tremble=7, text="SEN.", text_size=200, text_top=820, red_from=0,
              text_times=[L(n, N.s(38)) + i * 0.15 for i in range(4)]))
n, d = "s07", SC["s07"][1]; add(n, b_cassette(n, d, label="1 Aralık", label_t=L(n, N.s(55))))
add("s08", b_endcard("s08", SC["s08"][1], "OKUYUCU", "Final bölümü çok yakında"))

G = [("Adam yavaşça döndü.", N, 0, 2), ("Yüzü, Kerem'in fotoğraftaki babasıydı.", N, 3, 6), ("Bir gün bile yaşlanmamıştı.", N, 7, 10),
     ("~Doksan beşten beri buradayım.", N, 11, 13), ("~Frekans bir ses ister.", N, 14, 17), ("~İsimleri okuyacak bir ses.", N, 18, 21),
     ("~Okuyan, listeye yazılmaz.", N, 22, 23), ("Peki o kadın sesi?", N, 24, 27), ("Yıllardır isimleri okuyan ses kimindi?", N, 28, 32),
     ("~Hâlâ anlamadın mı, kızım?", N, 33, 36), ("~O ses... senin sesin.", N, 37, 39), ("~Seksen beşten beri, her gece,", N, 40, 41),
     ("~sen okuyorsun.", N, 42, 43), ("Mikrofonun yanındaki kayıt cihazına baktım.", N, 44, 48),
     ("Kasetin üstünde, benim el yazımla bir tarih vardı.", N, 49, 56), ("Yarının tarihi.", N, 57, 58)]
groups = fit_groups([(t, v.s(a), v.e(b)) for t, v, a, b in G], END - 0.05)
audio = [("vo", "assets/audio/anlatim.wav", 0, nd, 1, 10, None),
         ("fx-end", "assets/audio/impact-bass-2.mp3", r2(END + 0.05 + 0.033 - 1.986), 2.59, 0.4, 12, None),
         ("music", "assets/audio/muzik.mp3", 0, ROOT, 1, 13, None)]
write_episode(PROJ, "03:17 · Sezon 2 · Bölüm 4 · Okuyucu", out, groups, audio, ROOT, END, [(SC["s06"][0] + L("s06", N.s(38)), 0.3, 0.4)])
print("ok", ROOT, SC)
