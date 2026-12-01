#!/usr/bin/env python3
"""Gemini TTS: metni seslendirip WAV/MP3 dosyasına yazar.

Kullanım:
  gemini-tts "Metin" cikti.wav                    # varsayılan ses Charon
  gemini-tts -v Kore -s 1.1 "Metin" cikti.wav     # ses + hız (ffmpeg atempo)
  gemini-tts -f metin.txt cikti.wav               # metni dosyadan oku
  gemini-tts -p "Gergin, kısık sesle fısılda:" "Metin" cikti.wav   # üslup talimatı
  gemini-tts --sesler                             # hazır ses adları

Anahtar: GEMINI_API_KEY ortam değişkeni; yoksa istek anahtarsız gider
(bulut oturumunda vekil sunucu kimliği kendisi ekler).
"""
import argparse, base64, json, os, subprocess, sys, tempfile, time, urllib.error, urllib.request

API = "https://generativelanguage.googleapis.com/v1beta/models"
VARSAYILAN_MODEL = os.environ.get("GEMINI_TTS_MODEL", "gemini-3.8-flash-tts")
SESLER = ("Zephyr Puck Charon Kore Fenrir Leda Orus Aoede Callirrhoe Autonoe Enceladus Iapetus "
          "Umbriel Algieba Despina Erinome Algenib Rasalgethi Laomedeia Achernar Alnilam Schedar "
          "Gacrux Pulcherrima Achird Zubenelgenubi Vindemiatrix Sadachbia Sadaltager Sulafat").split()


def istek(model, govde):
    basliklar = {"Content-Type": "application/json"}
    if os.environ.get("GEMINI_API_KEY"):
        basliklar["x-goog-api-key"] = os.environ["GEMINI_API_KEY"]
    req = urllib.request.Request(f"{API}/{model}:generateContent",
                                 data=json.dumps(govde).encode(), headers=basliklar)
    for deneme in range(4):
        try:
            return json.load(urllib.request.urlopen(req, timeout=300))
        except urllib.error.HTTPError as e:
            hata = e.read().decode(errors="replace")
            if e.code in (429, 500, 502, 503, 504) and deneme < 3:
                time.sleep(2 ** deneme * 3)
                continue
            sys.exit(f"Gemini TTS hatası {e.code}: {hata[:500]}")


def main():
    ap = argparse.ArgumentParser(description="Gemini TTS ile seslendirme")
    ap.add_argument("metin", nargs="?", help="Seslendirilecek metin (ya da -f)")
    ap.add_argument("cikti", nargs="?", help="Çıktı dosyası (.wav, .mp3 …)")
    ap.add_argument("-f", "--dosya", help="Metni bu dosyadan oku")
    ap.add_argument("-v", "--ses", default="Charon", help="Hazır ses adı (varsayılan Charon)")
    ap.add_argument("-m", "--model", default=VARSAYILAN_MODEL)
    ap.add_argument("-p", "--uslup", default="", help="Metnin önüne eklenen üslup talimatı")
    ap.add_argument("-s", "--hiz", type=float, default=1.0, help="Hız çarpanı, ör. 1.1")
    ap.add_argument("--sesler", action="store_true", help="Ses adlarını listele")
    a = ap.parse_args()

    if a.sesler:
        print("\n".join(SESLER)); return
    if a.dosya:
        a.cikti = a.cikti or a.metin
        a.metin = open(a.dosya, encoding="utf-8").read().strip()
    if not a.metin or not a.cikti:
        ap.error("metin ve çıktı dosyası gerekli")

    prompt = f"{a.uslup.strip()} {a.metin}".strip() if a.uslup else a.metin
    govde = {"contents": [{"parts": [{"text": prompt}]}],
             "generationConfig": {"responseModalities": ["AUDIO"],
                                  "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": a.ses}}}}}
    d = istek(a.model, govde)
    try:
        pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    except (KeyError, IndexError):
        sys.exit("Yanıtta ses yok: " + json.dumps(d)[:500])

    with tempfile.NamedTemporaryFile(suffix=".pcm", delete=False) as t:
        t.write(pcm)
    filtre = ["-filter:a", f"atempo={a.hiz}"] if a.hiz != 1.0 else []
    try:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", "24000", "-ac", "1",
                        "-i", t.name, *filtre, a.cikti], check=True)
    finally:
        os.unlink(t.name)
    print(f"{a.cikti}  ({len(pcm) / 48000 / a.hiz:.1f} sn, {a.ses}, {a.model})")


if __name__ == "__main__":
    main()
