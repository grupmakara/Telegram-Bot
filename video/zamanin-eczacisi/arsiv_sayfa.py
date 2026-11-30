#!/usr/bin/env python3
"""Tüm dizi çıktılarını tek sayfada toplar: arsiv.html (Artifact olarak yayınlanır).
Bağlantılar GitHub'daki dosyalara gider. Kullanım: python3 arsiv_sayfa.py
"""
import ast, base64, json, os, re, subprocess

R = os.path.dirname(os.path.abspath(__file__))
REPO, DAL = 'grupmakara/Telegram-Bot', 'claude/video-editing-tools-setup-abuu1v'
YOL = 'video/zamanin-eczacisi'
GH = f'https://github.com/{REPO}/blob/{DAL}/{YOL}'


def sure(f):
    try:
        t = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                                 capture_output=True, text=True).stdout)
        return f'{int(t // 60)}:{int(t % 60):02d}'
    except ValueError:
        return ''


def kucuk(img, w=200):
    p = os.path.join(R, img)
    if not os.path.exists(p):
        return ''
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'scale={w}:-1', '-q:v', '6', '-f', 'mjpeg', '-'],
                         capture_output=True).stdout
    return 'data:image/jpeg;base64,' + base64.b64encode(out).decode()


# bölüm adları (story.py içindeki BOLUM sözlüğü)
src = open(os.path.join(R, 'story.py')).read()
node = next(n for n in ast.parse(src).body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'BOLUM')
AD = {k: v[0] for k, v in ast.literal_eval(node.value).items()}
AD.update({1: 'Yanlış Yüzyıl', 2: 'İlk Reçete'})

# yayın başlık/açıklama/etiket
md = open(os.path.join(R, 'TUM_BASLIK_ACIKLAMALAR.md')).read()
METIN = {}
for m in re.finditer(r'^### Bölüm (\d+)[^\n]*\n\*\*Başlık:\*\* ([^\n]+)\n\n\*\*Açıklama:\*\* ([^\n]+)\n\n(#[^\n]+)', md, re.M):
    METIN[int(m.group(1))] = dict(baslik=m.group(2).strip(), aciklama=m.group(3).strip(), etiket=m.group(4).strip())
EK = {}
for m in re.finditer(r'^### ([^\n]+?) · `([^`]+)`\n\*\*Başlık:\*\* ([^\n]+)\n\n\*\*Açıklama:\*\* ([^\n]+)\n\n(#[^\n]+)', md, re.M):
    EK[m.group(2)] = dict(ad=m.group(1).strip(), baslik=m.group(3).strip(), aciklama=m.group(4).strip(), etiket=m.group(5).strip())

log = os.path.join(R, 'uret_s2_gercekci.log')
S2_YENI = os.path.exists(log) and 'HEPSI BITTI' not in open(log).read()

KARE = {1: 'story/kare/ozet_b1b.png', 2: 'story/kare/ozet_b2b.png'}
FINAL = {8: '1. Sezon Finali', 16: '2. Sezon Finali', 24: 'Dizi Finali'}
bolumler = []
for e in range(1, 25):
    v = f'cikti/zamanin-eczacisi-bolum{e}.mp4'
    st = f'story/story-bolum{e}.png'
    ak = f'story/story-bolum{e}-aksam.png'
    bolumler.append(dict(
        no=e, ad=AD[e], sure=sure(os.path.join(R, v)), video=f'{GH}/{v}', indir=f'{GH}/{v}?raw=1',
        kare=kucuk(KARE.get(e, f'story/kare/bolum{e}.png')), final=FINAL.get(e, ''),
        story=f'{GH}/{st}' if os.path.exists(os.path.join(R, st)) else '',
        aksam=f'{GH}/{ak}' if os.path.exists(os.path.join(R, ak)) else '',
        yenileniyor=S2_YENI and 9 <= e <= 16, **METIN.get(e, {})))

ekler = []
for dosya, ad, kare in [
        ('zamanin-eczacisi-fragman-sezon2.mp4', '2. Sezon fragmanı', 'story/kare/bolum14.png'),
        ('zamanin-eczacisi-fragman-sezon3.mp4', 'Final Sezonu fragmanı', 'story/kare/bolum17.png'),
        ('zamanin-eczacisi-ozet1.mp4', '1 dakikada Zamanın Eczacısı', 'story/kare/ozet_b1a.png'),
        ('zamanin-eczacisi-duyuru8.mp4', '1. Sezon Finali duyurusu', 'story/kare/final8_sol.png'),
        ('zamanin-eczacisi-duyuru9.mp4', '2. Sezon duyurusu', 'story/kare/bolum10.png'),
        ('story-final-bolum8.mp4', 'Videolu story · 1. Sezon Finali', 'story/story-final-bolum8.png'),
        ('story-final-bolum16.mp4', 'Videolu story · 2. Sezon Finali', 'story/story-final-bolum16.png'),
        ('story-final-bolum24.mp4', 'Videolu story · Dizi Finali', 'story/story-final-bolum24.png')]:
    t = EK.get(dosya, {})
    ekler.append(dict(ad=ad, sure=sure(os.path.join(R, 'cikti', dosya)), video=f'{GH}/cikti/{dosya}',
                      indir=f'{GH}/cikti/{dosya}?raw=1', kare=kucuk(kare), baslik=t.get('baslik', ''),
                      aciklama=t.get('aciklama', ''), etiket=t.get('etiket', '')))

gorseller = []
for f in sorted(os.listdir(os.path.join(R, 'story')), key=lambda s: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', s)]):
    if f.endswith('.png') and (f.startswith('story-gun') or f.startswith('story-final') or f.startswith('poster')):
        ad = (f.replace('.png', '').replace('story-gun', 'Gün duyurusu · ').replace('story-final-bolum', 'Final afişi · Bölüm ')
              .replace('poster-bugun-bolum', 'Akış posteri · Bölüm '))
        gorseller.append(dict(ad=ad, link=f'{GH}/story/{f}'))

veri = dict(bolumler=bolumler, ekler=ekler, gorseller=gorseller, repo=f'https://github.com/{REPO}/tree/{DAL}/{YOL}',
            plan=f'{GH}/YAYIN_METINLERI.md', metin=f'{GH}/TUM_BASLIK_ACIKLAMALAR.md')
sablon = open(os.path.join(R, 'arsiv_sablon.html')).read()
open(os.path.join(R, 'arsiv.html'), 'w').write(sablon.replace('/*VERI*/null', json.dumps(veri, ensure_ascii=False)))
print('arsiv.html', round(os.path.getsize(os.path.join(R, 'arsiv.html')) / 1024), 'KB')
