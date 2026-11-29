#!/usr/bin/env python3
"""Özet videosu yapıcı: anlatım sesleri + kareler (Ken Burns) + altyazı + başlık/bitiş kartı + müzik.
Kullanım: python3 ozet_yap.py ozet1 cikti/zamanin-eczacisi-ozet1.mp4
"""
import importlib, json, os, subprocess, sys, tempfile

R = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, R)
mod = importlib.import_module(sys.argv[1])
OUT = os.path.join(R, sys.argv[2])
SES = os.path.join(R, os.environ.get('SES_DIR', 'ses6'))
KARE = os.path.join(R, 'story', 'kare')
FONT = f'file://{R}/sablon/fonts'
FPS, ARA, BAS, SON = 30, 0.35, 0.6, 4.0
T = tempfile.mkdtemp(prefix='ozet-')


def sure(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                                capture_output=True, text=True).stdout)


CSS = f'''
@font-face {{ font-family: Cinzel; font-weight: 700; src: url({FONT}/cinzel-latin.woff2); unicode-range: U+0000-00FF, U+2010-2027; }}
@font-face {{ font-family: Cinzel; font-weight: 700; src: url({FONT}/cinzel-latinext.woff2); unicode-range: U+0100-024F; }}
@font-face {{ font-family: Nunito; font-style: italic; font-weight: 800; src: url({FONT}/nunito-latin.woff2); unicode-range: U+0000-00FF, U+2010-2027; }}
@font-face {{ font-family: Nunito; font-style: italic; font-weight: 800; src: url({FONT}/nunito-latinext.woff2); unicode-range: U+0100-024F; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.alt {{ position: absolute; left: 70px; right: 70px; bottom: 300px; text-align: center; font-family: Nunito; font-style: italic;
       font-weight: 800; font-size: 54px; line-height: 1.3; color: #fff; text-shadow: 0 3px 0 #000, 0 0 18px rgba(0,0,0,.9); }}
.ust {{ position: absolute; top: 0; left: 0; right: 0; height: 640px; padding-top: 140px; text-align: center;
        background: linear-gradient(180deg, rgba(18,11,7,.92) 0%, rgba(18,11,7,.75) 60%, rgba(18,11,7,0) 100%); }}
.ust small {{ display: inline-block; background: #B2452E; color: #fff; font-family: Nunito; font-style: italic; font-weight: 800;
             font-size: 46px; padding: 12px 36px; border-radius: 40px; box-shadow: 0 6px 20px rgba(0,0,0,.5); }}
.ust h1 {{ font-family: Cinzel; font-style: normal; font-weight: 700; font-size: 96px; line-height: 1.05; color: #E8C987; margin-top: 24px;
          text-shadow: 0 6px 24px rgba(0,0,0,.9), 0 0 3px #000; }}
.kart {{ position: absolute; inset: 0; background: radial-gradient(circle at 50% 45%, #3A2416, #120B07 70%); text-align: center;
        padding-top: 640px; font-family: Nunito; font-style: italic; font-weight: 800; color: #F4EBD8; }}
.kart h1 {{ font-family: Cinzel; font-style: normal; font-weight: 700; font-size: 92px; color: #E8C987; line-height: 1.05; }}
.kart .r {{ display: inline-block; background: #B2452E; color: #fff; font-size: 50px; padding: 14px 40px; border-radius: 44px; margin-bottom: 50px; }}
.kart p {{ font-size: 50px; margin-top: 50px; line-height: 1.35; }}
'''


def html(govde):
    return f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{govde}</body></html>'


satirlar = [(k, v) for k, v in mod.LINES.items()]
sayfalar = []
for i, (k, v) in enumerate(satirlar):
    ust = ('<div class="ust"><small>1 DAKİKADA</small><h1>ZAMANIN<br>ECZACISI</h1></div>' if i == 0 else '')
    sayfalar.append((f'{T}/alt_{k}.html', f'{T}/alt_{k}.png', html(ust + f'<div class="alt">{v[2]}</div>')))
sayfalar.append((f'{T}/son.html', f'{T}/son.png', html(
    '<div class="kart"><div class="r">FİNAL SEZONU YAYINDA</div><h1>ZAMANIN<br>ECZACISI</h1>'
    '<p>Baştan izlemek için profile git<br>❤ Beğen · ➕ Takip et</p></div>')))
for h, _, icerik in sayfalar:
    open(h, 'w').write(icerik)
js = f'''const {{ chromium }} = require('playwright');
(async () => {{ const b = await chromium.launch(); const p = await b.newPage({{ viewport: {{ width: 1080, height: 1920 }} }});
for (const [h, o] of {json.dumps([(h, o) for h, o, _ in sayfalar])}) {{ await p.goto('file://' + h); await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(200); await p.screenshot({{ path: o, omitBackground: true }}); }}
await b.close(); }})();'''
open(f'{T}/cek.js', 'w').write(js)
subprocess.run(['node', f'{T}/cek.js'], check=True)

klipler, sesler, t = [], [], BAS
for k, v in satirlar:
    d = sure(os.path.join(SES, v[0])) + ARA
    sesler.append((os.path.join(SES, v[0]), t))
    kareler = mod.KARE[k]
    for j, img in enumerate(kareler):
        dd = d / len(kareler) + (BAS if (k == satirlar[0][0] and j == 0) else 0)
        n = max(1, round(dd * FPS))
        z0, z1 = (1.0, 1.08) if len(klipler) % 2 == 0 else (1.08, 1.0)
        out = f'{T}/klip{len(klipler):02d}.mp4'
        vf = (f"scale=1080:1920,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS}"
              f"[b];[b][1:v]overlay=0:0,format=yuv420p")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', str(FPS), '-i', os.path.join(KARE, img),
                        '-i', f'{T}/alt_{k}.png', '-filter_complex', vf, '-frames:v', str(n), '-c:v', 'libx264', '-preset', 'fast',
                        '-crf', '18', '-r', str(FPS), out], check=True)
        klipler.append(out)
    t += d
son = f'{T}/klip_son.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', str(FPS), '-i', f'{T}/son.png', '-vf',
                "zoompan=z='1+0.04*on/120':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920,format=yuv420p",
                '-frames:v', str(int(SON * FPS)), '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-r', str(FPS), son], check=True)
klipler.append(son)
toplam = t + SON
open(f'{T}/liste.txt', 'w').write(''.join(f"file '{k}'\n" for k in klipler))
sessiz = f'{T}/sessiz.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/liste.txt', '-c', 'copy', sessiz], check=True)

girdiler, filtre, etiket = ['-i', sessiz], [], []
for i, (f, at) in enumerate(sesler, 1):
    girdiler += ['-i', f]
    ms = int(at * 1000)
    filtre.append(f'[{i}:a]aresample=48000,highpass=f=70,adelay={ms}|{ms},volume=1.6[v{i}]')
    etiket.append(f'[v{i}]')
n = len(sesler) + 1
girdiler += ['-stream_loop', '-1', '-i', os.path.join(R, 'muzik.wav')]
filtre.append(f'[{n}:a]aresample=48000,volume=0.12,afade=t=in:d=1,afade=t=out:st={toplam - 2.5:.2f}:d=2.5[m]')
etiket.append('[m]')
filtre.append(f'{"".join(etiket)}amix=inputs={len(etiket)}:normalize=0:duration=longest,atrim=0:{toplam:.2f},'
              f'loudnorm=I=-16:TP=-1.5:LRA=11[a]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *girdiler, '-filter_complex', ';'.join(filtre), '-map', '0:v', '-map', '[a]',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', OUT], check=True)
print('HAZIR:', OUT, round(toplam, 1), 's')
