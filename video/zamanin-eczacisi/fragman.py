#!/usr/bin/env python3
"""Sezon fragmanı (1080x1920): merak kartları (gümleme sesiyle) + bölümlerden kendi sesli kesitler + kapanış kartı.
Kullanım: python3 fragman.py sezon2
Sıra öğeleri: ('kart', metin, alt_metin, süre) veya ('kesit', bölüm_no, başlangıç_sn, süre)
"""
import json, os, subprocess, sys, tempfile

R = os.path.dirname(os.path.abspath(__file__))
FONT = f'file://{R}/sablon/fonts'
FPS = 30
AYAR = {
    'sezon2': dict(
        rozet='2. SEZON', cikti='cikti/zamanin-eczacisi-fragman-sezon2.mp4',
        son=('ZAMANIN<br>ECZACISI', '2. SEZON · YAKINDA', 'İlk bölümü kaçırmamak için<br>şimdi takip et!'),
        sira=[
            ('kart', 'Havan yeniden parladı...', '', 2.0),
            ('kesit', 9, 50.5, 1.9),          # Durun, Ahmet Efendi!
            ('kesit', 10, 51.25, 2.3),        # Kemal Bey! Beni duyuyor musunuz?
            ('kart', 'Bir mühür...', '', 1.4),
            ('kesit', 11, 57.25, 1.75),       # Bu mührü tanıyorum!
            ('kart', 'Bir kitap...', '', 1.4),
            ('kesit', 12, 108.1, 2.6),        # Bu resimdeki benim yüzüm!
            ('kart', 'Bir salgın...', '', 1.4),
            ('kesit', 13, 101.25, 2.4),       # Cadı bu! Vebayı o getirdi!
            ('kesit', 13, 110.5, 2.6),        # havan çatlıyor
            ('kart', 'Ve son bir geçit...', '', 1.6),
            ('kesit', 15, 106.05, 3.0),       # Baba! Baba, beni duyuyor musun?
            ('kesit', 16, 75.6, 4.6),         # Yüz can. Havan açılıyor! (+ parlama)
        ]),
    'sezon3': dict(
        rozet='FİNAL SEZONU', cikti='cikti/zamanin-eczacisi-fragman-sezon3.mp4',
        son=('ZAMANIN<br>ECZACISI', 'FİNAL SEZONU · YAKINDA', "Lokman'ın sırrını kaçırmamak için<br>şimdi takip et!"),
        sira=[
            ('kart', 'Havan yeni birini seçti...', '', 2.0),
            ('kesit', 17, 54.05, 2.55),       # dokunuş + parlama
            ('kesit', 17, 64.95, 2.0),        # Lokman mı? Ben Deniz'im!
            ('kesit', 18, 27.85, 3.6),        # Bu parlak taş konuşuyor!
            ('kart', 'Bir usta...', '', 1.4),
            ('kesit', 19, 43.85, 2.7),        # Ve o yolcu hiç dönmedi.
            ('kart', 'Bir kara gemi...', '', 1.4),
            ('kesit', 20, 56.05, 3.0),        # Kırk gün bekletmek mi? Asla!
            ('kart', 'Bir sır...', '', 1.4),
            ('kesit', 21, 55.15, 3.4),        # Bu çizgiler... aynı el!
            ('kart', 'Ve bir seçim...', '', 1.6),
            ('kesit', 23, 91.2, 3.5),         # Ya dönersem... bu kitap hiç yazılmayacak.
            ('kesit', 23, 105.5, 3.6),        # Sanırım ne yapmam gerektiğini biliyorum.
        ]),
}
CSS = f'''
@font-face {{ font-family: Cinzel; font-weight: 700; src: url({FONT}/cinzel-latin.woff2); unicode-range: U+0000-00FF, U+2010-2027; }}
@font-face {{ font-family: Cinzel; font-weight: 700; src: url({FONT}/cinzel-latinext.woff2); unicode-range: U+0100-024F; }}
@font-face {{ font-family: Nunito; font-style: italic; font-weight: 800; src: url({FONT}/nunito-latin.woff2); unicode-range: U+0000-00FF, U+2010-2027; }}
@font-face {{ font-family: Nunito; font-style: italic; font-weight: 800; src: url({FONT}/nunito-latinext.woff2); unicode-range: U+0100-024F; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.kart {{ position: absolute; inset: 0; background: radial-gradient(circle at 50% 50%, #2E1D12, #070403 72%); display: flex;
        flex-direction: column; align-items: center; justify-content: center; text-align: center; }}
.kart h1 {{ font-family: Cinzel; font-weight: 700; font-size: 96px; line-height: 1.1; color: #FFE7A8; padding: 0 60px;
           text-shadow: 0 0 40px rgba(255,211,106,.55), 0 4px 18px #000; }}
.kart h2 {{ font-family: Nunito; font-style: italic; font-weight: 800; font-size: 48px; color: #F4EBD8; margin-top: 30px; }}
.rozet {{ position: absolute; top: 70px; left: 0; right: 0; text-align: center; }}
.rozet span {{ display: inline-block; background: rgba(178,69,46,.92); color: #fff; font-family: Nunito; font-style: italic;
              font-weight: 800; font-size: 40px; padding: 10px 32px; border-radius: 36px; box-shadow: 0 6px 20px rgba(0,0,0,.5); }}
.son {{ position: absolute; inset: 0; background: radial-gradient(circle at 50% 45%, #3A2416, #090504 72%); text-align: center; padding-top: 520px; }}
.son h1 {{ font-family: Cinzel; font-weight: 700; font-size: 120px; line-height: 1.02; color: #E8C987; text-shadow: 0 0 40px rgba(255,211,106,.4); }}
.son .y {{ display: inline-block; margin-top: 50px; background: #B2452E; color: #fff; font-family: Nunito; font-style: italic;
          font-weight: 800; font-size: 56px; padding: 16px 46px; border-radius: 48px; }}
.son p {{ font-family: Nunito; font-style: italic; font-weight: 800; font-size: 54px; line-height: 1.35; color: #F4EBD8; margin-top: 80px; }}
.son .b {{ font-size: 46px; color: #FFD36A; margin-top: 40px; }}
'''


def html(g):
    return f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{g}</body></html>'


def ff(*a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)


a = AYAR[sys.argv[1]]
T = tempfile.mkdtemp(prefix='fragman-')
sayfalar = [(f'{T}/rozet.html', f'{T}/rozet.png', html(f'<div class="rozet"><span>ZAMANIN ECZACISI · {a["rozet"]}</span></div>'))]
for i, o in enumerate(a['sira']):
    if o[0] == 'kart':
        alt = f'<h2>{o[2]}</h2>' if o[2] else ''
        sayfalar.append((f'{T}/k{i}.html', f'{T}/k{i}.png', html(f'<div class="kart"><h1>{o[1]}</h1>{alt}</div>')))
b, y, p = a['son']
sayfalar.append((f'{T}/son.html', f'{T}/son.png', html(f'<div class="son"><h1>{b}</h1><div class="y">{y}</div><p>{p}</p>'
                                                       f'<p class="b">❤ Beğen · ➕ Takip et · 🔔</p></div>')))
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
BOOM = "aevalsrc='0.9*sin(2*PI*(38+60*exp(-t*6))*t)*exp(-t*3.2)+0.25*(random(0)*2-1)*exp(-t*18)':d={d}:s=48000"
parcalar = []
for i, o in enumerate(a['sira']):
    out = f'{T}/p{i:02d}.mp4'
    if o[0] == 'kart':
        d = o[3]
        n = int(d * FPS)
        ff('-loop', '1', '-framerate', str(FPS), '-i', f'{T}/k{i}.png', '-f', 'lavfi', '-i', BOOM.format(d=d),
           '-filter_complex', f"[0:v]zoompan=z='1.08-0.08*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS},"
           f"fade=t=in:d=0.15,fade=t=out:st={d - 0.15:.2f}:d=0.15[v];[1:a]volume=0.8,aformat=channel_layouts=stereo[a]",
           '-map', '[v]', '-map', '[a]', '-frames:v', str(n), *V, *A, '-t', str(d), out)
    else:
        _, e, bas, d = o
        ff('-ss', str(bas), '-t', str(d), '-i', os.path.join(R, f'cikti/zamanin-eczacisi-bolum{e}.mp4'), '-i', f'{T}/rozet.png',
           '-filter_complex', f'[0:v][1:v]overlay=0:0[v];[0:a]afade=t=in:d=0.08,afade=t=out:st={d - 0.15:.2f}:d=0.15[a]',
           '-map', '[v]', '-map', '[a]', *V, *A, out)
    parcalar.append(out)
d = 4.5
ff('-loop', '1', '-framerate', str(FPS), '-i', f'{T}/son.png', '-f', 'lavfi', '-i', BOOM.format(d=2.5),
   '-filter_complex', f"[0:v]zoompan=z='1+0.04*on/{int(d * FPS)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS},"
   f"fade=t=in:d=0.3[v];[1:a]volume=0.9,apad=whole_dur={d},aformat=channel_layouts=stereo[a]",
   '-map', '[v]', '-map', '[a]', '-frames:v', str(int(d * FPS)), *V, *A, '-t', str(d), f'{T}/pson.mp4')
parcalar.append(f'{T}/pson.mp4')
open(f'{T}/liste.txt', 'w').write(''.join(f"file '{p}'\n" for p in parcalar))
ff('-f', 'concat', '-safe', '0', '-i', f'{T}/liste.txt', *V, *A, f'{T}/ham.mp4')
toplam = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{T}/ham.mp4'],
                              capture_output=True, text=True).stdout)
ff('-i', f'{T}/ham.mp4', '-stream_loop', '-1', '-i', os.path.join(R, 'muzik.wav'),
   '-filter_complex', f'[1:a]aresample=48000,volume=0.14,afade=t=in:d=0.8,afade=t=out:st={toplam - 2:.2f}:d=2[m];'
   f'[0:a][m]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-15:TP=-1.5[a]',
   '-map', '0:v', '-map', '[a]', '-c:v', 'copy', *A, '-movflags', '+faststart', os.path.join(R, a['cikti']))
print('HAZIR:', a['cikti'], round(toplam, 1), 's')
