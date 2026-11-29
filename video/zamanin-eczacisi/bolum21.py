"""Bölüm 21 - İki Lokman"""
OUT = 'proje21'
TITLE = ('BÖLÜM 21', 'İki Lokman', 'FİNAL SEZONU')
HOOK = ('Kitaptaki resmi kim çizdi?', 'Elif <b>o eli</b> tanıdı!')
END = ('Sizce gerçek Lokman 2026\'da kalmalı mı? Yorumlara yazın!', 'Bölüm 22 yakında...')
HOOK_CUT = ('l9', 'Bu', 'h0', 'from')
CTA = True
LINES = {
    'h0': ('b21_h0.wav', 'ayseg', 'Bu çizgiler... aynı el!', 2.0),
    'l1': ('b21_l1.wav', 'deniz', 'Elif Hanım, okumayı öğrendim! Bu harflerle! Bakın, ilaç kutusunu okuyorum: günde iki kez, tok karnına.', 6.2, 0.7, 'proud, excited'),
    'l2': ('b21_l2.wav', 'ayseg', 'Bir haftada mı? Lokman, sen inanılmazsın.', 2.8, 0.6, 'amazed, warm'),
    'l3': ('b21_l3.wav', 'deniz', 'Burada çocuklar çiçek hastalığından ölmüyor. Aşı diye bir şey var. Ben... ben buraya ait olduğumu hissediyorum.', 6.6, 0.5, 'emotional, quiet, sincere'),
    'l4': ('b21_l4.wav', 'kemal', 'Ama evladım... Sen burada kalırsan, benim torunum orada kalır.', 4.0, 0.5, 'sad, worried, slow'),
    'l5': ('b21_l5.wav', 'deniz', 'Biliyorum, Kemal Bey. Affedin beni. Ama orada beni bekleyen kimse yok. Ustam yaşlı, ailem yok.', 6.0, 0.5, 'sad, apologetic'),
    'l6': ('b21_l6.wav', 'kemal', 'Deniz\'in çizim defteri burada kaldı. Her gün açıp bakıyorum.', 3.8, 0.5, 'sad, quiet, longing'),
    'l7': ('b21_l7.wav', 'ayseg', 'Deniz çizim de mi yapıyordu? Bakabilir miyim?', 3.0, 0.5, 'curious, gentle'),
    'l8': ('b21_l8.wav', 'ayseg', 'Bu yüz kıvrımları, bu gölgeler... Kemal Bey, dedenizin kitabını getirin. Son sayfayı açın.', 5.6, 0.6, 'focused, urgent, quiet'),
    'l9': ('b21_l9.wav', 'ayseg', 'Bu çizgiler... aynı el! Kitaptaki benim resmimi... Deniz çizmiş!', 4.2, 0.8, 'shocked, whispering, realization'),
    'l10': ('b21_l10.wav', 'hizir', 'Lokman, kırk günün yirmisi geçti. Ama halk ellerini yıkamak için kül bile bulamıyor.', 5.0, 0.6, 'worried, tired'),
    'l11': ('b21_l11.wav', 'lokman', 'O zaman sabun yapalım, usta! Kül suyu ve zeytinyağı. Kaynatıp soğutunca sabun olur.', 5.4, 0.7, 'excited, determined'),
    'l12': ('b21_l12.wav', 'fatma', 'Bütün mahalle kazan kurdu! Çocuklar bile ellerini köpürterek yıkıyor!', 4.2, 0.7, 'happy, proud'),
    'l13': ('b21_l13.wav', 'hizir', 'Akşamları ne yazıp duruyorsun öyle, evlat?', 2.8, 0.5, 'curious, gentle'),
    'l14': ('b21_l14.wav', 'lokman', 'Bir şifa defteri, usta. Ne biliyorsam yazıyorum. Gelecekte biri okusun diye.', 4.8, 0.5, 'thoughtful, warm'),
    'l15': ('b21_l15.wav', 'lokman', 'Elif abla, bir defter tutmaya başladım. Bitkiler, hastalıklar, sabun... Her şeyi yazıyorum.', 5.4, 0.5, 'whispering, proud'),
    'l16': ('b21_l16.wav', 'ayseg', 'Deniz... O defter... Sanırım ben onu okudum. Yüz yıl sonra.', 4.4, 0.6, 'whispering, emotional, slow'),
}
SPLITS = {'l3': ('Ben', 0.62), 'l11': ('Kaynatıp', 0.6)}


def plan(add, S):
    ph = ('pharmacy', {})
    shopm = ('shop', {'mortar': True})
    st = ('street', {'fountain': True})
    G = lambda **o: S.C('ayseg', 780, 1420, **o)
    Gc = lambda **o: S.C('ayseg', 560, 1420, **o)
    K = lambda **o: S.C('kemal', 300, 1760, 0.95, **o)
    D = lambda **o: S.C('deniz', 300, 1760, 0.95, **o)
    L = lambda **o: S.C('lokman', 780, 1780, 0.95, **o)
    Ls = lambda **o: S.C('lokman', 760, 1760, 0.95, **o)
    Hz = lambda **o: S.C('hizir', 280, 1800, 0.95, **o)
    F = lambda **o: S.C('fatma', 250, 1700, 0.95, **o)
    add('kanca', 'stage', 'h0', extra=0.4, bg=ph, hook=True, cam=((2.4, 560, 1080), (2.9, 560, 1080)), chars=[Gc(eyes='wide', brow='surprised', mouth='o', shock=True)])
    add('baslik', 'title', dur=1.9)
    add('ozet', 'black', dur=3.8, text='Önceki bölümde...', sub="Elif fark etti: 1665'teki veba uyarısını yazan Lokman... şimdi Deniz.")
    add('yer', 'black', dur=1.6, text='2026')
    add('e1', 'stage', 'l1', bg=ph, cam=S.close(D(), 2.2, 2.5), chars=[D(brow='happy', point=True), G()])
    add('e2', 'stage', 'l2', bg=ph, cam=S.close(G(), 2.4, 2.6), chars=[D(), G(brow='happy', mouth='smirk')])
    add('e3a', 'stage', 'l3', 'a', bg=ph, cam=S.close(D(), 2.3, 2.5), chars=[D(brow='happy'), G()])
    add('e3b', 'stage', 'l3', 'b', bg=ph, cam=S.close(D(), 2.5, 2.8), chars=[D(brow='worried'), G()])
    add('e4', 'stage', 'l4', bg=ph, cam=S.close(K(), 2.2, 2.5), chars=[K(brow='worried'), G()])
    add('e5', 'stage', 'l5', bg=ph, cam=S.close(D(), 2.3, 2.6), chars=[D(brow='worried'), G(brow='worried')])
    add('sonra', 'black', dur=1.6, text='Akşam...')
    add('e6', 'stage', 'l6', bg=ph, cam=S.close(K(), 2.3, 2.6), chars=[K(brow='worried'), G()])
    add('e7', 'stage', 'l7', bg=ph, cam=S.close(G(), 2.4, 2.6), chars=[K(), G(brow='confused', mouth='flat')])
    add('e8', 'stage', 'l8', bg=ph, cam=((2.3, 760, 1100), (2.6, 760, 1100)), chars=[K(), G(brow='determined', mouth='flat')])
    add('e9', 'stage', 'l9', extra=0.6, bg=ph, cam=S.close(G(), 2.6, 3.1), chars=[K(brow='surprised'), G(eyes='wide', brow='surprised', mouth='o', shock=True)])
    add('yer2', 'black', dur=1.6, text='1565')
    add('s10', 'stage', 'l10', bg=shopm, cam=S.close(Hz(), 2.2, 2.5), chars=[Hz(brow='worried'), L()])
    add('s11a', 'stage', 'l11', 'a', bg=shopm, cam=S.close(L(), 2.4, 2.6), chars=[Hz(), L(brow='happy', point=True)])
    add('s11b', 'jars', 'l11', 'b')
    add('t12', 'stage', 'l12', bg=st, cam=((1.2, 520, 1250), (1.35, 480, 1250)), chars=[F(brow='happy', wave=True), Ls(brow='happy')])
    add('s13', 'stage', 'l13', bg=shopm, cam=S.close(Hz(), 2.2, 2.4), chars=[Hz(brow='confused'), L()])
    add('s14', 'stage', 'l14', bg=shopm, cam=S.close(L(), 2.4, 2.6), chars=[Hz(), L(brow='happy', mouth='smirk')])
    add('gece', 'black', dur=1.8, text='O gece...')
    add('m15', 'mortar', 'l15', zoom=(1.0, 1.25), old=True, touch=True)
    add('e16', 'stage', 'l16', extra=0.6, bg=ph, cam=((2.4, 560, 1080), (2.8, 560, 1080)), chars=[Gc(eyes='wide', brow='worried', mouth='o')])
    add('ipucu', 'black', dur=4.2, text='İpucu #5', sub='Kitaptaki resmi çizen el... Deniz\'in eli. Ve kitabın kendisi... Deniz\'in şifa defteri.')
    add('bilgi', 'black', dur=4.5, text='Gerçek bilgi', sub='Elleri sabunla en az 20 saniye yıkamak, birçok bulaşıcı hastalığın yayılmasını büyük ölçüde azaltır.')
    add('son', 'end', dur=5.2)
