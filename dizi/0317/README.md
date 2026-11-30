# 03:17 — gizem dizisi (dikey, 9:16)

Her gece 03:17'de kendi kendine açılan, fişsiz ve pilsiz eski bir radyo, her gece bir isim okur. Ertesi sabah o kişi,
kırk yıldır kimsenin girmediği **Daire 7**'de bulunur: yaşıyordur, ama tek kelime etmez. Anlatıcı, radyoyu inceleyen
tamircidir. Bölüm 1'in sonunda radyo onun adını okumaya başlar ("Kere—") ve parazit keser.

## Bölümler
| # | Ad | Süre | Durum |
|---|----|------|-------|
| 1 | Frekans | 65 sn | hazır (`bolum-01/`) |
| 2 | Daire 7 | 77 sn | hazır (`bolum-02/`) — dairedeki ikinci radyoda 7 isimlik liste; 7. isim Kerem Aydın, tarih 24 Kasım 1985 (Kerem 1990'da doğdu); radyo gün ortasında açılır: "Hoş geldin, Kerem." |
| 3 | (öneri) Babamın Adı | ~70 sn | Kerem listeyi kimin yazdığını arar; daktilonun izi onu kendi ailesine götürür |

## Dizinin değişmez kuralları (her bölümde aynı kalsın)
- Açılış karesi: kırmızı LED **03:17** + tek cümlelik kanca. Bitiş: aynı LED + "BÖLÜM N · AD".
- Renk: ceviz ağacı, kehribar kadran ışığı, tek vurgu rengi kırmızı (LED, damga, son kelime).
- Yazı: Oswald (altyazı/başlık), Courier Prime (daktilo: isimler, delil etiketi).
- Ses: anlatıcı Gemini TTS `Charon` (gergin, kısık, 1,1–1,15× hız); radyodaki kadın `Kore` + radyo filtresi.
- Müzik: HeyGen kataloğu `08ad1999` (karanlık, gizemli piyano) dizinin teması; sesin ~11 dB altında, kapanışta yükselir. Sürekli parazit yok.
- Her bölüm bir isimle / bir cümleyle yarıda kesilir.

## Yeni bölüm nasıl yapılır
1. Metni yaz, `kaynak/gemini-tts.py` ile seslendir.
2. `hyperframes transcribe anlatim.wav --model small --language tr` ile kelime zamanlarını al.
3. `bolum-01/` klasörünü kopyala, sahneleri yeni hikâyeye göre düzenle, `hyperframes check` → `hyperframes render`.
