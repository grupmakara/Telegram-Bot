#!/usr/bin/env python3
"""03:17 Sezon 2 · Bölüm 2 (Tamirci). Deniz (Kore) + Kerem (Charon) tek kayıtta. Kullanım: python3 kaynak/sahneleri-uret.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PROJ, "..", "ortak"))
from kutuphane2 import *  # noqa
import ses
os.chdir(PROJ)

T = 1.06
nd = ses.narration("kaynak/anlatim-ham.wav", "assets/audio/anlatim.wav", tempo=T)
N = Voice("kaynak/anlatim-transcript.json", 0, T)
END = r2(N.e(74) + 0.6); ROOT = r2(END + 3.6)
ses.music("../ortak/muzik-tema.mp3", "assets/audio/muzik.mp3", ROOT, END)

B = [0, 2.4, N.s(9), N.s(18), N.s(30), N.s(36), N.s(48), END, ROOT]
NAMES = [f"s{i:02d}" for i in range(1, len(B))]
SC = {n: (r2(B[i]), r2(B[i+1] - B[i])) for i, n in enumerate(NAMES)}
L = lambda n, t: r2(t - SC[n][0])
out = []
def add(n, html): out.append((n, SC[n][0], SC[n][1], html))

add("s01", b_clock("s01", SC["s01"][1], hook="KAYIP TAMİRCİYİ BULDUM"))
add("s02", b_storefront("s02", SC["s02"][1]))
add("s03", b_shelves("s03", SC["s03"][1]))
n, d = "s04", SC["s04"][1]; add(n, b_shelves(n, d, man=True, lit_t=0.2))
add("s05", b_radio("s05", SC["s05"][1], mood="workshop", lit=True, pulse=True))
add("s06", b_city("s06", SC["s06"][1], phones=True))
n, d = "s07", SC["s07"][1]
rows = [("DENİZ YALIN", ""), ("EMRE KAYA", "YENİDEN"), ("— — — — —", ""), ("— — — — —", ""), ("— — — — —", ""), ("— — — — —", ""), ("— — — — —", "")]
add(n, b_applist(n, d, rows, row_times=[L(n, N.s(53))] + [L(n, N.s(57))] + [L(n, N.s(51)) + 0.1 * k for k in range(5)],
                 marks={0: (L(n, N.s(54)), AMBER), 1: (L(n, N.s(62)), "#ff6a5c")}))
add("s08", b_endcard("s08", SC["s08"][1], "TAMİRCİ", "Bölüm 3 çok yakında"))

# "YENİDEN" etiketi son kelimede belirsin
out[-2] = (out[-2][0], out[-2][1], out[-2][2], out[-2][3].replace(
    'window.__timelines["s07"] = tl;', f'tl.fromTo("#s07-s1", {{ opacity: 0 }}, {{ opacity: 1, duration: .2 }}, {L("s07", N.s(74))});\n      window.__timelines["s07"] = tl;'))

G = [("Mesajdaki konum, Karaköy'de", N, 0, 3), ("kepenkleri inik bir dükkânı gösteriyordu.", N, 4, 8), ("İçeri girdiğimde,", N, 9, 10),
     ("rafların hepsinde aynı radyo vardı.", N, 11, 15), ("Onlarca.", N, 16, 16), ("Ve tezgâhın arkasında, Kerem oturuyordu.", N, 17, 21),
     ("~Sonunda geldin, Deniz.", N, 22, 24), ("~Bir yıldır bu dükkândan çıkamıyorum.", N, 25, 29), ("Neden?", N, 30, 30),
     ("~Çünkü frekansı kapatmadım.", N, 31, 33), ("~Sadece taşıdım.", N, 34, 35), ("~Radyolardan... telefonlara.", N, 36, 37),
     ("~Artık her telefonda bir alıcı var.", N, 38, 43), ("~Ve liste, yeniden yazılıyor.", N, 44, 47),
     ("Telefonumdaki listeyi gösterdi.", N, 48, 50), ("Yedi satır. İlki benim adımdı.", N, 51, 55), ("Ama ikinci isme bakınca, kanım dondu.", N, 56, 61),
     ("Emre Kaya.", N, 62, 63), ("Daire 7'den kurtulan ilk kişi.", N, 64, 68), ("Yanında tek bir kelime yazıyordu...", N, 69, 73), ("Yeniden.", N, 74, 74)]
groups = fit_groups([(t, v.s(a), v.e(b)) for t, v, a, b in G], END - 0.05)
audio = [("vo", "assets/audio/anlatim.wav", 0, nd, 1, 10, None),
         ("fx-whoosh", "assets/audio/whoosh-short.mp3", r2(SC["s03"][0] - 0.13), 0.57, 0.3, 11, None),
         ("fx-end", "assets/audio/impact-bass-2.mp3", r2(END + 0.05 + 0.033 - 1.986), 2.59, 0.4, 12, None),
         ("music", "assets/audio/muzik.mp3", 0, ROOT, 1, 13, None)]
write_episode(PROJ, "03:17 · Sezon 2 · Bölüm 2 · Tamirci", out, groups, audio, ROOT, END, [])
print("ok", ROOT, SC)
