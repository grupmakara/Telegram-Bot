#!/bin/bash
# VoxCPM2 ile seslendir -> Whisper ile doğrula -> hatalıları yeniden üret (en fazla 3 tur) -> render + miks
# Kullanım: ./uret_vox.sh 4 5 6 7 8
cd "$(dirname "$0")"; export HF_HUB_DISABLE_XET=1
B=""; for e in "$@"; do B="$B bolum$e"; done
./hazirla.sh
for tur in 0 1 2 3; do
  # aynı anda tek VoxCPM2 (bellek): kilit
  SEED_EK=$((tur * 101)) SES_DIR=${SES:-ses6} flock /tmp/voxcpm.lock /opt/voxcpm/bin/python -u vox_uret.py $B
  SES_DIR=${SES:-ses6} python3 -u dogrula.py $B 2>/dev/null > dogrula_tur$tur.log
  kotu=$(grep "YENİDEN ÜRETİLECEK" dogrula_tur$tur.log | sed 's/.*: //')
  echo "tur $tur: $kotu"
  [ "$kotu" = "yok" ] && break
  [ $tur -lt 3 ] && for f in $kotu; do rm -f ${SES:-ses6}/$f; done
done
./render_vox.sh "$@"
