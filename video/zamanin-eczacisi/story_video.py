#!/usr/bin/env python3
"""Videolu story (1080x1920): afiş girişi + bölümden kesitler (kendi sesiyle) + kapanış kartı.
Kullanım: python3 story_video.py final8
"""
import json, os, subprocess, sys, tempfile

R = os.path.dirname(os.path.abspath(__file__))
FONT = f'file://{R}/sablon/fonts'
FPS = 30
AYAR = {
    'final8': dict(
        video='cikti/zamanin-eczacisi-bolum8.mp4', afis='story/story-final-bolum8.png',
        rozet='1. SEZON FİNALİ', baslik='ŞİMDİ YAYINDA', alt='Bölüm 8 · İki Dünya',
        kesit=[(28.8, 3.6), (32.5, 2.75), (67.0, 3.6), (108.9, 6.6)],
        cikti='cikti/story-final-bolum8.mp4'),
    'final16': dict(
        video='cikti/zamanin-eczacisi-bolum16.mp4', afis='story/story-final-bolum16.png',
        rozet='2. SEZON FİNALİ', baslik='ŞİMDİ YAYINDA', alt='Bölüm 16 · Eve Dönüş',
        kesit=[(77.3, 3.0), (87.7, 3.6), (91.4, 4.4), (98.7, 4.1)],
        cikti='cikti/story-final-bolum16.mp4'),
    'final24': dict(
        video='cikti/zamanin-eczacisi-bolum24.mp4', afis='story/story-final-bolum24.png',
        rozet='DİZİ FİNALİ', baslik='ŞİMDİ YAYINDA', alt='Bölüm 24 · Son Reçete', giris_top=440,
        kesit=[(20.9, 5.2), (68.4, 6.5), (75.0, 3.1), (102.7, 6.7)],
        cikti='cikti/story-final-bolum24.mp4'),
}
CSS = f'''
@font-face {{ font-family: Cinzel; font-weight: 700; src: url({FONT}/cinzel-latin.woff2); unicode-range: U+0000-00FF, U+2010-2027; }}
@font-face {{ font-family: Cinzel; font-weight: 700; src: url({FONT}/cinzel-latinext.woff2); unicode-range: U+0100-024F; }}
@font-face {{ font-family: Nunito; font-style: italic; font-weight: 800; src: url({FONT}/nunito-latin.woff2); unicode-range: U+0000-00FF, U+2010-2027; }}
@font-face {{ font-family: Nunito; font-style: italic; font-weight: 800; src: url({FONT}/nunito-latinext.woff2); unicode-range: U+0100-024F; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.serit {{ position: absolute; top: 0; left: 0; right: 0; height: 300px; padding-top: 70px; text-align: center;
         background: linear-gradient(180deg, rgba(18,11,7,.95), rgba(18,11,7,.7) 70%, rgba(18,11,7,0)); }}
.rozet {{ display: inline-block; background: #B2452E; color: #fff; font-family: Nunito; font-style: italic; font-weight: 800;
         font-size: 46px; padding: 12px 38px; border-radius: 40px; box-shadow: 0 6px 20px rgba(0,0,0,.5); }}
.canli {{ font-family: Nunito; font-style: italic; font-weight: 800; font-size: 44px; color: #FFD36A; margin-top: 14px;
         letter-spacing: .1em; text-shadow: 0 0 24px rgba(255,211,106,.6); }}
.canli i {{ display: inline-block; width: 22px; height: 22px; border-radius: 50%; background: #FF3B30; margin-right: 14px;
           box-shadow: 0 0 16px #FF3B30; vertical-align: 2px; }}
.giris {{ position: absolute; left: 0; right: 0; top: 575px; text-align: center; }}
.giris div {{ display: inline-block; background: rgba(18,11,7,.82); padding: 26px 56px; border-radius: 30px; border: 4px solid #C9A55A;
             font-family: Cinzel; font-weight: 700; font-size: 96px; color: #FFE7A8; text-shadow: 0 0 30px rgba(255,211,106,.7); }}
.kart {{ position: absolute; inset: 0; background: radial-gradient(circle at 50% 45%, #3A2416, #120B07 70%); text-align: center;
        padding-top: 560px; color: #F4EBD8; font-family: Nunito; font-style: italic; font-weight: 800; }}
.kart h1 {{ font-family: Cinzel; font-style: normal; font-weight: 700; font-size: 90px; color: #E8C987; line-height: 1.05; margin-top: 40px; }}
.kart h2 {{ font-size: 48px; color: #FFD36A; margin-top: 30px; }}
.kart p {{ font-size: 54px; margin-top: 90px; line-height: 1.4; }}
.kart .ok {{ font-size: 90px; color: #FFD36A; margin-top: 30px; }}
'''


def html(g):
    return f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{g}</body></html>'


def calistir(*a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)


a = AYAR[sys.argv[1]]
T = tempfile.mkdtemp(prefix='stv-')
serit = f'<div class="serit"><span class="rozet">{a["rozet"]}</span><div class="canli"><i></i>{a["baslik"]}</div></div>'
sayfalar = [
    (f'{T}/serit.html', f'{T}/serit.png', html(serit)),
    (f'{T}/giris.html', f'{T}/giris.png', html(f'<div class="giris" style="top:{a.get("giris_top", 575)}px"><div>{a["baslik"]}</div></div>')),
    (f'{T}/kart.html', f'{T}/kart.png', html(f'<div class="kart"><span class="rozet">{a["rozet"]}</span><h1>ZAMANIN<br>ECZACISI</h1>'
                                             f'<h2>{a["alt"]}</h2><p>İzlemek için profile git</p><div class="ok">▲</div>'
                                             f'<p style="margin-top:40px;font-size:44px">❤ Beğen · ➕ Takip et</p></div>')),
]
for h, _, c in sayfalar:
    open(h, 'w').write(c)
js = f'''const {{ chromium }} = require('playwright');
(async () => {{ const b = await chromium.launch(); const p = await b.newPage({{ viewport: {{ width: 1080, height: 1920 }} }});
for (const [h, o] of {json.dumps([(h, o) for h, o, _ in sayfalar])}) {{ await p.goto('file://' + h); await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(200); await p.screenshot({{ path: o, omitBackground: true }}); }}
await b.close(); }})();'''
open(f'{T}/cek.js', 'w').write(js)
subprocess.run(['node', f'{T}/cek.js'], check=True)

V = ['-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-r', str(FPS), '-pix_fmt', 'yuv420p']
A = ['-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2']
muzik = os.path.join(R, 'muzik.wav')
parcalar = []
# 1) afiş girişi: yakınlaşma + "ŞİMDİ YAYINDA"
g = 2.6
calistir('-loop', '1', '-framerate', str(FPS), '-i', os.path.join(R, a['afis']), '-i', f'{T}/giris.png', '-i', muzik,
         '-filter_complex', f"[0:v]scale=1080:1920,zoompan=z='1+0.06*on/{int(g * FPS)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS}[b];"
         f"[b][1:v]overlay=0:0[v];[2:a]atrim=0:{g},volume=0.5,afade=t=in:d=0.3[a]",
         '-map', '[v]', '-map', '[a]', '-frames:v', str(int(g * FPS)), *V, *A, '-t', str(g), f'{T}/p0.mp4')
parcalar.append(f'{T}/p0.mp4')
# 2) kesitler + üst şerit
for i, (bas, sure) in enumerate(a['kesit'], 1):
    calistir('-ss', str(bas), '-t', str(sure), '-i', os.path.join(R, a['video']), '-i', f'{T}/serit.png',
             '-filter_complex', f'[0:v][1:v]overlay=0:0[v];[0:a]afade=t=in:d=0.12,afade=t=out:st={sure - 0.2:.2f}:d=0.2[a]',
             '-map', '[v]', '-map', '[a]', *V, *A, f'{T}/p{i}.mp4')
    parcalar.append(f'{T}/p{i}.mp4')
# 3) kapanış kartı
k = 3.4
calistir('-loop', '1', '-framerate', str(FPS), '-i', f'{T}/kart.png', '-i', muzik,
         '-filter_complex', f"[0:v]zoompan=z='1+0.03*on/{int(k * FPS)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS}[v];"
         f"[1:a]atrim=20:{20 + k},asetpts=PTS-STARTPTS,volume=0.6,afade=t=out:st={k - 1}:d=1[a]",
         '-map', '[v]', '-map', '[a]', '-frames:v', str(int(k * FPS)), *V, *A, '-t', str(k), f'{T}/pz.mp4')
parcalar.append(f'{T}/pz.mp4')
open(f'{T}/liste.txt', 'w').write(''.join(f"file '{p}'\n" for p in parcalar))
calistir('-f', 'concat', '-safe', '0', '-i', f'{T}/liste.txt', '-af', 'loudnorm=I=-16:TP=-1.5', *V, *A,
         '-movflags', '+faststart', os.path.join(R, a['cikti']))
print('HAZIR:', a['cikti'])
