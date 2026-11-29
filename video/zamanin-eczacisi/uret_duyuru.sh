#!/bin/bash
# Kısa duyuru videosu: seslendir + doğrula (2 tur) + render + miks (2 dakika kuralı yok)
# Kullanım: ./uret_duyuru.sh duyuru8
cd "$(dirname "$0")"; export HF_HUB_DISABLE_XET=1
M=$1; P=$(python3 -c "import sys; sys.path.insert(0,'.'); import $M; print($M.OUT)")
[ -d $P ] || cp -r sablon $P
for tur in 0 1 2; do
  SEED_EK=$((tur * 101)) SES_DIR=ses6 flock /tmp/voxcpm.lock /opt/voxcpm/bin/python -u vox_uret.py $M
  SES_DIR=ses6 python3 -u dogrula.py $M 2>/dev/null > dogrula_$M.log
  kotu=$(grep "YENİDEN ÜRETİLECEK" dogrula_$M.log | sed 's/.*: //'); echo "tur $tur: $kotu"
  [ "$kotu" = "yok" ] && break
  [ $tur -lt 2 ] && for f in $kotu; do rm -f ses6/$f; done
done
SES_DIR=ses6 PAD_OUT=0.5 python3 motor.py $M 2>&1 | grep -v -i warn
(cd $P && rm -rf .hyperframes/artifacts && npx --yes hyperframes render -o ../sessiz_$M.mp4 2>&1 | grep -E 'rendered in|rror')
python3 miks.py $P sessiz_$M.mp4 cikti/zamanin-eczacisi-$M.mp4 && echo "HAZIR: cikti/zamanin-eczacisi-$M.mp4"
