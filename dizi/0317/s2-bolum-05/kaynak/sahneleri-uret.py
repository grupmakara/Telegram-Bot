#!/usr/bin/env python3
"""03:17 Sezon 2 · Bölüm 5 (Son Okuyucu, sezon finali). Kullanım (proje klasöründen): python3 kaynak/sahneleri-uret.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PROJ, "..", "ortak"))
from kutuphane2 import *  # noqa
import ses
os.chdir(PROJ)

T = 1.08
nd = ses.narration("kaynak/anlatim-ham.wav", "assets/audio/anlatim.wav", tempo=T)
N = Voice("kaynak/anlatim-transcript.json", 0, T)
CH = r2(N.e(81) + 0.5)
cd = ses.radio_voice("kaynak/cocuk-ham.wav", "assets/audio/radyo-cocuk.wav", t0=8.3, t1=11.6, seed=88)
END = r2(CH + cd + 0.5); ROOT = r2(END + 3.8)
ses.music("../ortak/muzik-tema.mp3", "assets/audio/muzik.mp3", ROOT, END)

B = [0, N.s(4), N.s(10), N.s(13), N.s(22), N.s(26), N.s(28), N.s(38), N.s(45), N.s(51), N.s(61), N.s(76), END, ROOT]
NAMES = [f"s{i:02d}" for i in range(1, len(B))]
SC = {n: (r2(B[i]), r2(B[i+1] - B[i])) for i, n in enumerate(NAMES)}
L = lambda n, t: r2(t - SC[n][0])
out = []
def add(n, html): out.append((n, SC[n][0], SC[n][1], html))

add("s01", b_clock("s01", SC["s01"][1], hook="SON OKUYUCU"))
n, d = "s02", SC["s02"][1]
rows = [("DENİZ YALIN", ""), ("EMRE KAYA", ""), ("ALİ ŞEN", ""), ("NAZ ERDEM", ""), ("BURAK TAŞ", ""), ("ECE KILIÇ", ""), ("ONUR ÇELİK", "")]
add(n, b_applist(n, d, rows, row_times=[0.2 + i * (d - 1.0) / 7 for i in range(7)]))
add("s03", b_clock("s03", SC["s03"][1], text="03:16", push=(1.04, 1.14)))
add("s04", b_console("s04", SC["s04"][1], man=False, mic_on=False, push=(1.0, 1.15)))
add("s05", b_clock("s05", SC["s05"][1], text="03:17", push=(1.0, 1.1)))
n, d = "s06", SC["s06"][1]; add(n, b_console(n, d, man=False, mic_on=False, mic_on_t=L(n, N.s(26)) + 0.1, push=(1.1, 1.2)))
n, d = "s07", SC["s07"][1]
add(n, b_dial(n, d, f_from=103.17, f_to=103.17, tremble=6, text="103.17", text_size=170, text_top=820, red_from=0,
              text_times=[L(n, N.s(37)) + i * 0.22 for i in range(6)]))
n, d = "s08", SC["s08"][1]; add(n, b_city(n, d, flicker_t=L(n, N.s(43))))
n, d = "s09", SC["s09"][1]; add(n, b_console(n, d, man="back", turn_t=0.0, mic_on=True, fade_t=L(n, N.s(47)), push=(1.1, 1.18)))
n, d = "s10", SC["s10"][1]; add(n, b_lock(n, d, time_text="03:18", sub="Çarşamba, 25 Kasım", red=False, ground=WALLPAPER))
n, d = "s11", SC["s11"][1]; add(n, b_cassette(n, d, label="1 Aralık", spin_t=L(n, N.s(69))))
n, d = "s12", SC["s12"][1]; add(n, b_clock(n, d, text="88:88", push=(1.0, 1.12), flicker_end=True))
add("s13", b_endcard("s13", SC["s13"][1], "SEZON 2 FİNALİ", "Sezon 3 çok yakında", led_text="88:88"))

G = [("Selim haklıydı.", N, 0, 1), ("Ses benimdi.", N, 2, 3), ("Ve okumayı bırakmazsam,", N, 4, 6), ("liste hiç bitmeyecekti.", N, 7, 9),
     ("Saat üçü on altıda,", N, 10, 12), ("mikrofonun başına oturdum.", N, 13, 15), ("Kerem kapıda bekliyordu.", N, 16, 18),
     ("Selim gözlerini kapamıştı.", N, 19, 21), ("Saat üçü on yedi oldu.", N, 22, 25), ("Kırmızı ışık yandı.", N, 26, 27),
     ("Bu sefer bir insanın adını okumadım.", N, 28, 33), ("Frekansın adını okudum.", N, 34, 36), ("103.17", N, 37, 37),
     ("Kule bir an sustu.", N, 38, 40), ("Sonra bütün şehrin ışıkları titredi.", N, 41, 44), ("Selim gülümsedi.", N, 45, 46),
     ("Ve bir sis gibi dağıldı.", N, 47, 50), ("Ertesi sabah,", N, 51, 52), ("telefonlardaki uygulama yok olmuştu.", N, 53, 56),
     ("Saatler, üçü on sekizi gösteriyordu.", N, 57, 60), ("Kerem babasının mikrofonunu aldı.", N, 61, 64), ("Ben de kaseti.", N, 65, 67),
     ("Eve gelip kaseti çalınca...", N, 68, 71), ("bir çocuk sesi duydum.", N, 72, 75), ("Ve o ses, ilk ismi okudu.", N, 76, 81)]
groups = fit_groups([(t, v.s(a), v.e(b)) for t, v, a, b in G], CH - 0.05)
audio = [("vo", "assets/audio/anlatim.wav", 0, nd, 1, 10, None),
         ("vo-cocuk", "assets/audio/radyo-cocuk.wav", CH, cd, 1, 10, None),
         ("fx-air", "assets/audio/static-burst-1.wav", r2(SC["s06"][0] + L("s06", N.s(26)) + 0.1), 0.9, 0.3, 11, None),
         ("fx-city", "assets/audio/static-burst-2.wav", r2(SC["s08"][0] + L("s08", N.s(43))), 1.6, 0.35, 11, None),
         ("fx-end", "assets/audio/impact-bass-2.mp3", r2(END + 0.05 + 0.033 - 1.986), 2.59, 0.4, 12, None),
         ("music", "assets/audio/muzik.mp3", 0, ROOT, 1, 13, None)]
write_episode(PROJ, "03:17 · Sezon 2 · Bölüm 5 · Son Okuyucu", out, groups, audio, ROOT, CH, [(CH - 0.05, 0.35, 0.5)])
print("ok", ROOT, SC)
