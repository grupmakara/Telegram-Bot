"""Bölüm 20 - Kara Gemi"""
OUT = 'proje20'
TITLE = ('BÖLÜM 20', 'Kara Gemi', 'FİNAL SEZONU')
HOOK = ('Limana kara bir gemi yanaştı...', 'Ve Kadı <b>karantinayı reddetti!</b>')
END = ('Sizce kitabı kim yazdı? Yorumlara yazın!', 'Bölüm 21 yakında...')
HOOK_CUT = ('l8', 'Mallar', 'h0', 'until')
CTA = True
LINES = {
    'h0': ('b20_h0.wav', 'kadi', 'Kırk gün bekletmek mi? Asla!', 2.0),
    'l1': ('b20_l1.wav', 'denizci', 'Lokman! Limana kara bayraklı bir gemi yanaştı. Tayfanın yarısı ölmüş, kalanlar ateşler içinde!', 5.6, 0.7, 'scared, urgent'),
    'l2': ('b20_l2.wav', 'lokman', 'Kasıklarında, koltuk altlarında şişlik var mı?', 3.0, 0.6, 'tense, focused'),
    'l3': ('b20_l3.wav', 'denizci', 'Var! Ceviz gibi şişlikler! Gemide fareler de cirit atıyor.', 3.8, 0.7, 'scared, fast'),
    'l4': ('b20_l4.wav', 'lokman', 'Veba... Usta, bu veba. Fareler, pireler... Şehre bir indi mi, durdurmak çok zor.', 5.2, 0.7, 'alarmed, whispering'),
    'l5': ('b20_l5.wav', 'hizir', 'Kadı Efendi\'ye gidelim. Ancak onun emri bu gemiyi durdurur.', 3.6, 0.6, 'serious, determined'),
    'l6': ('b20_l6.wav', 'lokman', 'Kadı Efendi, gemi kırk gün limanın dışında beklemeli. Kimse inmemeli, hiçbir yük boşaltılmamalı.', 5.6, 0.6, 'urgent, respectful'),
    'l7': ('b20_l7.wav', 'kadi', 'Bir çırak bana emir mi veriyor? O gemide Venedik ipeği var, evlat.', 4.2, 0.6, 'stern, mocking'),
    'l8': ('b20_l8.wav', 'kadi', 'Kırk gün bekletmek mi? Asla! Mallar çürür, tüccarlar ayaklanır.', 4.0, 0.8, 'angry, commanding'),
    'l9': ('b20_l9.wav', 'hizir', 'Efendim, bu çocuk bir çocuğun canını tuz ve şekerle kurtardı. Dinleyin onu.', 4.6, 0.6, 'pleading, firm'),
    'l10': ('b20_l10.wav', 'kadi', 'Yeter! Gemi sabah limana girecek. Gidin!', 2.8, 0.8, 'angry, commanding'),
    'l10b': ('b20_l10b.wav', 'lokman', 'Komşular! Yatakları güneşe serin, fare deliklerini kapatın! Hastaya dokunan herkes ellerini yıkasın!', 6.0, 0.7, 'urgent, calling out, determined'),
    'l10c': ('b20_l10c.wav', 'fatma', 'Bu çırak ne diyorsa yapın! Benim oğlumu o kurtardı!', 3.2, 0.7, 'firm, emotional, calling out'),
    'l11': ('b20_l11.wav', 'lokman', 'Elif abla... Kadı dinlemedi. Gemi yarın limana giriyor.', 3.8, 0.6, 'whispering, desperate'),
    'l12': ('b20_l12.wav', 'ayseg', 'O zaman kendi karantinanı kur. Hastaları ayır, evleri temizlet, farelerle savaş. Herkes ellerini yıkasın.', 6.2, 0.6, 'whispering, determined, fast'),
    'l13': ('b20_l13.wav', 'lokman', 'Bunları... sen de bin altı yüz altmış beşte yapmıştın, değil mi?', 4.0, 0.5, 'whispering, curious'),
    'l14': ('b20_l14.wav', 'ayseg', 'Evet. Lokman Efendi\'nin kitabında yazıyordu. Veba gelecek, kapıları kapatın, suyu kaynatın...', 5.6, 0.5, 'whispering, slow'),
    'l15': ('b20_l15.wav', 'ayseg', 'Bir dakika... O kitabı... Lokman yazdı. Ve sen şimdi... Lokman\'sın.', 5.0, 0.6, 'whispering, shocked realization, slow'),
    'l16': ('b20_l16.wav', 'lokman', 'Yani... o uyarıyı ben mi yazacağım?', 2.6, 0.6, 'shocked, whispering'),
}
SPLITS = {'l12': ('Hastaları', 0.28), 'l15': ('Ve', 0.62)}


def plan(add, S):
    ph = ('pharmacy', {})
    shopm = ('shop', {'mortar': True})
    court = ('court', {})
    port = ('port', {})
    Gc = lambda **o: S.C('ayseg', 560, 1420, **o)
    L = lambda **o: S.C('lokman', 780, 1780, 0.95, **o)
    Lp = lambda **o: S.C('lokman', 800, 1800, 0.92, **o)
    Lct = lambda **o: S.C('lokman', 830, 1830, 0.9, **o)
    Hz = lambda **o: S.C('hizir', 280, 1800, 0.95, **o)
    Hzc = lambda **o: S.C('hizir', 200, 1860, 0.85, **o)
    D = lambda **o: S.C('denizci', 290, 1800, **o)
    Kd = lambda **o: S.C('kadi', 540, 1330, 0.92, **o)
    add('kanca', 'stage', 'h0', extra=0.4, bg=court, hook=True, cam=S.close(Kd(), 2.3, 2.8), chars=[Kd(brow='determined', point=True), Lct(brow='worried')])
    add('baslik', 'title', dur=1.9)
    add('ozet', 'black', dur=3.8, text='Önceki bölümde...', sub='Hızır Usta anlattı: Havanın önceki yolcusu dönmedi, kalmayı seçti.')
    add('po', 'stage', dur=2.8, bg=port, cam=((1.0, 540, 960), (1.08, 540, 900)), chars=[])
    add('p1', 'stage', 'l1', bg=port, cam=S.close(D(), 2.2, 2.5), chars=[D(brow='worried', point=True), Lp()])
    add('p2', 'stage', 'l2', bg=port, cam=S.close(Lp(), 2.4, 2.6), chars=[D(), Lp(brow='determined')])
    add('p3', 'stage', 'l3', bg=port, cam=S.close(D(), 2.2, 2.5), chars=[D(brow='worried', shock=True), Lp()])
    add('p4', 'stage', 'l4', bg=port, cam=S.close(Lp(), 2.5, 2.8), chars=[D(), Lp(eyes='wide', brow='surprised', shock=True)])
    add('s5', 'stage', 'l5', bg=shopm, cam=S.close(Hz(), 2.2, 2.5), chars=[Hz(brow='determined'), L(brow='worried')])
    add('mah', 'black', dur=1.8, text='Mahkeme')
    add('c6', 'stage', 'l6', bg=court, cam=S.close(Lct(), 2.4, 2.6), chars=[Kd(), Hzc(), Lct(brow='determined', point=True)])
    add('c7', 'stage', 'l7', bg=court, cam=S.close(Kd(), 2.2, 2.5), chars=[Kd(brow='smug'), Hzc(), Lct()])
    add('c8', 'stage', 'l8', bg=court, cam=S.close(Kd(), 2.4, 2.8), chars=[Kd(brow='determined', point=True), Hzc(), Lct(brow='worried')])
    add('c9', 'stage', 'l9', bg=court, cam=((1.2, 400, 1350), (1.3, 380, 1350)), chars=[Kd(), Hzc(brow='worried', point=True), Lct()])
    add('c10', 'stage', 'l10', extra=0.4, bg=court, cam=S.close(Kd(), 2.3, 2.7), chars=[Kd(brow='determined', wave=True), Hzc(), Lct(brow='worried')])
    st = ('street', {'fountain': True})
    Ls = lambda **o: S.C('lokman', 760, 1760, 0.95, **o)
    F = lambda **o: S.C('fatma', 250, 1700, 0.95, **o)
    add('s10b', 'stage', 'l10b', bg=st, cam=((1.2, 600, 1250), (1.35, 640, 1250)), chars=[F(), Ls(brow='determined', wave=True)])
    add('s10c', 'stage', 'l10c', bg=st, cam=S.close(F(), 2.3, 2.6), chars=[F(brow='determined', mouth='o'), Ls()])
    add('gece', 'black', dur=1.8, text='O gece...')
    add('m11', 'mortar', 'l11', zoom=(1.0, 1.2), old=True, touch=True)
    add('e12a', 'stage', 'l12', 'a', bg=ph, cam=((2.3, 560, 1080), (2.5, 560, 1080)), chars=[Gc(brow='determined', mouth='flat')])
    add('e12b', 'stage', 'l12', 'b', bg=ph, cam=((2.0, 560, 1080), (2.2, 560, 1080)), chars=[Gc(brow='determined', point=True)])
    add('m13', 'mortar', 'l13', zoom=(1.1, 1.3), old=True)
    add('e14', 'stage', 'l14', bg=ph, cam=((2.3, 560, 1080), (2.5, 560, 1080)), chars=[Gc(brow='confused', mouth='flat')])
    add('e15a', 'stage', 'l15', 'a', bg=ph, cam=((2.4, 560, 1080), (2.6, 560, 1080)), chars=[Gc(eyes='wide', brow='surprised', mouth='o')])
    add('e15b', 'stage', 'l15', 'b', extra=0.4, bg=ph, cam=((2.6, 560, 1080), (3.0, 560, 1080)), chars=[Gc(eyes='wide', brow='surprised', mouth='o', shock=True)])
    add('m16', 'mortar', 'l16', extra=0.8, zoom=(1.2, 1.5), old=True)
    add('ipucu', 'black', dur=4.2, text='İpucu #4', sub="Elif'in 1665'teki veba uyarısı Lokman'ın kitabından geliyordu... Ve Lokman şimdi Deniz.")
    add('bilgi', 'black', dur=4.5, text='Gerçek bilgi', sub='Veba bugün antibiyotiklerle tedavi edilir. Ama karantina, el yıkama ve fare-pire kontrolü salgınların yayılmasını hâlâ önler.')
    add('son', 'end', dur=5.2)
