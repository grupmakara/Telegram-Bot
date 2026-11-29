"""Bölüm 24 - Son Reçete (DİZİ FİNALİ)"""
OUT = 'proje24'
TITLE = ('BÖLÜM 24', 'Son Reçete', 'DİZİ FİNALİ')
HOOK = ('Son dolunay...', 'Ve Deniz <b>kararını verdi.</b>')
END = ('Dizi Finali', 'Bu yolculukta bizimle olduğunuz için teşekkürler ❤')
HOOK_CUT = ('l1', 'Ben', 'h0', 'from')
CTA = True
CTA_NOT = 'Yeni hikâyeler için takipte kal!'
LINES = {
    'h0': ('b24_h0.wav', 'lokman', 'Ben kalıyorum.', 1.4),
    'l1': ('b24_l1.wav', 'lokman', 'Elif abla, dedeme söyle. Ben kalıyorum.', 2.8, 0.6, 'whispering, calm, determined'),
    'l2': ('b24_l2.wav', 'lokman', 'Ama hep yanındayım. Lokman Eczanesi\'nin her rafında, her ilacında.', 4.4, 0.6, 'whispering, emotional, warm'),
    'l3': ('b24_l3.wav', 'kemal', 'Benim torunum... Benim dedemin dedesinin dedesi olacak.', 3.8, 0.5, 'emotional, laughing through tears'),
    'l4': ('b24_l4.wav', 'kemal', 'Lokman, evladım. Artık iki torunum var. Biri burada, biri tarihte.', 4.4, 0.5, 'warm, proud, emotional'),
    'l5': ('b24_l5.wav', 'deniz', 'Size layık olacağım, dede. Eczacı olacağım, söz.', 3.2, 0.6, 'emotional, determined'),
    'l6': ('b24_l6.wav', 'lokman', 'Şimdi son reçeteyi yazmalıyım. Kitabın son sayfası...', 3.6, 0.5, 'whispering, focused'),
    'l7': ('b24_l7.wav', 'lokman', 'Beyaz önlüklü bir kız. Elif abla. Yüz yıl sonra bu sayfayı kendin göreceksin.', 5.2, 0.5, 'whispering, warm, slow'),
    'l8': ('b24_l8.wav', 'lokman', 'Ve bir mektup: Yüz can, iki el, tek havan.', 3.4, 0.5, 'whispering, solemn, slow'),
    'l9': ('b24_l9.wav', 'lokman', 'Mühür olarak... bir hilal ve bir yılan. Şifanın işareti.', 3.8, 0.5, 'whispering, solemn'),
    'l10': ('b24_l10.wav', 'kadi', 'Bu mektubu mahkeme sandığında saklayacağım, Lokman Efendi. Söz.', 4.0, 0.5, 'solemn, respectful'),
    'l11': ('b24_l11.wav', 'ayseg', 'Elveda, Deniz. Yani... Lokman Efendi.', 3.0, 0.6, 'emotional, crying softly, whispering'),
    'l12': ('b24_l12.wav', 'lokman', 'Elveda, Elif abla. Teşekkür ederim. Şifa bilgiyle başlar...', 4.0, 0.6, 'emotional, whispering, slow'),
    'l13': ('b24_l13.wav', 'ayseg', '...merhametle tamamlanır.', 2.2, 0.6, 'emotional, whispering, slow'),
    'l14': ('b24_l14.wav', 'kemal', 'Elif, kızım, tabelayı astım. Bak bakalım beğenecek misin?', 3.6, 0.6, 'happy, proud'),
    'l15': ('b24_l15.wav', 'ayseg', 'Zamanın Eczacısı... Ne güzel bir isim.', 2.8, 0.6, 'happy, emotional'),
    'l16': ('b24_l16.wav', 'ayseg', 'Ben Elif. Bir eczacıyım. Ve öğrendim ki zamanın eczacısı tek bir kişi değil.', 5.4, 0.5, 'calm, narration, warm'),
    'l17': ('b24_l17.wav', 'ayseg', 'Bilgisini merhametle paylaşan herkes, kendi zamanının eczacısıdır.', 4.6, 0.5, 'calm, narration, emotional, slow'),
}
SPLITS = {'l12': ('Şifa', 0.62), 'l16': ('Ve', 0.36)}


def plan(add, S):
    ph = ('pharmacy', {})
    shopm = ('shop', {'mortar': True})
    court = ('court', {})
    Gc = lambda **o: S.C('ayseg', 560, 1420, **o)
    G = lambda **o: S.C('ayseg', 780, 1420, **o)
    K = lambda **o: S.C('kemal', 300, 1760, 0.95, **o)
    D = lambda **o: S.C('deniz', 300, 1760, 0.95, **o)
    Lc = lambda **o: S.C('lokman', 540, 1780, 0.95, **o)
    Lct = lambda **o: S.C('lokman', 830, 1830, 0.9, **o)
    Kd = lambda **o: S.C('kadi', 540, 1330, 0.92, **o)
    add('kanca', 'stage', 'h0', extra=0.4, bg=shopm, hook=True, cam=S.close(Lc(), 2.4, 2.9), chars=[Lc(brow='determined')])
    add('baslik', 'title', dur=1.9)
    add('ozet', 'black', dur=3.8, text='Önceki bölümde...', sub='Deniz anladı: Dönerse kitap hiç yazılmayacak. Ve iki sezonluk bütün hikâye hiç yaşanmamış olacak.')
    add('dolunay', 'black', dur=2.0, text='Son dolunay...')
    add('m1', 'mortar', 'l1', zoom=(1.0, 1.25), old=True, color='#FF4A3D', touch=True)
    add('s2', 'stage', 'l2', bg=shopm, cam=S.close(Lc(), 2.4, 2.7), chars=[Lc(brow='happy')])
    add('yer', 'black', dur=1.6, text='2026')
    add('e3', 'stage', 'l3', extra=0.4, bg=ph, cam=S.close(K(), 2.3, 2.7), chars=[K(brow='happy'), G(brow='worried')])
    add('e4', 'stage', 'l4', bg=ph, cam=((1.2, 520, 1250), (1.35, 500, 1250)), chars=[K(brow='happy', point=True), D(brow='happy')])
    add('e5', 'stage', 'l5', bg=ph, cam=S.close(D(), 2.3, 2.5), chars=[K(), D(brow='determined')])
    add('yer2', 'black', dur=1.6, text='1565')
    add('s6', 'stage', 'l6', bg=shopm, cam=S.close(Lc(), 2.4, 2.6), chars=[Lc(brow='determined')])
    add('s7', 'jars', 'l7', labels=True)
    add('s8', 'stage', 'l8', bg=shopm, cam=S.close(Lc(), 2.5, 2.8), chars=[Lc(brow='happy')])
    add('m9', 'mortar', 'l9', zoom=(1.2, 1.6), old=True)
    add('c10', 'stage', 'l10', bg=court, cam=S.close(Kd(), 2.2, 2.5), chars=[Kd(brow='happy'), Lct()])
    add('m11', 'mortar', 'l11', zoom=(1.0, 1.2), color='#FF4A3D')
    add('s12', 'stage', 'l12', extra=0.4, bg=shopm, cam=S.close(Lc(), 2.5, 2.9), chars=[Lc(brow='happy')])
    add('e13', 'stage', 'l13', extra=0.6, bg=ph, cam=((2.3, 560, 1080), (2.6, 560, 1080)), chars=[Gc(brow='happy', mouth='smirk')])
    add('m13', 'mortar', dur=3.0, zoom=(1.3, 1.0), flash=True)
    add('kapandi', 'black', dur=3.2, text='Havan sonsuza dek kapandı.', sub='Attar Lokman Efendi, ölene kadar bu şehre şifa dağıttı.')
    add('aylar', 'black', dur=1.8, text='Aylar sonra...')
    add('e14', 'stage', 'l14', bg=ph, cam=S.close(K(), 2.2, 2.5), chars=[K(brow='happy', point=True), G(brow='happy')])
    add('e15', 'stage', 'l15', extra=0.4, bg=ph, cam=S.close(G(), 2.4, 2.7), chars=[K(), G(brow='happy', mouth='smirk')])
    add('w16', 'window', 'l16', extra=0.4)
    add('w17', 'window', 'l17', extra=1.2)
    add('sonkart', 'black', dur=4.0, text='SON', sub='Zamanın Eczacısı · 3 sezon, 24 bölüm')
    add('tesekkur', 'black', dur=4.5, text='Teşekkürler ❤', sub='Bu yolculukta bizimle olduğunuz için. En sevdiğiniz bölümü yorumlara yazın!')
    add('son', 'end', dur=5.2)
