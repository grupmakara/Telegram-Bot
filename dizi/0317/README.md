# 03:17 — gizem dizisi (dikey, 9:16)

Her gece 03:17'de kendi kendine açılan, fişsiz ve pilsiz eski bir radyo, her gece bir isim okur. Ertesi sabah o kişi,
kırk yıldır kimsenin girmediği **Daire 7**'de bulunur: yaşıyordur, ama tek kelime etmez. Anlatıcı, radyoyu inceleyen
tamircidir. Bölüm 1'in sonunda radyo onun adını okumaya başlar ("Kere—") ve parazit keser.

## Bölümler
| # | Ad | Süre | Durum |
|---|----|------|-------|
| 1 | Frekans | 65 sn | hazır (`bolum-01/`) |
| 2 | Daire 7 | 77 sn | hazır (`bolum-02/`) — dairedeki ikinci radyoda 7 isimlik liste; 7. isim Kerem Aydın, tarih 24 Kasım 1985 (Kerem 1990'da doğdu); radyo gün ortasında açılır: "Hoş geldin, Kerem." |
| 3 | Babamın Adı | 80 sn | hazır (`bolum-03/`) — listedeki kırık "A" harfi babasının daktilosuna çıkar; sandıkta not: "103.17. Asla açma." |
| 4 | 103.17 | 83 sn | hazır (`bolum-04/`) — radyodan babasının sesi; listeyi neden yazdığını anlatır; "Sıra sende, Kerem." |
| 5 | Son Frekans (sezon finali) | 79 sn | hazır (`bolum-05/`) — iki radyo aynı frekansta; saat 40 yıl sonra 03:18; telefon uygulaması izleyicinin adını okur |

**Sezon 1 uzun video (16:9):** `sezon-1-youtube/` — `python3 kaynak/cerceveleri-uret.py`, kareleri al, `python3 kaynak/birlestir.py`. Başlık/açıklamalar `sezon-1-youtube/YOUTUBE.md`.
**Gemini TTS:** `ortak/gemini-tts.py` (global komut `gemini-tts`; kurulum: `ln -sf "$PWD/dizi/0317/ortak/gemini-tts.py" /usr/local/bin/gemini-tts`). Varsayılan model `gemini-3.8-flash-tts` (`GEMINI_TTS_MODEL` ile değişir); anahtar `GEMINI_API_KEY`, bulut oturumunda vekil sunucu ekler.
**Ortak sahne kütüphanesi:** `ortak/kutuphane.py` (saat, kadran, radyo, kâğıt, lambalar, oda, kapı, siluetler, telefon, kapanış) ve `ortak/ses.py`.

## Dizinin değişmez kuralları (her bölümde aynı kalsın)
- Açılış karesi: kırmızı LED **03:17** + tek cümlelik kanca. Bitiş: aynı LED + "BÖLÜM N · AD".
- Renk: ceviz ağacı, kehribar kadran ışığı, tek vurgu rengi kırmızı (LED, damga, son kelime).
- Yazı: Oswald (altyazı/başlık), Courier Prime (daktilo: isimler, delil etiketi).
- Baba sesi: Gemini TTS `Algenib` + radyo filtresi; altyazısı amber ve italik.
- Ses: anlatıcı Gemini TTS `Charon` (gergin, kısık, 1,1–1,15× hız); radyodaki kadın `Kore` + radyo filtresi.
- Müzik: HeyGen kataloğu `08ad1999` (karanlık, gizemli piyano) dizinin teması; sesin ~11 dB altında, kapanışta yükselir. Sürekli parazit yok.
- Her bölüm bir isimle / bir cümleyle yarıda kesilir.

## Yeni bölüm nasıl yapılır
1. Metni yaz, `gemini-tts` ile seslendir (ör. `gemini-tts -v Charon -s 1.1 -f anlatim.txt anlatim.wav`; `gemini-tts -h`).
2. `hyperframes transcribe anlatim.wav --model small --language tr` ile kelime zamanlarını al.
3. `bolum-01/` klasörünü kopyala, sahneleri yeni hikâyeye göre düzenle, `hyperframes check` → `hyperframes render`.
