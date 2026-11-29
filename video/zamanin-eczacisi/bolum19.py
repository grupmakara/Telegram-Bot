"""Bölüm 19 - Ustanın Sırrı"""
OUT = 'proje19'
TITLE = ('BÖLÜM 19', 'Ustanın Sırrı', 'FİNAL SEZONU')
HOOK = ('Havan daha önce de birini seçti...', 'Ve o yolcu <b>hiç dönmedi!</b>')
END = ('Siz olsanız döner miydiniz, kalır mıydınız? Yorumlara yazın!', 'Bölüm 20 yakında...')
HOOK_CUT = ('l7', 'Ve', 'h0', 'until')
CTA = True
LINES = {
    'h0': ('b19_h0.wav', 'hizir', 'O yolcu hiç dönmedi.', 1.8),
    'l1': ('b19_l1.wav', 'lokman', 'Usta, dün gece söylediğin şey... Havan benden öncekini de mi seçmişti?', 4.6, 0.6, 'curious, nervous'),
    'l2': ('b19_l2.wav', 'hizir', 'Otur, evlat. Bu sırrı kırk yıldır kimseye söylemedim.', 3.6, 0.5, 'serious, slow, quiet'),
    'l3': ('b19_l3.wav', 'hizir', 'Ben çırakken, ustam bir sabah uyandı ve bambaşka konuşmaya başladı.', 4.6, 0.4, 'storytelling, slow, mysterious'),
    'l4': ('b19_l4.wav', 'hizir', 'Uzak bir zamandan geldiğini söyledi. Hastalıkların gözle görülmeyen canlılardan geldiğini anlattı.', 6.0, 0.4, 'storytelling, slow'),
    'l5': ('b19_l5.wav', 'lokman', 'Mikroplar! O da benim gibi gelecekten gelmiş!', 3.0, 0.7, 'excited, amazed'),
    'l6': ('b19_l6.wav', 'lokman', 'Peki sonra? Geri döndü mü?', 2.2, 0.6, 'eager, worried'),
    'l7': ('b19_l7.wav', 'hizir', 'Döndürebilirdi. Ama kalmayı seçti. Ve o yolcu hiç dönmedi. Ölene kadar bu şehre şifa dağıttı.', 6.0, 0.5, 'emotional, slow, solemn'),
    'l8': ('b19_l8.wav', 'kemal', 'Lokman evladım, gel. Şu cihaza bir bak. Adı mikroskop.', 3.6, 0.5, 'warm, teaching'),
    'l9': ('b19_l9.wav', 'deniz', 'Ya Rabbi! Bir damla suyun içinde... binlerce küçük canlı yüzüyor!', 4.4, 0.7, 'amazed, shocked'),
    'l10': ('b19_l10.wav', 'ayseg', 'Hastalıkların çoğunu bunlar yapar, Lokman. Ellerimizi bu yüzden yıkıyoruz.', 4.6, 0.5, 'calm, teaching, warm'),
    'l11': ('b19_l11.wav', 'deniz', 'Benim zamanımda bunu bilen olsaydı... Kaç kişi yaşardı kim bilir.', 4.0, 0.5, 'sad, thoughtful, slow'),
    'l12': ('b19_l12.wav', 'hizir', 'Ah! Elim! Kazan devrildi, kaynar su elime döküldü!', 3.4, 0.8, 'in pain, urgent'),
    'l13': ('b19_l13.wav', 'lokman', 'Usta, tereyağı sürme! Elini hemen serin suya sok. Uzun süre, en az yirmi dakika.', 5.4, 0.7, 'urgent, firm'),
    'l14': ('b19_l14.wav', 'hizir', 'Yirmi dakika mı? Herkes yanığa yağ sürer, evlat.', 3.0, 0.5, 'doubtful, in pain'),
    'l15': ('b19_l15.wav', 'lokman', 'Yağ ısıyı içeride tutar, yanık derinleşir. Su ise yakmayı durdurur. Sonra temiz bir bezle gevşekçe saracağız.', 6.6, 0.5, 'calm, explaining'),
    'l16': ('b19_l16.wav', 'hizir', 'Acı geçiyor... Kabarmadı bile. Sen de o yolcu gibisin, evlat.', 4.2, 0.5, 'relieved, warm, slow'),
    'l17': ('b19_l17.wav', 'lokman', 'Elif abla... Benden önce gelen yolcu kalmayı seçmiş. Ben de mi seçmek zorunda kalacağım?', 5.4, 0.6, 'whispering, worried, emotional'),
    'l18': ('b19_l18.wav', 'ayseg', 'Bunu şimdi düşünme, Deniz. Önce orada yapman gereken işi yap.', 4.0, 0.5, 'whispering, gentle, firm'),
}
SPLITS = {'l7': ('Ve', 0.4), 'l15': ('Sonra', 0.66)}


def plan(add, S):
    ph = ('pharmacy', {})
    shopm = ('shop', {'mortar': True})
    G = lambda **o: S.C('ayseg', 780, 1420, **o)
    Gc = lambda **o: S.C('ayseg', 560, 1420, **o)
    K = lambda **o: S.C('kemal', 300, 1760, 0.95, **o)
    D = lambda **o: S.C('deniz', 780, 1760, 0.95, **o)
    L = lambda **o: S.C('lokman', 780, 1780, 0.95, **o)
    Lc = lambda **o: S.C('lokman', 540, 1780, 0.95, **o)
    Hz = lambda **o: S.C('hizir', 280, 1800, 0.95, **o)
    add('kanca', 'stage', 'h0', extra=0.4, bg=shopm, hook=True, cam=S.close(Hz(), 2.3, 2.8), chars=[Hz(brow='worried'), L(brow='surprised')])
    add('baslik', 'title', dur=1.9)
    add('ozet', 'black', dur=3.8, text='Önceki bölümde...', sub='Deniz bir çocuğu kurtardı. Hızır Usta fısıldadı: "Bu havan benden öncekini de seçmişti."')
    add('yer', 'black', dur=1.6, text='1565')
    add('s1', 'stage', 'l1', bg=shopm, cam=S.close(L(), 2.3, 2.5), chars=[Hz(), L(brow='confused')])
    add('s2', 'stage', 'l2', extra=0.3, bg=shopm, cam=S.close(Hz(), 2.2, 2.5), chars=[Hz(brow='worried'), L()])
    add('m3', 'mortar', 'l3', zoom=(1.0, 1.2), old=True)
    add('s4', 'stage', 'l4', bg=shopm, cam=((1.2, 520, 1300), (1.35, 480, 1300)), chars=[Hz(brow='worried', point=True), L(brow='surprised')])
    add('s5', 'stage', 'l5', bg=shopm, cam=S.close(L(), 2.4, 2.7), chars=[Hz(), L(brow='surprised', shock=True)])
    add('s6', 'stage', 'l6', bg=shopm, cam=S.close(L(), 2.3, 2.5), chars=[Hz(), L(brow='worried')])
    add('s7a', 'stage', 'l7', 'a', bg=shopm, cam=S.close(Hz(), 2.3, 2.6), chars=[Hz(brow='worried'), L()])
    add('s7b', 'stage', 'l7', 'b', extra=0.4, bg=shopm, cam=((1.2, 540, 1300), (1.4, 540, 1280)), chars=[Hz(brow='happy'), L(brow='surprised')])
    add('yer2', 'black', dur=1.6, text='2026')
    add('e8', 'stage', 'l8', bg=ph, cam=S.close(K(), 2.2, 2.4), chars=[K(brow='happy', point=True), D()])
    add('e9', 'stage', 'l9', bg=ph, cam=S.close(D(), 2.3, 2.7), chars=[K(), D(eyes='wide', brow='surprised', shock=True)])
    add('e10', 'stage', 'l10', bg=ph, cam=((1.2, 540, 1250), (1.3, 540, 1250)), chars=[K(), Gc(brow='happy')])
    add('e11', 'stage', 'l11', extra=0.3, bg=ph, cam=S.close(D(), 2.3, 2.5), chars=[K(), D(brow='worried')])
    add('yer3', 'black', dur=1.6, text='1565')
    add('s12', 'stage', 'l12', bg=shopm, cam=S.close(Hz(), 2.3, 2.7), chars=[Hz(brow='worried', arm=-30, shock=True), L(brow='surprised')])
    add('s13', 'stage', 'l13', bg=shopm, cam=S.close(L(), 2.4, 2.6), chars=[Hz(), L(brow='determined', point=True)])
    add('s14', 'stage', 'l14', bg=shopm, cam=S.close(Hz(), 2.2, 2.4), chars=[Hz(brow='confused'), L()])
    add('s15a', 'stage', 'l15', 'a', bg=shopm, cam=S.close(L(), 2.4, 2.6), chars=[Hz(), L(brow='determined')])
    add('s15b', 'jars', 'l15', 'b')
    add('s16', 'stage', 'l16', bg=shopm, cam=S.close(Hz(), 2.3, 2.5), chars=[Hz(brow='happy'), L(brow='happy')])
    add('gece', 'black', dur=1.8, text='O gece...')
    add('m17', 'mortar', 'l17', zoom=(1.0, 1.25), old=True, touch=True)
    add('e18', 'stage', 'l18', extra=0.4, bg=ph, cam=((2.3, 560, 1080), (2.5, 560, 1080)), chars=[Gc(brow='worried', mouth='flat')])
    add('ipucu', 'black', dur=4.2, text='İpucu #3', sub='Havan daha önce de bir yolcu seçmişti. O yolcu kalmayı seçti... ve ölene kadar şifa dağıttı.')
    add('bilgi', 'black', dur=4.5, text='Gerçek bilgi', sub='Yanıkta tereyağı, yoğurt ya da diş macunu sürmeyin. Yanan yeri 20 dakika serin suda tutun; büyük yanıklarda hemen doktora gidin.')
    add('son', 'end', dur=5.2)
