# Açık kaynak TTS karşılaştırması

Üç depo GitHub kaynağından kuruldu (`tts/kurulum-acik-kaynak-tts.sh`), aynı metinlerle örnek üretildi.

- TR: "Merhaba, ben bir yapay zekâ sesiyim. Bugün hava çok güzel, haydi birlikte yürüyüşe çıkalım."
- EN: "Hello, this is a sample voice generated with open source text to speech. The quick brown fox jumps over the lazy dog."

Anlaşılırlık, whisper.cpp (small) ile yazıya dökülerek kontrol edildi.

| Motor | Depo durumu | Türkçe | Örnekler |
|---|---|---|---|
| **Coqui TTS** (coqui-ai/TTS) | Şub 2024'ten beri güncellenmiyor (şirket kapandı), Python ≤3.11 | Var (glow-tts + hifigan; XTTS v2 ile çok daha iyi) | `coqui/` 5 dosya |
| **Mozilla TTS** (mozilla/TTS) | Şub 2021'de bırakıldı, Coqui'nin atası; Python ≤3.8, torch 1.7 | Yok | `mozilla/` 2 dosya |
| **MaryTTS** (marytts/marytts) | Java, son commit Oca 2025; 2000'lerin HMM sesleri | Var (dfki-ot), ama robotik ve "ü/ş"de takılıyor | `marytts/` 3 dosya |

## Notlar
- Coqui model kataloğundaki `coqui.gateway.scarf.sh` ve Mozilla'nın Google Drive linkleri bu ortamda engelli;
  aynı modeller Coqui'nin GitHub sürümlerinden indirildi (Mozilla için Mozilla dönemi formatındaki `v0.0.9` zip'leri).
- MaryTTS ana dalı olduğu gibi derlenmiyor/çalışmıyor; `tts/marytts-yama.diff`:
  OpenNLP modelleri (SourceForge'dan kalkmış) yerel depodan okunur, Türkçe yapılandırmasına eksik
  `JPhonemiser` eklenir ve modeli olmayan CART süre/F0 modülleri çıkarılır (5.2.1'deki fiili davranış).
- XTTS v2 (Coqui'nin en iyi modeli, Türkçe + ses klonlama) CPML lisanslı (ticari olmayan kullanım);
  lisans kabulü gerektirdiği için kurulmadı.
