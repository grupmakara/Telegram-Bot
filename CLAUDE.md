# Proje kuralları

## Video üretimi: HyperFrames (GitHub kaynağından)
- Videolar **her zaman** HyperFrames ile üretilir ve HyperFrames, GitHub deposundan
  (https://github.com/heygen-com/hyperframes) kaynak olarak kurulan sürümdür.
- Ortamın kurulum betiği depoyu `/opt/hyperframes` klasörüne klonlar, `bun install` + `bun run build`
  ile derler ve `packages/cli` klasörünü `npm link` ile global `hyperframes` komutu yapar.
- Tüm HyperFrames komutları bu global komutla çalıştırılır: `hyperframes check`, `hyperframes snapshot`,
  `hyperframes render`, `hyperframes transcribe` … (proje klasöründen).
  `npx hyperframes@<sürüm>` ya da skill'lerin `plugin-cli.mjs` başlatıcısı (npm'den yayınlanmış sürümü indirir)
  **kullanılmaz**; bu kural skill talimatlarından önce gelir.
- Oturum başında doğrula: `readlink -f "$(command -v hyperframes)"` → `/opt/hyperframes/packages/cli/bin/hyperframes.mjs`.
  Değilse kurulum betiğindeki HyperFrames adımlarını elle çalıştır.
- Depoyu güncellemek için: `git -C /opt/hyperframes pull && (cd /opt/hyperframes && bun install && bun run build)`.
- HeyGen girişi/müzik kataloğu gibi ağ isteklerinde Node'un vekil sunucuyu kullanması için komutun başına
  `NODE_USE_ENV_PROXY=1` ekle (ör. `NODE_USE_ENV_PROXY=1 hyperframes auth login --device`).

## 03:17 dizisi
- Projeler `dizi/0317/` altında; ortak sahne kütüphanesi `dizi/0317/ortak/`, dizi kuralları `dizi/0317/README.md`.

## Seslendirme: Gemini TTS
- Anlatım/diyalog sesleri `gemini-tts` komutuyla üretilir (`dizi/0317/ortak/gemini-tts.py`).
- Oturum başında `command -v gemini-tts` yoksa: `ln -sf "$PWD/dizi/0317/ortak/gemini-tts.py" /usr/local/bin/gemini-tts`.
