# VoiceStudio duygu denemesi

Kaynak: https://github.com/debpalash/VoiceStudio (0.5.9-beta.11), CPU üzerinde backend API ile.

- `00_ornek_ses.wav` — OmniVoice voice design ile tasarlanan örnek ses (kadın, genç yetişkin, orta perde, Türkçe, seed 42).
- `ov_*.wav` — OmniVoice (Türkçe) ifade etiketleri: [laughter], [sigh], [surprise-oh], [surprise-wa],
  [question-en], [confirmation-en], [dissatisfaction-hnn] ve `whisper` stili. Örnek ses referans alınarak klonlandı.
- `it_*.wav` — IndexTTS 2.5, aynı örnek sesle 8 duygu vektörü (mutlu, kızgın, üzgün, korkmuş, iğrenmiş,
  melankolik, şaşkın, sakin; her biri 0.8) + nötr. IndexTTS Türkçe desteklemediği için metin İngilizce.
- `cb_*.wav` — Chatterbox Multilingual (açık kaynak, resemble-ai/chatterbox @ ab55923, MIT), CPU, Türkçe, aynı örnek ses referans.
  Chatterbox'ta ayrı duygu etiketi yok; duygu metinden ve `exaggeration` (yoğunluk) + `cfg_weight` ayarından gelir.
  `cb_01..08`: 8 duygu için duygusal Türkçe cümleler (exaggeration 0.25–1.3).
  `cb_yogunluk_*`: aynı cümle, exaggeration 0.25 / 0.5 / 1.0 / 1.5 / 2.0.
