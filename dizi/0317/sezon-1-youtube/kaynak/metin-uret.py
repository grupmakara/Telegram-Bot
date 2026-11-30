#!/usr/bin/env python3
"""bolumler.json'daki zamanlarla YouTube başlık/açıklama dosyasını (YOUTUBE.md) yazar."""
import json, os
PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ch = json.load(open(os.path.join(PROJ, "bolumler.json")))
zaman = "\n".join(f"{c['zaman']} {c['baslik']}" for c in ch)

md = f"""# 03:17 — YouTube metinleri

## 1. Uzun video (Sezon 1, tüm bölümler, 16:9)

### Başlık seçenekleri (önerilen ilk sırada)
1. **Her Gece 03:17'de Kendi Kendine Açılan Radyo | 03:17 — Sezon 1 (Tüm Bölümler)**
2. Fişi Takılı Olmayan Radyo Her Gece Bir İsim Okuyor… Sonuncusu Benimdi | 03:17 Sezon 1
3. 40 Yıldır 03:17'de Duran Saat ve 7 İsimlik Liste | Türkçe Gizem Dizisi — 03:17
4. Babamın Daktilosunda Benim Adım Vardı (Ben Doğmadan 5 Yıl Önce) | 03:17 Sezon 1

### Açıklama (kopyala–yapıştır)
```
Her gece saat 03:17'de, fişi takılı olmayan, içinde pil olmayan eski bir radyo kendi kendine açılıyor. Bir kadın sesi tek bir isim okuyor. Ertesi sabah o kişi, kırk yıldır kimsenin girmediği Daire 7'de bulunuyor: yaşıyor… ama tek kelime etmiyor.

Polis radyoyu bir radyo tamircisine, Kerem'e getiriyor. Ve bir gece radyo, Kerem'in adını okumaya başlıyor.

03:17, Türkçe anlatımlı bir gizem dizisi. Bu videoda Sezon 1'in beş bölümünün tamamı var.

⏱ Bölümler
{zaman}

🔔 Sezon 2 geliyor. Kaçırmamak için abone ol ve bildirimleri aç.
💬 Sence radyo neden 03:17'de açılıyor? Teorini yorumlara yaz; en iyi teoriler Sezon 2'de karşılık bulabilir.

Bu bir kurgudur. İsimler, yerler ve olaylar hayal ürünüdür; gerçek kişilerle benzerlik tesadüftür.

#0317 #gizem #korku #türkçehikaye #gerilim #radyo #dizi #creepypasta
```

### Etiketler (Tags)
```
03:17, gizem, gizem dizisi, türkçe gizem, korku hikayesi, gerilim, türkçe hikaye, gece 3, radyo, gizemli radyo, daire 7, creepypasta türkçe, korku dizisi, kısa dizi, animasyon hikaye, anlatım, sesli hikaye, paranormal, kayıp frekans, 103.17
```

### Küçük resim (thumbnail) önerisi
Kırmızı LED saatte **03:17**, yanında büyük harflerle **"RADYO ADIMI OKUDU"**; arka planda kehribar ışıklı radyo kadranı. Videodaki giriş kartı (`kareler/frame-00-at-0.5s.png`) temel olarak kullanılabilir.

---

## 2. Shorts / Reels / TikTok (her bölüm ayrı, dikey)

### Bölüm 1 · Frekans
- **Başlık:** Fişi takılı değil, pili yok… ama her gece 03:17'de açılıyor 📻 | 03:17 Bölüm 1
- **Açıklama:**
```
Her gece 03:17'de bu radyo kendi kendine açılıyor ve tek bir isim okuyor. Ertesi sabah o kişi kırk yıldır kimsenin girmediği bir dairede bulunuyor. Bu gece okunan isim… benimdi.
Bölüm 2 için takip et. 👁
#0317 #gizem #korku #türkçehikaye #shorts
```

### Bölüm 2 · Daire 7
- **Başlık:** Kırk yıldır kimsenin girmediği daire… ve 7 isimlik liste | 03:17 Bölüm 2
- **Açıklama:**
```
Radyonun okuduğu kişilerin bulunduğu Daire 7'ye girdim. Saat hâlâ 03:17'de duruyordu. Lambaların arasında bir liste vardı: yedi isim, altısının üstü çizili. Yedincisi benim adımdı. Liste 1985 tarihli. Ben 1990'da doğdum.
#0317 #gizem #korku #türkçehikaye #shorts
```

### Bölüm 3 · Babamın Adı
- **Başlık:** Listeyi kim yazdı? Cevap babamın daktilosundaydı | 03:17 Bölüm 3
- **Açıklama:**
```
Listedeki her A harfinin sağ ayağı kırıktı. Her daktilonun bir parmak izi vardır. Babamın sandığındaki daktiloyla adımı yazdım… aynı kırık A. Sandığın kapağında bir not: "103.17. Asla açma." O gece radyoyu 103.17'ye çevirdim.
#0317 #gizem #korku #türkçehikaye #shorts
```

### Bölüm 4 · 103.17
- **Başlık:** Radyodan 30 yıl önce ölen babamın sesi geldi | 03:17 Bölüm 4
- **Açıklama:**
```
Bir kayıt değildi. Beni duyuyordu. Babam 1985'te bu frekansı bulmuş, her gece bir isim yazmış. Yedinci ismi frekans kendisi seçmiş: beni. Sonra o kadın sesi geri geldi: "Sıra sende, Kerem."
#0317 #gizem #korku #türkçehikaye #shorts
```

### Bölüm 5 · Son Frekans (Sezon Finali)
- **Başlık:** İki radyo aynı frekansta çalarsa… | 03:17 Sezon Finali
- **Açıklama:**
```
Babamın notunda tek bir kural vardı: iki radyo aynı frekansta çalarsa kapı kapanır. Saat 03:16'da Daire 7'ye girdim. Kırk yıldır ilk kez saat 03:18'i gösterdi. Ama dün gece telefonumdaki radyo uygulaması kendi kendine açıldı… ve okuduğu isim seninkiydi.
Sezon 2 için takip et.
#0317 #gizem #korku #türkçehikaye #shorts
```

---

## Yayın önerisi
- Önce 5 bölümü **2 günde bir** Shorts olarak yayınla; her birinin sonunda "devamı profilde" yaz.
- 5. bölümden 1–2 gün sonra uzun videoyu yayınla; Shorts açıklamalarına uzun videonun bağlantısını ekle.
- Uzun videonun ilk 30 saniyesi giriş kartı + Bölüm 1'in kancası: başlıktaki vaat ilk 10 saniyede görünür.
"""
open(os.path.join(PROJ, "YOUTUBE.md"), "w").write(md)
print("ok")
