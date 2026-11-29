"""Duyuru: 2. sezon başlıyor (karakterler takipçilere sesleniyor)"""
OUT = 'projeduyuru9'
TITLE = ('YENİ SEZON', 'İki Dünya, Tek Havan', '2. SEZON BAŞLIYOR')
HOOK = ('Onlar geri döndü!', '<b>2. sezon</b> başlıyor...')
END = ('2. Sezon başlıyor!', 'Bölüm 9 · Şifahane')
CTA = True
LINES = {
    'l1': ('d9_l1.wav', 'ayse', 'Merhaba! Yine biz! İkinci sezon başlıyor!', 3.2, 0.7, 'excited, cheerful, waving'),
    'l2': ('d9_l2.wav', 'ayseg', 'Bu sezon ben de iki bin yirmi altıda can kurtaracağım!', 3.8, 0.6, 'proud, cheerful'),
    'l3': ('d9_l3.wav', 'kemal', 'Ben de Kemal Bey. Bu eczanenin sahibiyim. Yalnız bu kızda bir tuhaflık var...', 5.0, 0.5, 'friendly, suspicious, smiling'),
    'l4': ('d9_l4.wav', 'ayseg', 'Hiç de tuhaf değilim, Kemal Bey!', 2.2, 0.6, 'laughing, playful'),
    'l5': ('d9_l5.wav', 'hekim', 'Ben de artık Elif\'in yanındayım. Şifahanemiz açılıyor!', 3.6, 0.6, 'proud, warm'),
    'l6': ('d9_l6.wav', 'ayse', 'Yeni hastalıklar, eski sırlar... Ve havanın dibinde gizemli bir mühür.', 4.6, 0.6, 'mysterious, quiet'),
    'l7': ('d9_l7.wav', 'ayse', 'Sizce havanı kim bıraktı? Tahminlerinizi yorumlara yazın!', 3.6, 0.6, 'curious, playful'),
    'l8': ('d9_l8.wav', 'ayseg', 'Yeni bölümleri kaçırmamak için takip etmeyi unutmayın. Görüşürüz!', 4.0, 0.6, 'cheerful, inviting'),
}
SPLITS = {}


def plan(add, S):
    shopm = ('shop', {'mortar': True})
    ph = ('pharmacy', {})
    Ac = lambda **o: S.C('ayse', 560, 1650, **o)
    A = lambda **o: S.C('ayse', 800, 1650, **o)
    G = lambda **o: S.C('ayseg', 780, 1420, **o)
    Gc = lambda **o: S.C('ayseg', 560, 1420, **o)
    K = lambda **o: S.C('kemal', 300, 1760, 0.95, **o)
    Hk = lambda **o: S.C('hekim', 250, 1820, 0.95, **o)
    add('kanca', 'stage', 'l1', bg=shopm, hook=True, cam=S.close(Ac(), 2.3, 2.6), chars=[Ac(brow='happy', mouth='smirk', wave=True)])
    add('e2', 'stage', 'l2', bg=ph, cam=((2.2, 560, 1080), (2.4, 560, 1080)), chars=[Gc(brow='happy', mouth='smirk', wave=True)])
    add('baslik', 'title', dur=2.2)
    add('e3', 'stage', 'l3', bg=ph, cam=S.close(K(), 2.2, 2.5), chars=[K(brow='smug', wave=True), G()])
    add('e4', 'stage', 'l4', bg=ph, cam=((1.2, 520, 1250), (1.3, 540, 1250)), chars=[K(brow='happy'), G(brow='happy', mouth='o')])
    add('s5', 'stage', 'l5', bg=shopm, cam=S.close(Hk(), 2.3, 2.5), chars=[Hk(brow='happy', wave=True), A(brow='happy')])
    add('m6', 'mortar', 'l6', zoom=(1.0, 1.4), old=True)
    add('b7', 'stage', 'l7', bg=shopm, cam=S.close(Ac(), 2.4, 2.7), chars=[Ac(brow='confused', mouth='smirk', point=True)])
    add('e8', 'stage', 'l8', bg=ph, cam=((2.2, 560, 1080), (2.4, 560, 1080)), chars=[Gc(brow='happy', mouth='smirk', wave=True)])
    add('son', 'end', dur=5.2)
