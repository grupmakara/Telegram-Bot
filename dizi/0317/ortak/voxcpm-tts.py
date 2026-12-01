#!/opt/voxcpm/bin/python
"""03:17 dizisi - VoxCPM2 (Apache-2.0) ile yerel, ücretsiz Türkçe seslendirme.

Anlatıcı sesi, VoxCPM2'nin tarifle tasarladığı sestir
("Orta yaşlı bir erkek, alçak, gergin ve fısıltıya yakın bir ses").
Ses her seferinde aynı kalsın diye bu tasarım örneği (ses-referans/anlatici.wav)
referans alınıp klonlanır.

Kullanım (proje kökünden ya da herhangi bir yerden):
  /opt/voxcpm/bin/python dizi/0317/ortak/voxcpm-tts.py "Metin" cikti.wav
  /opt/voxcpm/bin/python dizi/0317/ortak/voxcpm-tts.py metin.txt cikti.wav
  ... --stil "(biraz daha yavaş, korkmuş)"   # isteğe bağlı ek stil
  ... --tarif "(Genç bir kadın, sakin ses)"   # klon yerine yeni ses tasarla
"""
import argparse, os, sys, time
from pathlib import Path

REF = Path(__file__).resolve().parent / "ses-referans"

def main():
    p = argparse.ArgumentParser()
    p.add_argument("metin", help="Metin ya da .txt dosya yolu")
    p.add_argument("cikti", help="Çıktı .wav")
    p.add_argument("--ses", default="anlatici", help="ses-referans/<ad>.wav + <ad>.txt (varsayılan: anlatici)")
    p.add_argument("--stil", default="", help="Klona eklenecek stil, ör. '(daha yavaş, fısıltı)'")
    p.add_argument("--tarif", default="", help="Klon yerine tarifle yeni ses tasarla")
    p.add_argument("--cfg", type=float, default=2.0)
    p.add_argument("--adim", type=int, default=10, help="inference_timesteps")
    a = p.parse_args()

    metin = Path(a.metin).read_text(encoding="utf-8").strip() if a.metin.endswith(".txt") and Path(a.metin).is_file() else a.metin
    import soundfile as sf
    from voxcpm import VoxCPM

    t = time.time()
    m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
    kw = dict(cfg_value=a.cfg, inference_timesteps=a.adim)
    if a.tarif:
        kw["text"] = a.tarif + metin
    else:
        wav_ref, txt_ref = REF / f"{a.ses}.wav", REF / f"{a.ses}.txt"
        if not wav_ref.is_file():
            sys.exit(f"Referans ses yok: {wav_ref}")
        kw.update(text=a.stil + metin, reference_wav_path=str(wav_ref))
        if txt_ref.is_file():
            kw.update(prompt_wav_path=str(wav_ref), prompt_text=txt_ref.read_text(encoding="utf-8").strip())
    wav = m.generate(**kw)
    sr = m.tts_model.sample_rate
    os.makedirs(os.path.dirname(os.path.abspath(a.cikti)), exist_ok=True)
    sf.write(a.cikti, wav, sr)
    print(f"{a.cikti}: {len(wav)/sr:.1f} sn ses, {time.time()-t:.0f} sn sürdü")

if __name__ == "__main__":
    main()
