#!/bin/bash
# 2. sezonu gerçekçi profille yeniden üretir (VoxCPM2: tempo/kompresör yok, ADIM=25, CFG=1.6; çıktı ses7/).
# Kaldığı yerden devam eder (var olan sesler atlanır). Kullanım: nohup setsid ./uret_s2_gercekci.sh &
cd "$(dirname "$0")"
export SES=ses7 DUZEN=0 CFG=1.6 ADIM=25
for e in ${@:-9 10 11 12 13 14 15 16}; do
  echo "=== bolum$e $(date +%H:%M)"
  ./uret_vox.sh $e
done
echo "=== HEPSI BITTI $(date +%H:%M)"
