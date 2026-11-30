#!/usr/bin/env python3
"""03:17 Sezon 2 · Bölüm 1 (Uygulama). Kullanım (proje klasöründen): python3 kaynak/sahneleri-uret.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PROJ, "..", "ortak"))
from kutuphane2 import *  # noqa
import ses
os.chdir(PROJ)

T = 1.12
da = ses.narration("kaynak/anlatim-ham.wav", "assets/audio/anlatim-a.wav", t0=0, t1=35.9, tempo=T)
A = Voice("kaynak/anlatim-transcript.json", 0, T)
RA = r2(A.e(40) + 0.35)
rd = ses.radio_voice("kaynak/radyo-ham.wav", "assets/audio/radyo-isim.wav", t0=0.15, t1=2.4, seed=51)
RB = r2(RA + rd + 0.35)
db = ses.narration("kaynak/anlatim-ham.wav", "assets/audio/anlatim-b.wav", t0=35.9, tempo=T)
Bv = Voice("kaynak/anlatim-transcript.json", RB, T, trim=35.9)
END = r2(Bv.e(78) + 0.6); ROOT = r2(END + 3.6)
ses.music("../ortak/muzik-tema.mp3", "assets/audio/muzik.mp3", ROOT, END)

B = [0, A.s(3), A.s(6), A.s(14), A.s(26), A.s(32), RB, Bv.s(51), Bv.s(65), Bv.s(74), END, ROOT]
NAMES = [f"s{i:02d}" for i in range(1, len(B))]
SC = {n: (r2(B[i]), r2(B[i+1] - B[i])) for i, n in enumerate(NAMES)}
L = lambda n, t: r2(t - SC[n][0])
out = []
def add(n, html): out.append((n, SC[n][0], SC[n][1], html))

add("s01", b_clock("s01", SC["s01"][1], hook="TELEFONUM BENİ OKUDU"))
add("s02", b_corridor("s02", SC["s02"][1]))
n, d = "s03", SC["s03"][1]; add(n, b_lock(n, d, buzz_t=[L(n, A.s(12)), L(n, A.s(13))]))
n, d = "s04", SC["s04"][1]; add(n, b_app(n, d, on_t=L(n, A.s(17))))
n, d = "s05", SC["s05"][1]; add(n, b_app(n, d, zoom=True))
n, d = "s06", SC["s06"][1]; add(n, b_app(n, d, name="DENİZ YALIN", name_t=L(n, RA) + 0.1))
n, d = "s07", SC["s07"][1]; add(n, b_delete(n, d, del_t=L(n, Bv.s(43)) + 0.2, off_t=L(n, Bv.s(45)), on_t=L(n, Bv.s(47))))
n, d = "s08", SC["s08"][1]
add(n, b_message(n, d, slide_t=L(n, Bv.s(51)) + 1.6, lines=["Uygulamayı silme.", "Dinlemeye devam et.", "— Kerem Aydın"],
                 line_times=[L(n, Bv.s(58)), L(n, Bv.s(60)), L(n, Bv.s(63))]))
n, d = "s09", SC["s09"][1]
add(n, b_clipping(n, d, "DAİRE 7 DAVASINDA<br>TAMİRCİ KONUŞTU", "Radyo tamircisi Kerem A. ifade verdi."))
n, d = "s10", SC["s10"][1]
add(n, b_clipping(n, d, "KAYIP", "KEREM AYDIN · 1 yıldır haber alınamıyor", stamp="1 YIL", stamp_t=L(n, Bv.s(77))))
add("s11", b_endcard("s11", SC["s11"][1], "UYGULAMA", "Bölüm 2 çok yakında"))

G = [("Benim adım Deniz.", A, 0, 2), ("Gece vardiyasında hemşireyim.", A, 3, 5), ("Geçen salı,", A, 6, 7), ("saat üçü on yedi geçe,", A, 8, 11),
     ("telefonum titredi.", A, 12, 13), ("Bir radyo uygulaması", A, 14, 16), ("kendi kendine açılmıştı.", A, 17, 19),
     ("Ben öyle bir uygulama hiç indirmemiştim.", A, 20, 25), ("Ekranda tek bir frekans vardı:", A, 26, 30), ("103.17", A, 31, 31),
     ("Hoparlörden bir kadın sesi geldi.", A, 32, 37), ("Bir isim okudu.", A, 38, 40),
     ("Benim adımı.", Bv, 41, 42), ("Uygulamayı sildim.", Bv, 43, 44), ("Telefonu kapattım.", Bv, 45, 46),
     ("Açtığımda, uygulama hâlâ oradaydı.", Bv, 47, 50), ("Sonra bilinmeyen bir numaradan", Bv, 51, 54), ("bir mesaj geldi.", Bv, 55, 57),
     ("Kerem Aydın'ı herkes tanıyordu.", Bv, 65, 68), ("Daire 7 davasındaki radyo tamircisi.", Bv, 69, 73),
     ("Ama Kerem...", Bv, 74, 75), ("bir yıldır kayıptı.", Bv, 76, 78)]
groups = fit_groups([(t, v.s(a), v.e(b)) for t, v, a, b in G], END - 0.05)
audio = [("vo-a", "assets/audio/anlatim-a.wav", 0, da, 1, 10, None),
         ("vo-radyo", "assets/audio/radyo-isim.wav", RA, rd, 1, 10, None),
         ("vo-b", "assets/audio/anlatim-b.wav", RB, db, 1, 10, None),
         ("fx-on", "assets/audio/static-burst-1.wav", r2(SC["s04"][0] + L("s04", A.s(17))), 0.9, 0.3, 11, None),
         ("fx-msg", "assets/audio/notification.mp3", r2(SC["s08"][0] + L("s08", Bv.s(51)) + 1.6), 1.0, 0.3, 11, None),
         ("fx-end", "assets/audio/impact-bass-2.mp3", r2(END + 0.05 + 0.033 - 1.986), 2.59, 0.4, 12, None),
         ("music", "assets/audio/muzik.mp3", 0, ROOT, 1, 13, None)]
write_episode(PROJ, "03:17 · Sezon 2 · Bölüm 1 · Uygulama", out, groups, audio, ROOT, END, [(RA - 0.05, 0.3, 0.3)])
print("ok", ROOT, SC)
