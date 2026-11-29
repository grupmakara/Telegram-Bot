"""Bölüm 17 - Yeni Yolcu (3. sezon / final sezonu açılışı)"""
OUT = 'proje17'
TITLE = ('BÖLÜM 17', 'Yeni Yolcu', 'FİNAL SEZONU')
HOOK = ('Havan yeni birini seçti...', 'Ve onu <b>1565\'e</b> gönderdi!')
END = ('Sizce Lokman kim? Yorumlara yazın!', 'Bölüm 18 yakında...')
HOOK_CUT = ('l10', 'Burası', 'h0', 'until')
CTA = True
LINES = {
    'h0': ('b17_h0.wav', 'lokman', 'Lokman mı? Ben Deniz\'im!', 2.0),
    'l1': ('b17_l1.wav', 'ayseg', 'Eve döneli bir ay oldu. Ama havan hâlâ her gece biraz parlıyor.', 4.4, 0.4, 'quiet, thoughtful, narration'),
    'l2': ('b17_l2.wav', 'kemal', 'Elif kızım, torunum Deniz geldi. Bu yaz burada staj yapacak.', 4.0, 0.5, 'warm, proud'),
    'l3': ('b17_l3.wav', 'deniz', 'Merhaba! Dedem sizden çok bahsetti. Zamanda yolculuk eden eczacı, öyle mi?', 5.0, 0.6, 'teasing, friendly, smiling'),
    'l4': ('b17_l4.wav', 'ayseg', 'Dedene inanma. Biraz abartır.', 2.2, 0.5, 'smiling, playful'),
    'l5': ('b17_l5.wav', 'deniz', 'Bu da meşhur havan mı? Taştan bir kase işte. Ne sihri olabilir ki?', 4.4, 0.6, 'mocking, playful'),
    'l6': ('b17_l6.wav', 'ayseg', 'Ona dokunma, Deniz. Ciddiyim.', 2.4, 0.6, 'serious, firm, quiet'),
    'l7': ('b17_l7.wav', 'deniz', 'Tamam, tamam. Sakin. Ben eczacılık okuyorum, bilime inanırım.', 3.8, 0.5, 'dismissive, smiling'),
    'l8': ('b17_l8.wav', 'deniz', 'Herkes gitti. Hadi bakalım taş kase, göster sihrini.', 3.6, 0.5, 'whispering, curious, mischievous'),
    'l9': ('b17_l9.wav', 'hizir', 'Lokman! Kalk evlat! Güneş doğdu, havanları kim yıkayacak?', 4.0, 0.6, 'gruff, warm, calling out'),
    'l10': ('b17_l10.wav', 'lokman', 'Lokman mı? Ben Deniz\'im! Burası neresi? Bu kıyafetler ne?', 4.0, 0.8, 'confused, panicked'),
    'l11': ('b17_l11.wav', 'hizir', 'Ateşin mi var oğlum? Bin beş yüz altmış beş yılındayız. İstanbul\'dayız.', 4.8, 0.5, 'puzzled, gentle'),
    'l12': ('b17_l12.wav', 'lokman', 'Bin beş yüz altmış beş mi? Dedem... Elif abla... Hepsi doğruymuş!', 4.4, 0.7, 'shocked, breathless'),
    'l13': ('b17_l13.wav', 'lokman', 'Elif abla? Bu taş kase... Beni duyuyor musun?', 3.4, 0.6, 'whispering, scared'),
    'l14': ('b17_l14.wav', 'ayseg', 'Bu ses... Deniz? Deniz, neredesin?', 2.8, 0.7, 'alarmed, quiet'),
    'l15': ('b17_l15.wav', 'lokman', 'Bin beş yüz altmış beşteyim! Ve aynada başka birinin yüzü var. Adım Lokman diyorlar!', 5.2, 0.7, 'scared, whispering, fast'),
    'l16': ('b17_l16.wav', 'ayseg', 'Lokman mı? Attar... Lokman Efendi mi?', 3.0, 0.6, 'shocked, whispering, slow'),
}
SPLITS = {'l10': ('Burası', 0.42), 'l15': ('Ve', 0.35)}


def plan(add, S):
    ph = ('pharmacy', {})
    shopm = ('shop', {'mortar': True})
    G = lambda **o: S.C('ayseg', 780, 1420, **o)
    Gc = lambda **o: S.C('ayseg', 560, 1420, **o)
    K = lambda **o: S.C('kemal', 300, 1760, 0.95, **o)
    D = lambda **o: S.C('deniz', 300, 1760, 0.95, **o)
    L = lambda **o: S.C('lokman', 780, 1780, 0.95, **o)
    Lc = lambda **o: S.C('lokman', 540, 1780, 0.95, **o)
    Hz = lambda **o: S.C('hizir', 280, 1800, 0.95, **o)
    add('kanca', 'stage', 'h0', extra=0.4, bg=shopm, hook=True, cam=S.close(L(), 2.3, 2.7), chars=[Hz(brow='confused'), L(brow='surprised', shock=True)])
    add('baslik', 'title', dur=1.9)
    add('ozet', 'black', dur=3.8, text='Önceki sezonlarda...', sub="Elif ve Ayşe yüz can kurtarıp evlerine döndü. Ama kitabın son sayfasında yeni bir yüz belirdi.")
    add('yer', 'black', dur=1.8, text='İstanbul, 2026')
    add('eo', 'stage', dur=2.6, bg=ph, cam=((1.0, 540, 960), (1.06, 540, 1000)), chars=[])
    add('m1', 'mortar', 'l1', zoom=(1.0, 1.15))
    add('e2', 'stage', 'l2', bg=ph, cam=S.close(K(), 2.2, 2.4), chars=[K(brow='happy', wave=True), G()])
    add('e3', 'stage', 'l3', bg=ph, cam=S.close(D(), 2.2, 2.5), chars=[D(brow='smug', wave=True), G()])
    add('e4', 'stage', 'l4', bg=ph, cam=S.close(G(), 2.4, 2.6), chars=[D(), G(brow='happy', mouth='smirk')])
    add('e5', 'stage', 'l5', bg=ph, cam=((1.2, 520, 1250), (1.35, 560, 1250)), chars=[D(brow='smug', point=True), G(brow='worried')])
    add('e6', 'stage', 'l6', bg=ph, cam=S.close(G(), 2.4, 2.7), chars=[D(), G(brow='determined', mouth='flat')])
    add('e7', 'stage', 'l7', bg=ph, cam=S.close(D(), 2.2, 2.4), chars=[D(brow='happy'), G()])
    add('gece', 'black', dur=1.8, text='O gece...')
    add('e8', 'stage', 'l8', bg=ph, cam=S.close(D(), 2.3, 2.7), chars=[D(brow='smug', arm=-30)])
    add('m8', 'mortar', dur=2.6, zoom=(1.0, 1.3), touch=True, flash=True)
    add('yer2', 'black', dur=2.0, text='İstanbul, 1565')
    add('s9', 'stage', 'l9', bg=shopm, cam=S.close(Hz(), 2.2, 2.5), chars=[Hz(brow='happy', wave=True), L(brow='asleep')])
    add('s10a', 'stage', 'l10', 'a', bg=shopm, cam=S.close(L(), 2.3, 2.7), chars=[Hz(), L(brow='surprised', shock=True)])
    add('s10b', 'stage', 'l10', 'b', bg=shopm, cam=((1.2, 540, 1300), (1.3, 560, 1300)), chars=[Hz(brow='confused'), L(brow='worried', arm=-30)])
    add('s11', 'stage', 'l11', bg=shopm, cam=S.close(Hz(), 2.2, 2.5), chars=[Hz(brow='confused'), L()])
    add('s12', 'stage', 'l12', extra=0.4, bg=shopm, cam=S.close(L(), 2.4, 2.8), chars=[Hz(), L(brow='surprised', shock=True)])
    add('gece2', 'black', dur=1.8, text='O gece...')
    add('m13', 'mortar', 'l13', zoom=(1.0, 1.25), old=True, touch=True)
    add('yer3', 'black', dur=1.6, text='2026')
    add('e14', 'stage', 'l14', bg=ph, cam=((2.3, 560, 1080), (2.6, 560, 1080)), chars=[Gc(eyes='wide', brow='surprised', mouth='o', shock=True)])
    add('s15a', 'stage', 'l15', 'a', bg=shopm, cam=S.close(Lc(), 2.4, 2.7), chars=[Lc(brow='worried')])
    add('m15', 'mortar', 'l15', 'b', zoom=(1.2, 1.45), old=True)
    add('e16', 'stage', 'l16', extra=0.8, bg=ph, cam=((2.4, 560, 1080), (2.9, 560, 1080)), chars=[Gc(eyes='wide', brow='surprised', mouth='o')])
    add('ipucu', 'black', dur=4.2, text='İpucu #1', sub="Kitabı yazan Attar Lokman Efendi'ydi... Ve Deniz şimdi Lokman'ın bedeninde.")
    add('sonraki', 'black', dur=4.5, text='Sonraki bölümde...', sub="Deniz 1565'te ilk hastasıyla karşılaşıyor. 2026'da ise gerçek Lokman bir telefonla kavga ediyor!")
    add('son', 'end', dur=5.2)
