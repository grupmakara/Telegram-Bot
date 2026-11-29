"""Bölüm 22 - Kırk Gün"""
OUT = 'proje22'
TITLE = ('BÖLÜM 22', 'Kırk Gün', 'FİNAL SEZONU')
HOOK = ('Şehir kurtuldu...', 'Ama Hızır Usta <b>son sözlerini</b> söylüyor.')
END = ('Hızır Usta\'nın son öğüdü size ne anlatıyor? Yorumlara yazın!', 'Bölüm 23 yakında...')
HOOK_CUT = ('l10', 'Havan', 'h0', 'until')
CTA = True
LINES = {
    'h0': ('b22_h0.wav', 'hizir', 'Evlat, bana yaklaş.', 1.8),
    'l1': ('b22_l1.wav', 'denizci', 'Lokman! Kırk gün doldu! Gemiden sağ kalan on dört kişi indi. Şehre tek bir hasta girmedi!', 5.8, 0.7, 'joyful, amazed'),
    'l2': ('b22_l2.wav', 'lokman', 'Başardık... Usta, başardık!', 2.4, 0.8, 'joyful, emotional'),
    'l3': ('b22_l3.wav', 'kadi', 'Evlat. Seni azarladım, kovdum. Ama sen bu şehri kurtardın. Hakkını helal et.', 5.4, 0.5, 'humble, sincere, slow'),
    'l4': ('b22_l4.wav', 'lokman', 'Helal olsun, Kadı Efendi. Şehri ben değil, ellerini yıkayan herkes kurtardı.', 4.8, 0.5, 'warm, humble'),
    'l5': ('b22_l5.wav', 'hizir', 'Lokman... Biraz otursam iyi olacak. Göğsüm... nefesim daralıyor.', 4.2, 0.5, 'weak, tired, slow'),
    'l6': ('b22_l6.wav', 'lokman', 'Usta! Ateşin var! Kırk gün boyunca hiç dinlenmedin...', 3.6, 0.7, 'alarmed, worried'),
    'l7': ('b22_l7.wav', 'hizir', 'Telaşlanma. Yaşlandım, evlat. Her ağacın bir sonbaharı vardır.', 4.4, 0.4, 'calm, weak, gentle'),
    'l8': ('b22_l8.wav', 'lokman', 'Hayır... Elif abla! Ustam çok hasta, ateşi düşmüyor, nefes alamıyor!', 4.4, 0.8, 'panicked, crying, whispering'),
    'l9': ('b22_l9.wav', 'ayseg', 'Deniz... Sırtını yükselt, bol su ver, yanından ayrılma. Ama bazen... elimizden geleni yapmak yeter.', 6.2, 0.5, 'whispering, gentle, sad'),
    'l10': ('b22_l10.wav', 'hizir', 'Evlat, bana yaklaş. Havan artık senin. Bir gün sen de onu birine bırakacaksın.', 5.4, 0.4, 'weak, solemn, slow'),
    'l11': ('b22_l11.wav', 'hizir', 'Unutma: Şifa bilgiyle başlar... merhametle tamamlanır.', 4.2, 0.4, 'whispering, weak, slow, solemn'),
    'l12': ('b22_l12.wav', 'lokman', 'Unutmayacağım, usta. Hiç unutmayacağım.', 3.0, 0.6, 'crying softly, emotional'),
    'l13': ('b22_l13.wav', 'lokman', 'Elif abla... Ustam gitti. Huzurla, gülümseyerek.', 3.6, 0.6, 'crying softly, whispering'),
    'l14': ('b22_l14.wav', 'ayseg', 'Sana en büyük mirasını bıraktı, Deniz. Bilgisini ve merhametini.', 4.2, 0.5, 'gentle, emotional, whispering'),
    'l15': ('b22_l15.wav', 'lokman', 'Elif abla... Havan bu gece kırmızı parlıyor. Tıpkı senin anlattığın gibi.', 4.6, 0.6, 'whispering, worried, slow'),
    'l16': ('b22_l16.wav', 'ayseg', 'Son geçit... Deniz, yakında bir seçim yapman gerekecek.', 3.8, 0.6, 'whispering, serious, slow'),
}
SPLITS = {'l10': ('Havan', 0.3), 'l9': ('Ama', 0.6)}


def plan(add, S):
    ph = ('pharmacy', {})
    shopm = ('shop', {'mortar': True})
    port = ('port', {})
    court = ('court', {})
    night = ('room', {'time': 'night'})
    Gc = lambda **o: S.C('ayseg', 560, 1420, **o)
    L = lambda **o: S.C('lokman', 780, 1780, 0.95, **o)
    Lp = lambda **o: S.C('lokman', 800, 1800, 0.92, **o)
    Lct = lambda **o: S.C('lokman', 830, 1830, 0.9, **o)
    Lr = lambda **o: S.C('lokman', 820, 1820, 0.85, **o)
    Hz = lambda **o: S.C('hizir', 280, 1800, 0.95, **o)
    Hr = lambda **o: S.C('hizir', 320, 1820, 0.85, **o)
    D = lambda **o: S.C('denizci', 290, 1800, **o)
    Kd = lambda **o: S.C('kadi', 540, 1330, 0.92, **o)
    add('kanca', 'stage', 'h0', extra=0.4, bg=night, hook=True, cam=((1.2, 560, 1250), (1.4, 560, 1250)), chars=[Hr(brow='tired'), Lr(brow='worried')])
    add('baslik', 'title', dur=1.9)
    add('ozet', 'black', dur=3.8, text='Önceki bölümde...', sub="Elif anladı: Kitaptaki resmi Deniz çizmişti. Ve Deniz bir şifa defteri yazmaya başladı.")
    add('gun', 'black', dur=1.8, text='Kırkıncı gün...')
    add('po', 'stage', dur=2.6, bg=port, cam=((1.0, 540, 960), (1.08, 540, 900)), chars=[])
    add('p1', 'stage', 'l1', bg=port, cam=S.close(D(), 2.2, 2.5), chars=[D(brow='happy', wave=True), Lp(brow='happy')])
    add('p2', 'stage', 'l2', extra=0.4, bg=port, cam=S.close(Lp(), 2.4, 2.7), chars=[D(), Lp(brow='happy', wave=True)])
    add('c3', 'stage', 'l3', bg=court, cam=S.close(Kd(), 2.2, 2.5), chars=[Kd(brow='worried'), Lct()])
    add('c4', 'stage', 'l4', bg=court, cam=S.close(Lct(), 2.4, 2.6), chars=[Kd(), Lct(brow='happy')])
    add('aksam', 'black', dur=1.8, text='O akşam...')
    add('s5', 'stage', 'l5', bg=shopm, cam=S.close(Hz(), 2.3, 2.6), chars=[Hz(brow='tired', arm=-25), L()])
    add('s6', 'stage', 'l6', bg=shopm, cam=S.close(L(), 2.4, 2.7), chars=[Hz(brow='tired'), L(eyes='wide', brow='worried', shock=True)])
    add('s7', 'stage', 'l7', bg=shopm, cam=S.close(Hz(), 2.3, 2.5), chars=[Hz(brow='happy'), L(brow='worried')])
    add('gece', 'black', dur=1.8, text='O gece...')
    add('m8', 'mortar', 'l8', zoom=(1.0, 1.25), old=True, touch=True)
    add('e9a', 'stage', 'l9', 'a', bg=ph, cam=((2.3, 560, 1080), (2.5, 560, 1080)), chars=[Gc(brow='worried', mouth='flat')])
    add('e9b', 'stage', 'l9', 'b', bg=ph, cam=((2.5, 560, 1080), (2.7, 560, 1080)), chars=[Gc(brow='worried', mouth='flat')])
    add('r10', 'stage', 'l10', bg=night, cam=S.close(Hr(), 2.3, 2.6), chars=[Hr(brow='tired'), Lr(brow='worried')])
    add('r11', 'stage', 'l11', extra=0.8, bg=night, cam=((1.3, 560, 1250), (1.5, 520, 1250)), chars=[Hr(brow='happy'), Lr(brow='worried')])
    add('r12', 'stage', 'l12', extra=0.6, bg=night, cam=S.close(Lr(), 2.4, 2.8), chars=[Hr(brow='asleep'), Lr(brow='worried')])
    add('veda', 'black', dur=3.2, text='O gece Hızır Usta,', sub='gözlerini huzurla kapadı.')
    add('m13', 'mortar', 'l13', zoom=(1.0, 1.2), old=True)
    add('e14', 'stage', 'l14', bg=ph, cam=((2.3, 560, 1080), (2.6, 560, 1080)), chars=[Gc(brow='worried', mouth='smirk')])
    add('m15', 'mortar', 'l15', zoom=(1.0, 1.3), old=True, color='#FF4A3D')
    add('e16', 'stage', 'l16', extra=0.6, bg=ph, cam=((2.4, 560, 1080), (2.8, 560, 1080)), chars=[Gc(eyes='wide', brow='worried', mouth='o')])
    add('ipucu', 'black', dur=4.2, text='İpucu #6', sub='Havan artık Deniz\'in. Ve bir gün onu birine bırakacak... Kime?')
    add('bilgi', 'black', dur=4.5, text='Gerçek bilgi', sub='Yaşlılarda yüksek ateş ve nefes darlığı acil durumdur. Zatürre ve grip aşıları hayat kurtarır; doktorunuza danışın.')
    add('son', 'end', dur=5.2)
