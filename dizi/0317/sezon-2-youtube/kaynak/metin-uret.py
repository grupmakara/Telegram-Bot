#!/usr/bin/env python3
"""bolumler.json'daki zamanlarla Sezon 2 YouTube başlık/açıklama dosyasını (YOUTUBE.md) yazar."""
import json, os
PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ch = json.load(open(os.path.join(PROJ, "bolumler.json")))
zaman = "\n".join(f"{c['zaman']} {c['baslik']}" for c in ch)

md = f"""# 03:17 — Sezon 2 "Dinleyici" · YouTube metinleri

## 1. Uzun video (Sezon 2, tüm bölümler, 16:9)

### Başlık seçenekleri (önerilen ilk sırada)
1. **Telefonumdaki Radyo Uygulaması Adımı Okudu | 03:17 — Sezon 2 (Tüm Bölümler)**
2. Yıllardır İsimleri Okuyan Ses… Benim Sesimmiş | 03:17 Sezon 2
3. Silinmeyen Uygulama, Kayıp Tamirci ve 1985'te Donmuş Bir Kule | Türkçe Gizem Dizisi
4. 03:17 Sezon 2: Dinleyici — Frekans Artık Her Telefonda

### Açıklama (kopyala–yapıştır)
```
Sezon 1'in sonunda radyo uygulaması bir isim okumuştu: seninkini.

Deniz, gece vardiyasında çalışan bir hemşire. Bir gece saat 03:17'de telefonunda hiç indirmediği bir radyo uygulaması kendi kendine açılıyor ve onun adını okuyor. Uygulamayı siliyor; geri geliyor. Sonra bilinmeyen bir numaradan mesaj: "Uygulamayı silme. Dinlemeye devam et. — Kerem Aydın." Bir yıldır kayıp olan radyo tamircisi.

03:17, Türkçe anlatımlı bir gizem dizisi. Bu videoda Sezon 2'nin beş bölümünün tamamı var.

⏱ Bölümler
{zaman}

▶ Sezon 1'i izlemediysen önce onu izle: hikâye orada başlıyor.
🔔 Sezon 3 geliyor. Kaçırmamak için abone ol ve bildirimleri aç.
💬 Kasetteki çocuk kim? 88.88'de ne var? Teorini yorumlara yaz.

Bu bir kurgudur. İsimler, yerler ve olaylar hayal ürünüdür; gerçek kişilerle benzerlik tesadüftür.

#0317 #gizem #korku #türkçehikaye #gerilim #radyo #dizi #creepypasta
```

### Etiketler (Tags)
```
03:17, 03:17 sezon 2, gizem dizisi, türkçe gizem, korku hikayesi, gerilim, türkçe hikaye, gece 3, radyo uygulaması, gizemli uygulama, telefon korku, radyo kulesi, creepypasta türkçe, korku dizisi, sesli hikaye, paranormal, 103.17, 88.88
```

### Küçük resim (thumbnail) önerisi
Karanlıkta parlayan bir telefon ekranında **103.17** ve altında **"ŞİMDİ OKUNUYOR: SEN"**; köşede kırmızı LED **03:17**.

---

## 2. Shorts / Reels / TikTok (her bölüm ayrı, dikey)

### Bölüm 1 · Uygulama
- **Başlık:** Hiç indirmediğim uygulama 03:17'de açıldı ve adımı okudu 📱 | 03:17 S2B1
- **Açıklama:**
```
Uygulamayı sildim. Telefonu kapattım. Açtığımda hâlâ oradaydı. Sonra bir mesaj geldi: "Uygulamayı silme. — Kerem Aydın." Ama Kerem bir yıldır kayıptı.
#0317 #gizem #korku #türkçehikaye #shorts
```

### Bölüm 2 · Tamirci
- **Başlık:** Kayıp tamirciyi bulduk: "Frekansı kapatmadım, taşıdım" | 03:17 S2B2
- **Açıklama:**
```
Kepenkleri inik bir dükkân, raflarda onlarca aynı radyo. Kerem: "Artık her telefonda bir alıcı var. Ve liste yeniden yazılıyor." Listenin ikinci satırında Daire 7'den kurtulan ilk kişi: Emre Kaya — "Yeniden."
#0317 #gizem #korku #türkçehikaye #shorts
```

### Bölüm 3 · Kule
- **Başlık:** Sinyal 1985'te kapatılan bir kuleden geliyordu | 03:17 S2B3
- **Açıklama:**
```
Uygulamanın geliştiricisi yok; sadece bir imza: S.A. Kulenin verici odasında takvim 24 Kasım 1985'i gösteriyor, mikrofonun kırmızı ışığı yanıyor. Mikrofonun önünde sırtı dönük bir adam. Kerem fısıldıyor: "Baba?"
#0317 #gizem #korku #türkçehikaye #shorts
```

### Bölüm 4 · Okuyucu
- **Başlık:** Yıllardır isimleri okuyan ses… benim sesimmiş | 03:17 S2B4
- **Açıklama:**
```
Selim bir gün bile yaşlanmamış. "Frekans bir ses ister. Okuyan, listeye yazılmaz." Peki o kadın sesi kimin? "Seksen beşten beri, her gece, sen okuyorsun." Kasetin üstünde benim el yazımla yarının tarihi vardı.
#0317 #gizem #korku #türkçehikaye #shorts
```

### Bölüm 5 · Son Okuyucu (Sezon Finali)
- **Başlık:** Bu sefer bir insanın değil, frekansın adını okudum | 03:17 Sezon 2 Finali
- **Açıklama:**
```
03:17'de mikrofonun başına oturdum ve frekansın adını okudum: 103.17. Bütün şehrin ışıkları titredi, saatler 03:18'i gösterdi. Ama eve gelip kaseti çalınca bir çocuk sesi duydum: "Seksen sekiz nokta seksen sekiz."
Sezon 3 için takip et.
#0317 #gizem #korku #türkçehikaye #shorts
```

---

## Yayın önerisi
- Sezon 1 uzun videosunun açıklamasına ve sabit yorumuna Sezon 2 bağlantısını ekle.
- Shorts'ları 2 günde bir yayınla; 5. bölümden 1–2 gün sonra Sezon 2 uzun videosunu yayınla.
- Bir oynatma listesi aç: "03:17 · Tüm Sezonlar" (Sezon 1 uzun video → Sezon 2 uzun video).
"""
open(os.path.join(PROJ, "YOUTUBE.md"), "w").write(md)
print("ok")
