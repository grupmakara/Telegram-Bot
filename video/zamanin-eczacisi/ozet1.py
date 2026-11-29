"""1 dakikada Zamanın Eczacısı: yeni izleyiciler için 1-2. sezon özeti (anlatıcı: Elif).
Her satır: (ses dosyası, karakter, metin, tahmini sn, yoğunluk, stil) + KARE: replik -> görsel.
Üretim: ./uret_ozet.sh (seslendir, doğrula, ozet_yap.py ile Ken Burns + altyazı + müzik)."""
LINES = {
    'n1': ('oz_n1.wav', 'ayseg', 'Ben Elif. İstanbul\'da bir eczacıyım. Bir gece, eski bir taş havana dokundum...', 5.0, 0.6, 'warm, storytelling, mysterious'),
    'n2': ('oz_n2.wav', 'ayseg', 'Ve bin altı yüz altmış beşte, attar Hüseyin\'in kızı Ayşe\'nin bedeninde uyandım.', 5.4, 0.6, 'storytelling, amazed'),
    'n3': ('oz_n3.wav', 'ayseg', 'İlaç yoktu. Ama bilgim vardı. İlk gece, ateşler içindeki küçük Mehmet\'i kurtardım.', 5.6, 0.6, 'storytelling, emotional'),
    'n4': ('oz_n4.wav', 'ayseg', 'Havan bir sır verdi: Eve dönmek için yüz can kurtarmam gerekiyordu.', 4.6, 0.6, 'storytelling, mysterious'),
    'n5': ('oz_n5.wav', 'ayseg', 'Cadılıkla suçlandım. Limanda koleraya, mahallede kirli bir çeşmeye karşı savaştım.', 5.6, 0.6, 'storytelling, intense'),
    'n6': ('oz_n6.wav', 'ayseg', 'Sonra öğrendim: Gerçek Ayşe, benim bedenimde, iki bin yirmi altıdaydı.', 4.8, 0.6, 'storytelling, surprised'),
    'n7': ('oz_n7.wav', 'ayseg', 'Havanın sırrı, yüz yıl önce yaşamış Attar Lokman Efendi\'ye çıkıyordu.', 4.8, 0.6, 'storytelling, mysterious'),
    'n8': ('oz_n8.wav', 'ayseg', 'Veba geldi, havan çatladı... Ama yüzüncü canda, ikimiz de evimize döndük.', 5.4, 0.6, 'storytelling, emotional'),
    'n9': ('oz_n9.wav', 'ayseg', 'Şimdi havan yeni birini seçti. Final sezonu başladı. Kaçırmayın!', 4.6, 0.6, 'storytelling, exciting, inviting'),
}
# replik -> görsel(ler) (story/kare altında); birden fazlaysa süre eşit bölünür
KARE = {
    'n1': ['ozet_b1a.png'],
    'n2': ['ozet_b1b.png'],
    'n3': ['ozet_b2a.png', 'ozet_b2b.png'],
    'n4': ['bolum3.png'],
    'n5': ['bolum4.png', 'bolum5.png', 'bolum6.png'],
    'n6': ['bolum8.png'],
    'n7': ['bolum11.png', 'bolum12.png'],
    'n8': ['bolum13.png', 'bolum14.png', 'bolum16.png'],
    'n9': ['ozet_b17.png'],
}
SPLITS = {}
