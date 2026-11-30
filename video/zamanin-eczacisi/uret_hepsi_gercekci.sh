#!/bin/bash
# 2. sezon bitince 1. sezon (1-8) ve final sezonu (17-24) gerçekçi profille yeniden üretilir.
cd "$(dirname "$0")"
while pgrep -f "uret_s2_gercekci.sh 11" >/dev/null; do sleep 30; done
./uret_s2_gercekci.sh ${@:-1 2 3 4 5 6 7 8 17 18 19 20 21 22 23 24}
