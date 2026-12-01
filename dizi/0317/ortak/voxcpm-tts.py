#!/opt/voxcpm/bin/python
"""03:17 dizisi - VoxCPM2 (Apache-2.0) ile yerel, ücretsiz Türkçe seslendirme.

Anlatıcı sesi, VoxCPM2'nin tarifle tasarladığı sestir
("Orta yaşlı bir erkek, alçak, gergin ve fısıltıya yakın bir ses").
Ses her seferinde aynı kalsın diye bu tasarım örneği (ses-referans/anlatici.wav)
referans alınıp klonlanır.

Tek metin:
  /opt/voxcpm/bin/python dizi/0317/ortak/voxcpm-tts.py "Metin" cikti.wav [--stil "(daha yavaş, korkmuş)"]

Duygulu bölüm metni (.txt, model bir kez yüklenir):
  /opt/voxcpm/bin/python dizi/0317/ortak/voxcpm-tts.py anlatim.txt anlatim-ham.wav
  - Her dolu satır ayrı seslendirilir; satır başındaki "(…)" o satırın duygusu/tonudur.
  - "---" satırı uzun duraklama (sahne geçişi) ekler.
  - Satır başı "#" yorumdur.

Yeni ses tasarlamak için: --tarif "(Genç bir kadın, sakin ses)"
"""
import argparse, os, re, sys, time
from pathlib import Path

REF = Path(__file__).resolve().parent / "ses-referans"
STIL = re.compile(r"^\s*(\([^)]*\))\s*(.*)$")

def satirlar(girdi):
    if girdi.endswith(".txt") and Path(girdi).is_file():
        out = []
        for s in Path(girdi).read_text(encoding="utf-8").splitlines():
            s = s.strip()
            if not s or s.startswith("#"):
                continue
            out.append(None if s == "---" else s)
        return out
    return [girdi]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("metin", help="Metin ya da .txt dosya yolu")
    p.add_argument("cikti", help="Çıktı .wav")
    p.add_argument("--ses", default="anlatici", help="ses-referans/<ad>.wav + <ad>.txt (varsayılan: anlatici)")
    p.add_argument("--stil", default="", help="Satırında stil olmayanlara eklenecek stil, ör. '(daha yavaş)'")
    p.add_argument("--tarif", default="", help="Klon yerine tarifle yeni ses tasarla")
    p.add_argument("--cfg", type=float, default=2.0)
    p.add_argument("--adim", type=int, default=10, help="inference_timesteps")
    p.add_argument("--ara", type=float, default=0.35, help="Satırlar arası sessizlik (sn)")
    p.add_argument("--sahne", type=float, default=0.9, help="'---' sessizliği (sn)")
    a = p.parse_args()

    import numpy as np, soundfile as sf
    from voxcpm import VoxCPM

    t0 = time.time()
    m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
    sr = m.tts_model.sample_rate
    wav_ref, txt_ref = REF / f"{a.ses}.wav", REF / f"{a.ses}.txt"
    if not a.tarif and not wav_ref.is_file():
        sys.exit(f"Referans ses yok: {wav_ref}")

    parcalar, ilk = [], True
    liste = satirlar(a.metin)
    for i, s in enumerate(liste, 1):
        if s is None:
            parcalar.append(np.zeros(int(sr * a.sahne), dtype=np.float32)); continue
        mt = STIL.match(s)
        stil, govde = (mt.group(1), mt.group(2)) if mt else (a.stil, s)
        kw = dict(cfg_value=a.cfg, inference_timesteps=a.adim)
        if a.tarif:
            kw["text"] = a.tarif + govde
        elif stil:
            # Duygu kontrolü: referans klon + stil (VoxCPM2 "cloning with style control")
            kw.update(text=stil + govde, reference_wav_path=str(wav_ref))
        else:
            kw.update(text=govde, reference_wav_path=str(wav_ref))
            if txt_ref.is_file():
                kw.update(prompt_wav_path=str(wav_ref), prompt_text=txt_ref.read_text(encoding="utf-8").strip())
        t = time.time()
        w = np.asarray(m.generate(**kw), dtype=np.float32)
        print(f"[{i}/{len(liste)}] {len(w)/sr:.1f} sn ({time.time()-t:.0f} sn) {stil} {govde}", flush=True)
        if not ilk:
            parcalar.append(np.zeros(int(sr * a.ara), dtype=np.float32))
        parcalar.append(w); ilk = False

    wav = np.concatenate(parcalar)
    os.makedirs(os.path.dirname(os.path.abspath(a.cikti)), exist_ok=True)
    sf.write(a.cikti, wav, sr)
    print(f"{a.cikti}: {len(wav)/sr:.1f} sn ses, toplam {time.time()-t0:.0f} sn")

if __name__ == "__main__":
    main()
