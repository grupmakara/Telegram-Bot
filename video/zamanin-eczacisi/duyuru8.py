"""Duyuru: karakterler takipçilere sesleniyor (Bölüm 8 / 1. Sezon Finali yayın günü)"""
OUT = 'projeduyuru8'
TITLE = ('BU AKŞAM', 'İki Dünya', '1. SEZON FİNALİ')
HOOK = ('Elif ve Ayşe size', '<b>bir şey söylemek</b> istiyor...')
END = ('1. Sezon Finali bu akşam!', 'Bölüm 8 · İki Dünya')
CTA = True
LINES = {
    'l1': ('d8_l1.wav', 'ayse', 'Merhaba! Ben Elif. Size bin altı yüz altmış beşten sesleniyorum!', 4.4, 0.6, 'cheerful, warm, smiling'),
    'l2': ('d8_l2.wav', 'ayseg', 'Ben de Ayşe. Ben de size iki bin yirmi altıdan sesleniyorum!', 4.2, 0.6, 'cheerful, shy, smiling'),
    'l3': ('d8_l3.wav', 'ayse', 'Bu akşam, birinci sezonun finali yayında.', 3.0, 0.6, 'excited, mysterious'),
    'l4': ('d8_l4.wav', 'ayseg', 'Havandan gelen ses... Sonunda her şey ortaya çıkıyor.', 3.8, 0.6, 'mysterious, whispering'),
    'l5': ('d8_l5.wav', 'huseyin', 'Kızım, kiminle konuşuyorsun öyle?', 2.4, 0.5, 'curious, gentle'),
    'l6': ('d8_l6.wav', 'ayse', 'Takipçilerimizle, baba!', 1.8, 0.6, 'happy, laughing'),
    'l7': ('d8_l7.wav', 'huseyin', 'Ha, öyle mi? Selam olsun hepinize, evlatlar!', 3.0, 0.6, 'warm, laughing, friendly'),
    'l8': ('d8_l8.wav', 'ayse', 'Şimdiye kadar bizimle olduğunuz için çok teşekkür ederiz.', 3.6, 0.5, 'warm, grateful, sincere'),
    'l9': ('d8_l9.wav', 'ayseg', 'Sizce ben evime geri dönebilecek miyim? Tahminlerinizi yorumlara yazın!', 4.6, 0.6, 'curious, playful'),
    'l10': ('d8_l10.wav', 'ayse', 'Kaçırmamak için takip etmeyi ve beğenmeyi unutmayın. Bu akşam görüşürüz!', 4.8, 0.6, 'cheerful, inviting'),
}
SPLITS = {}


def plan(add, S):
    shopm = ('shop', {'mortar': True})
    ph = ('pharmacy', {})
    A = lambda **o: S.C('ayse', 800, 1650, **o)
    Ac = lambda **o: S.C('ayse', 560, 1650, **o)
    H = lambda **o: S.C('huseyin', 280, 1720, **o)
    G = lambda **o: S.C('ayseg', 560, 1420, **o)
    add('kanca', 'stage', 'l1', bg=shopm, hook=True, cam=S.close(Ac(), 2.3, 2.6), chars=[Ac(brow='happy', mouth='smirk', wave=True)])
    add('e2', 'stage', 'l2', bg=ph, cam=((2.2, 560, 1080), (2.4, 560, 1080)), chars=[G(brow='happy', mouth='smirk', wave=True)])
    add('b3', 'stage', 'l3', bg=shopm, cam=S.close(Ac(), 2.5, 2.8), chars=[Ac(brow='smug', mouth='smirk')])
    add('baslik', 'title', dur=2.2)
    add('m4', 'mortar', 'l4', zoom=(1.0, 1.25), old=True)
    add('s5', 'stage', 'l5', bg=shopm, cam=S.close(H(), 2.3, 2.5), chars=[H(brow='confused'), A()])
    add('s6', 'stage', 'l6', bg=shopm, cam=S.close(A(), 2.4, 2.6), chars=[H(), A(brow='happy', mouth='smirk', wave=True)])
    add('s7', 'stage', 'l7', bg=shopm, cam=((1.2, 520, 1250), (1.3, 500, 1250)), chars=[H(brow='happy', wave=True), A(brow='happy')])
    add('s8', 'stage', 'l8', bg=shopm, cam=S.close(A(), 2.4, 2.6), chars=[H(), A(brow='happy', mouth='smirk')])
    add('e9', 'stage', 'l9', bg=ph, cam=((2.2, 560, 1080), (2.4, 560, 1080)), chars=[G(brow='confused', mouth='smirk', point=True)])
    add('b10', 'stage', 'l10', bg=shopm, cam=S.close(Ac(), 2.3, 2.6), chars=[Ac(brow='happy', mouth='smirk', wave=True)])
    add('son', 'end', dur=5.2)
