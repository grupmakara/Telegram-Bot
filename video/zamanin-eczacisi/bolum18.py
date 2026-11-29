"""Bölüm 18 - 1565"""
OUT = 'proje18'
TITLE = ('BÖLÜM 18', '1565', 'FİNAL SEZONU')
HOOK = ('Telefon yok, ilaç yok...', 'Deniz bir çocuğu <b>tuz ve şekerle</b> kurtarabilir mi?')
END = ('Sizce Hızır Usta neyi biliyor? Yorumlara yazın!', 'Bölüm 19 yakında...')
HOOK_CUT = ('l2', 'Ama', 'h0', 'until')
CTA = True
LINES = {
    'h0': ('b18_h0.wav', 'lokman', 'Nefes alıyorum.', 1.4),
    'l1': ('b18_l1.wav', 'ayseg', 'Deniz, sakin ol. Ben de oradaydım. Önce derin bir nefes al.', 4.0, 0.5, 'calm, reassuring, whispering'),
    'l2': ('b18_l2.wav', 'lokman', 'Nefes alıyorum. Ama burada telefon yok, internet yok, ilaç yok!', 4.2, 0.7, 'panicked, whispering'),
    'l3': ('b18_l3.wav', 'ayseg', 'Bilgin var. Bu yeter. Ve ustana güven.', 2.8, 0.5, 'firm, warm, whispering'),
    'l4': ('b18_l4.wav', 'kemal', 'Deniz, oğlum, neden telefona bağırıyorsun?', 3.0, 0.5, 'puzzled, worried'),
    'l5': ('b18_l5.wav', 'deniz', 'Bu parlak taş konuşuyor! İçinde küçücük insanlar var!', 3.6, 0.7, 'scared, amazed'),
    'l6': ('b18_l6.wav', 'kemal', 'O bir telefon, evladım... Elif! Gel bak şu çocuğa!', 3.6, 0.6, 'confused, calling out'),
    'l7': ('b18_l7.wav', 'ayseg', 'Kemal Bey... Bu Deniz değil. Bu, gerçek Lokman.', 3.4, 0.5, 'serious, quiet, slow'),
    'l7b': ('b18_l7b.wav', 'deniz', 'Evet! Adım Lokman. Bin beş yüz altmış beşten geldim. Burada herkes ışıkla yazı yazıyor!', 5.6, 0.6, 'amazed, excited, naive'),
    'l7c': ('b18_l7c.wav', 'kemal', 'Allah\'ım... Dedemin anlattığı masal... Gerçekmiş.', 3.4, 0.5, 'stunned, slow, quiet'),
    'l8': ('b18_l8.wav', 'fatma', 'Usta! Oğlum üç gündür ishal. Gözleri çöktü, ağlarken gözyaşı bile akmıyor!', 5.0, 0.7, 'desperate, crying'),
    'l9': ('b18_l9.wav', 'hizir', 'Bu çocuk kurumuş, kızım. Elimden bir şey gelmez...', 3.4, 0.5, 'sad, resigned, slow'),
    'l10': ('b18_l10.wav', 'lokman', 'Gelir, usta! Bir testi kaynamış, soğumuş su. Yarım kaşık tuz, altı kaşık şeker.', 5.2, 0.6, 'determined, fast'),
    'l11': ('b18_l11.wav', 'lokman', 'Yudum yudum içirin. Her ishalden sonra bir bardak daha. Durmadan.', 4.2, 0.5, 'calm, instructing'),
    'l12': ('b18_l12.wav', 'hizir', 'Bunu nereden öğrendin, evlat? Bunu ben bile bilmem.', 3.4, 0.5, 'surprised, suspicious'),
    'l13': ('b18_l13.wav', 'lokman', 'Okulda... Şey, bir kitapta okudum, usta.', 2.8, 0.5, 'nervous, hesitant'),
    'l14': ('b18_l14.wav', 'fatma', 'Usta! Gözlerini açtı! Su istiyor, ağlıyor... Gözyaşı akıyor!', 4.2, 0.7, 'crying with joy'),
    'l15': ('b18_l15.wav', 'hizir', 'Lokman... Sen dün gece yatan çırağım değilsin.', 3.4, 0.5, 'slow, suspicious, quiet'),
    'l16': ('b18_l16.wav', 'hizir', 'Ama korkma. Bu havan... benden öncekini de seçmişti.', 4.0, 0.5, 'mysterious, slow, gentle'),
    'l17': ('b18_l17.wav', 'lokman', 'Elif abla, ustam bir şey biliyor. Havanın benden önce birini daha seçtiğini söyledi.', 5.2, 0.6, 'whispering, excited, mysterious'),
    'l18': ('b18_l18.wav', 'ayseg', 'Senden önce mi? Yani Lokman Efendi\'den önce de biri mi vardı?', 4.0, 0.6, 'whispering, puzzled'),
}
SPLITS = {'l10': ('Yarım', 0.55), 'l2': ('Ama', 0.3)}


def plan(add, S):
    ph = ('pharmacy', {})
    shopm = ('shop', {'mortar': True})
    day = ('room', {'time': 'dawn'})
    G = lambda **o: S.C('ayseg', 780, 1420, **o)
    Gc = lambda **o: S.C('ayseg', 560, 1420, **o)
    K = lambda **o: S.C('kemal', 300, 1760, 0.95, **o)
    D = lambda **o: S.C('deniz', 780, 1760, 0.95, **o)
    L = lambda **o: S.C('lokman', 780, 1780, 0.95, **o)
    Lc = lambda **o: S.C('lokman', 540, 1780, 0.95, **o)
    Lr = lambda **o: S.C('lokman', 880, 1800, 0.85, **o)
    Hz = lambda **o: S.C('hizir', 280, 1800, 0.95, **o)
    F = lambda **o: S.C('fatma', 190, 1560, 0.95, **o)
    M = lambda **o: S.C('mehmet', 640, 1420, **o)
    add('kanca', 'stage', 'h0', extra=0.4, bg=shopm, hook=True, cam=S.close(Lc(), 2.4, 2.8), chars=[Lc(brow='worried', shock=True)])
    add('baslik', 'title', dur=1.9)
    add('ozet', 'black', dur=3.8, text='Önceki bölümde...', sub="Deniz havana dokundu ve 1565'te genç çırak Lokman'ın bedeninde uyandı.")
    add('m1', 'mortar', 'l1', zoom=(1.0, 1.2), old=True)
    add('s2', 'stage', 'l2', bg=shopm, cam=S.close(Lc(), 2.4, 2.7), chars=[Lc(brow='worried', arm=-25)])
    add('e3', 'stage', 'l3', bg=ph, cam=((2.3, 560, 1080), (2.5, 560, 1080)), chars=[Gc(brow='determined', mouth='flat')])
    add('yer', 'black', dur=1.6, text='2026')
    add('e4', 'stage', 'l4', bg=ph, cam=S.close(K(), 2.2, 2.4), chars=[K(brow='confused'), D()])
    add('e5', 'stage', 'l5', bg=ph, cam=S.close(D(), 2.3, 2.6), chars=[K(), D(brow='surprised', shock=True, point=True)])
    add('e6', 'stage', 'l6', bg=ph, cam=((1.2, 520, 1250), (1.3, 500, 1250)), chars=[K(brow='worried', wave=True), D(brow='surprised')])
    add('e7', 'stage', 'l7', extra=0.5, bg=ph, cam=((1.2, 540, 1250), (1.35, 540, 1200)), chars=[K(brow='surprised'), D(brow='worried')])
    add('e7b', 'stage', 'l7b', bg=ph, cam=S.close(D(), 2.3, 2.6), chars=[K(), D(brow='happy', wave=True)])
    add('e7c', 'stage', 'l7c', extra=0.4, bg=ph, cam=S.close(K(), 2.3, 2.7), chars=[K(brow='surprised'), D()])
    add('yer2', 'black', dur=1.6, text='1565')
    add('r8', 'stage', 'l8', bg=day, cam=S.close(F(), 2.3, 2.6), chars=[F(brow='worried', mouth='o'), M(), Lr()])
    add('r9', 'stage', 'l9', bg=day, cam=((1.0, 540, 960), (1.1, 540, 1050)), chars=[F(brow='worried', mouth='flat'), M()])
    add('r10a', 'stage', 'l10', 'a', bg=day, cam=S.close(Lr(), 2.3, 2.6), chars=[F(), M(), Lr(brow='determined', point=True)])
    add('r10b', 'jars', 'l10', 'b', labels=True)
    add('r11', 'stage', 'l11', bg=day, cam=((1.1, 640, 1200), (1.25, 640, 1250)), chars=[F(brow='worried'), M(), Lr(brow='determined')])
    add('s12', 'stage', 'l12', bg=shopm, cam=S.close(Hz(), 2.2, 2.5), chars=[Hz(brow='surprised'), L()])
    add('s13', 'stage', 'l13', bg=shopm, cam=S.close(L(), 2.3, 2.6), chars=[Hz(), L(brow='worried')])
    add('aksam', 'black', dur=1.8, text='Akşam...')
    add('r14', 'stage', 'l14', bg=day, cam=((1.0, 540, 960), (1.15, 600, 1150)), chars=[F(brow='happy'), M(sick=False, eyes='open', mouth='smile'), Lr(brow='happy')])
    add('s15', 'stage', 'l15', extra=0.4, bg=shopm, cam=S.close(Hz(), 2.3, 2.7), chars=[Hz(brow='worried'), L(brow='surprised')])
    add('s16', 'stage', 'l16', extra=0.8, bg=shopm, cam=((1.2, 540, 1300), (1.45, 540, 1250)), chars=[Hz(brow='neutral', point=True), L(eyes='wide', brow='surprised', shock=True)])
    add('gece', 'black', dur=1.8, text='O gece...')
    add('m17', 'mortar', 'l17', zoom=(1.0, 1.25), old=True, touch=True)
    add('e18', 'stage', 'l18', extra=0.4, bg=ph, cam=((2.3, 560, 1080), (2.6, 560, 1080)), chars=[Gc(eyes='wide', brow='confused', mouth='o')])
    add('ipucu', 'black', dur=4.2, text='İpucu #2', sub="Havan, Hızır Usta'dan önce de birini seçmişti...")
    add('bilgi', 'black', dur=4.5, text='Gerçek bilgi', sub='İshalde en büyük tehlike sıvı kaybıdır. Ağızdan sıvı tedavisi hayat kurtarır. Çocuklarda mutlaka doktora başvurun.')
    add('son', 'end', dur=5.2)
