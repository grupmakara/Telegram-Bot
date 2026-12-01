#!/bin/bash
# Tarifle ses (VoxCPM2, referans kopyalamadan) ile bölüm üretimi. Çıktı ses8/. Kullanım: ./uret_tarif.sh 12
cd "$(dirname "$0")"
export SES=ses8 TARIF=1 DUZEN=0 CFG=2.0 ADIM=25
for e in "$@"; do echo "=== bolum$e $(date +%H:%M)"; ./uret_vox.sh $e; done
echo "=== TARIF BITTI $(date +%H:%M)"
