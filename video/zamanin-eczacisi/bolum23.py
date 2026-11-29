"""Bölüm 23 - Seçim"""
OUT = 'proje23'
TITLE = ('BÖLÜM 23', 'Seçim', 'FİNAL SEZONU')
HOOK = ('Havan son kez açılacak...', 'Deniz <b>dönecek mi, kalacak mı?</b>')
END = ('Siz olsanız ne seçerdiniz? Yorumlara yazın!', 'Dizi finali yakında...')
HOOK_CUT = ('l14', 'Eğer', 'h0', 'until')
CTA = True
LINES = {
    'h0': ('b23_h0.wav', 'lokman', 'Ya dönersem... bu kitap hiç yazılmayacak.', 2.8),
    'l1': ('b23_l1.wav', 'fatma', 'Lokman Efendi! Kapıda yine kuyruk var. Herkes seni soruyor.', 3.8, 0.6, 'warm, respectful'),
    'l2': ('b23_l2.wav', 'lokman', 'Lokman Efendi mi? Daha dün çıraktım, Fatma Hanım.', 3.2, 0.5, 'surprised, humble'),
    'l3': ('b23_l3.wav', 'kadi', 'Evlat, Hızır Usta\'nın dükkânı artık senin. Bu şehrin bir attara ihtiyacı var.', 4.8, 0.5, 'solemn, warm'),
    'l4': ('b23_l4.wav', 'ayseg', 'Deniz, dolunay üç gün sonra. Havan son kez açılacak. Sonra sonsuza dek kapanır.', 5.2, 0.6, 'whispering, serious'),
    'l5': ('b23_l5.wav', 'ayseg', 'Dönmek için ikinizin de aynı anda havana dokunması gerek. Sen ve gerçek Lokman.', 5.0, 0.5, 'whispering, slow'),
    'l6': ('b23_l6.wav', 'deniz', 'Ben burada kalmak istiyorum, Elif Hanım. Ama Deniz ailesine kavuşsun diye... gerekirse dönerim.', 5.8, 0.5, 'sad, brave, sincere'),
    'l7': ('b23_l7.wav', 'kemal', 'Lokman evladım... Bu fedakârlığı yapma.', 2.8, 0.5, 'emotional, slow'),
    'l8': ('b23_l8.wav', 'kemal', 'Elif, torunuma söyle: Ne seçerse seçsin, onunla gurur duyuyorum.', 4.4, 0.5, 'emotional, proud, crying softly'),
    'l8b': ('b23_l8b.wav', 'deniz', 'Kemal Bey... Sizden çok şey öğrendim. Burası benim de evim oldu.', 4.2, 0.5, 'emotional, grateful, quiet'),
    'l9': ('b23_l9.wav', 'lokman', 'Dedem öyle mi dedi? Gurur duyuyor mu?', 2.8, 0.6, 'emotional, crying softly, whispering'),
    'l10': ('b23_l10.wav', 'lokman', 'Elif abla... Şu kitap. Senin okuduğun Lokman kitabı. Son sayfada senin resmin vardı, değil mi?', 5.8, 0.5, 'whispering, thoughtful, slow'),
    'l11': ('b23_l11.wav', 'ayseg', 'Evet. Beyaz önlüklü bir kız. Benim yüzüm.', 3.0, 0.5, 'whispering, quiet'),
    'l12': ('b23_l12.wav', 'lokman', 'Ama ben o resmi henüz çizmedim. O mektubu henüz yazmadım. O mührü henüz yapmadım.', 5.4, 0.6, 'whispering, realization, slow'),
    'l13': ('b23_l13.wav', 'ayseg', 'Deniz... Ne demek istiyorsun?', 2.4, 0.6, 'whispering, worried'),
    'l14': ('b23_l14.wav', 'lokman', 'Ya dönersem... bu kitap hiç yazılmayacak. Eğer kitap yazılmazsa, sen bin altı yüz altmış beşte vebayı durduramazsın.', 7.0, 0.6, 'whispering, shocked, slow'),
    'l15': ('b23_l15.wav', 'lokman', 'Ayşe, Mehmet, o yüz can... Hepsi benim burada kalmama bağlı.', 4.4, 0.6, 'whispering, emotional'),
    'l16': ('b23_l16.wav', 'lokman', 'Elif abla... Sanırım ne yapmam gerektiğini biliyorum.', 3.6, 0.5, 'whispering, calm, determined'),
}
SPLITS = {'l14': ('Eğer', 0.38), 'l5': ('Sen', 0.75)}


def plan(add, S):
    ph = ('pharmacy', {})
    shopm = ('shop', {'mortar': True})
    night = ('room', {'time': 'night'})
    Gc = lambda **o: S.C('ayseg', 560, 1420, **o)
    G = lambda **o: S.C('ayseg', 780, 1420, **o)
    K = lambda **o: S.C('kemal', 300, 1760, 0.95, **o)
    D = lambda **o: S.C('deniz', 300, 1760, 0.95, **o)
    L = lambda **o: S.C('lokman', 780, 1780, 0.95, **o)
    Lc = lambda **o: S.C('lokman', 540, 1780, 0.95, **o)
    F = lambda **o: S.C('fatma', 220, 1700, 0.95, **o)
    Kd = lambda **o: S.C('kadi', 300, 1800, 0.9, **o)
    add('kanca', 'stage', 'h0', extra=0.4, bg=shopm, hook=True, cam=S.close(Lc(), 2.4, 2.9), chars=[Lc(brow='worried', shock=True)])
    add('baslik', 'title', dur=1.9)
    add('ozet', 'black', dur=3.8, text='Önceki bölümde...', sub="Hızır Usta havanı Deniz'e bıraktı. Ve havan yeniden kırmızı parladı.")
    add('gun', 'black', dur=1.8, text='Üç gün sonra...')
    add('s1', 'stage', 'l1', bg=shopm, cam=((1.2, 520, 1300), (1.3, 500, 1280)), chars=[F(brow='happy', wave=True), L()])
    add('s2', 'stage', 'l2', bg=shopm, cam=S.close(L(), 2.4, 2.6), chars=[F(), L(brow='surprised')])
    add('s3', 'stage', 'l3', bg=shopm, cam=((1.2, 520, 1300), (1.35, 480, 1300)), chars=[Kd(brow='happy', point=True), L(brow='surprised')])
    add('gece', 'black', dur=1.8, text='O gece...')
    add('eo', 'stage', dur=2.6, bg=ph, cam=((1.0, 540, 960), (1.06, 540, 1000)), chars=[])
    add('m4', 'mortar', 'l4', zoom=(1.0, 1.2), color='#FF4A3D')
    add('e5', 'stage', 'l5', bg=ph, cam=((2.3, 560, 1080), (2.5, 560, 1080)), chars=[Gc(brow='worried', mouth='flat')])
    add('e6', 'stage', 'l6', bg=ph, cam=S.close(D(), 2.3, 2.6), chars=[D(brow='worried'), G()])
    add('e7', 'stage', 'l7', bg=ph, cam=S.close(K(), 2.3, 2.5), chars=[K(brow='worried'), G()])
    add('e8', 'stage', 'l8', extra=0.4, bg=ph, cam=S.close(K(), 2.4, 2.7), chars=[K(brow='happy'), G(brow='worried')])
    add('e8b', 'stage', 'l8b', bg=ph, cam=S.close(D(), 2.3, 2.6), chars=[D(brow='happy'), G()])
    add('m9', 'mortar', 'l9', zoom=(1.0, 1.2), old=True, color='#FF4A3D')
    add('s10', 'stage', 'l10', bg=shopm, cam=S.close(Lc(), 2.4, 2.6), chars=[Lc(brow='confused')])
    add('e11', 'stage', 'l11', bg=ph, cam=((2.3, 560, 1080), (2.5, 560, 1080)), chars=[Gc(brow='confused', mouth='flat')])
    add('s12', 'stage', 'l12', bg=shopm, cam=S.close(Lc(), 2.5, 2.8), chars=[Lc(eyes='wide', brow='surprised')])
    add('e13', 'stage', 'l13', bg=ph, cam=((2.4, 560, 1080), (2.6, 560, 1080)), chars=[Gc(brow='worried', mouth='o')])
    add('s14a', 'stage', 'l14', 'a', bg=shopm, cam=S.close(Lc(), 2.5, 2.8), chars=[Lc(brow='worried', shock=True)])
    add('s14b', 'mortar', 'l14', 'b', zoom=(1.1, 1.35), old=True, color='#FF4A3D')
    add('s15', 'stage', 'l15', bg=shopm, cam=S.close(Lc(), 2.5, 2.8), chars=[Lc(brow='worried')])
    add('s16', 'stage', 'l16', extra=1.0, bg=shopm, cam=S.close(Lc(), 2.6, 3.2), chars=[Lc(brow='determined')])
    add('ipucu', 'black', dur=4.2, text='İpucu #7', sub="Deniz dönerse kitap hiç yazılmaz... ve Elif'in 1665'te kurtardığı canların hiçbiri kurtulmaz.")
    add('sonraki', 'black', dur=4.5, text='Dizi finali', sub='Son reçete... Deniz ne seçecek?')
    add('son', 'end', dur=5.2)
