#!/usr/bin/env bash
# Coqui TTS, Mozilla TTS ve MaryTTS'i GitHub kaynağından kurar ve örnek sesleri üretir.
# Kullanım: bash tts/kurulum-acik-kaynak-tts.sh
# Gerekenler: uv, git, curl, unzip, ffmpeg, apt (openjdk-17, espeak-ng).
set -euo pipefail

REPOS=/opt/tts-repos
MODELS=/opt/tts-models
COQUI_HOME=${XDG_DATA_HOME:-$HOME/.local/share}/tts
HERE=$(cd "$(dirname "$0")" && pwd)
OUT=$HERE/ornekler
GH=https://github.com/coqui-ai/TTS/releases/download

TR="Merhaba, ben bir yapay zekâ sesiyim. Bugün hava çok güzel, haydi birlikte yürüyüşe çıkalım."
EN="Hello, this is a sample voice generated with open source text to speech. The quick brown fox jumps over the lazy dog."

command -v espeak-ng >/dev/null && [ -d /usr/lib/jvm/java-17-openjdk-amd64 ] \
  || { apt-get update -q && apt-get install -y -q openjdk-17-jdk-headless espeak-ng; }

mkdir -p "$REPOS" "$MODELS" "$COQUI_HOME" "$OUT"/{coqui,mozilla,marytts}
for r in coqui-ai/TTS mozilla/TTS marytts/marytts; do
  d=$REPOS/${r/\//_}; [ -d "$d" ] || git clone -q --depth 1 "https://github.com/$r.git" "$d"
done

# ---------------------------------------------------------------- Coqui TTS
# Depo Python <3.12 istiyor → 3.11 venv.
if [ ! -x /opt/venv-coqui/bin/tts ]; then
  uv venv -q -p 3.11 /opt/venv-coqui
  VIRTUAL_ENV=/opt/venv-coqui uv pip install -q torch==2.5.1 torchaudio==2.5.1 --index-url https://download.pytorch.org/whl/cpu
  VIRTUAL_ENV=/opt/venv-coqui uv pip install -q -e "$REPOS/coqui-ai_TTS" "transformers<4.41"
fi
# Model kataloğundaki coqui.gateway.scarf.sh adresleri engelli; aynı zip'ler GitHub sürümlerinde.
for n in tts_models--tr--common-voice--glow-tts vocoder_models--tr--common-voice--hifigan \
         tts_models--en--ljspeech--vits tts_models--en--vctk--vits; do
  [ -d "$COQUI_HOME/$n" ] || { curl -sL -o "/tmp/$n.zip" "$GH/v0.6.1_models/$n.zip" && unzip -qo "/tmp/$n.zip" -d "$COQUI_HOME/"; }
done
C=/opt/venv-coqui/bin/tts
$C --model_name tts_models/tr/common-voice/glow-tts --text "$TR" --out_path "$OUT/coqui/tr_common-voice_glow-tts_hifigan.wav"
$C --model_name tts_models/en/ljspeech/vits --text "$EN" --out_path "$OUT/coqui/en_ljspeech_vits.wav"
for s in p225 p226 p270; do
  $C --model_name tts_models/en/vctk/vits --speaker_idx $s --text "$EN" --out_path "$OUT/coqui/en_vctk_vits_$s.wav"
done

# -------------------------------------------------------------- Mozilla TTS
# Depo Python 3.6–3.8 ve eski torch istiyor. Modelleri Google Drive'da (engelli);
# Coqui'nin v0.0.9 sürümündeki zip'ler aynı (Mozilla dönemi) formatta.
if [ ! -x /opt/venv-mozilla/bin/python ]; then
  uv python install 3.8
  uv venv -q -p 3.8 /opt/venv-mozilla
  export VIRTUAL_ENV=/opt/venv-mozilla
  uv pip install -q "torch==1.7.1+cpu" -f https://download.pytorch.org/whl/torch_stable.html
  uv pip install -q "numpy==1.19.5" "scipy<1.7" "numba==0.48" "llvmlite==0.31.0" "librosa==0.7.2" \
    "resampy==0.2.2" phonemizer "unidecode==0.4.20" soundfile inflect pysbd tqdm matplotlib tensorboardX pyyaml gdown cython
  (cd "$REPOS/mozilla_TTS" && uv pip install -q --no-deps --no-build-isolation -e .)
  unset VIRTUAL_ENV
fi
MZ=$MODELS/mozilla; mkdir -p "$MZ"
for n in tts_models--en--ljspeech--tacotron2-DCA tts_models--en--ljspeech--glow-tts \
         vocoder_models--en--ljspeech--mulitband-melgan vocoder_models--universal--libri-tts--fullband-melgan; do
  if [ ! -d "$MZ/$n" ]; then
    curl -sL -o "/tmp/$n.zip" "$GH/v0.0.9/$n.zip" && unzip -qo "/tmp/$n.zip" -d "$MZ/"
    # config içindeki stats_path geliştiricinin makinesini gösteriyor
    sed -i -E "s#\"stats_path\": *\"[^\"]*\"#\"stats_path\": \"$MZ/$n/scale_stats.npy\"#" "$MZ/$n/config.json"
  fi
done
mozilla() {  # $1 model, $2 vocoder, $3 çıktı adı
  local tmp; tmp=$(mktemp -d)
  (cd /tmp && /opt/venv-mozilla/bin/python "$REPOS/mozilla_TTS/TTS/bin/synthesize.py" --text "$EN" \
    --model_path "$MZ/$1/model_file.pth.tar" --config_path "$MZ/$1/config.json" \
    --vocoder_path "$MZ/$2/model_file.pth.tar" --vocoder_config_path "$MZ/$2/config.json" --out_path "$tmp/")
  mv "$tmp"/*.wav "$OUT/mozilla/$3.wav"; rm -rf "$tmp"
}
mozilla tts_models--en--ljspeech--tacotron2-DCA vocoder_models--en--ljspeech--mulitband-melgan en_ljspeech_tacotron2-DCA_mbmelgan
mozilla tts_models--en--ljspeech--glow-tts vocoder_models--universal--libri-tts--fullband-melgan en_ljspeech_glow-tts_fullband-melgan

# ------------------------------------------------------------------ MaryTTS
# Gradle 7.6 Java 21'de çalışmıyor → JDK 17. OpenNLP modelleri SourceForge'dan kalkmış;
# yayımlanmış 5.2.1 jar'larından çıkarılıp yerel depoya konur. Türkçe yaması: marytts-yama.diff.
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64 PATH=/usr/lib/jvm/java-17-openjdk-amd64/bin:$PATH
ON=$MODELS/opennlp/models-1.5; mkdir -p "$ON"
for l in en de; do
  [ -f "$ON/$l-pos-maxent-1.5.bin" ] || {
    curl -sL -o "/tmp/mary-$l.jar" "https://repo1.maven.org/maven2/de/dfki/mary/marytts-lang-$l/5.2.1/marytts-lang-$l-5.2.1.jar"
    unzip -p "/tmp/mary-$l.jar" "marytts/language/$l/tagger/$l-pos-maxent.bin" > "$ON/$l-pos-maxent-1.5.bin"; }
done
cd "$REPOS/marytts_marytts"
git apply --check "$HERE/marytts-yama.diff" 2>/dev/null && git apply "$HERE/marytts-yama.diff"
./gradlew --no-daemon -q installDist
MARY=$PWD/build/install/marytts_marytts
for v in dfki-ot-hsmm cmu-bdl-hsmm; do
  [ -f "$MARY/lib/voice-$v-5.2.jar" ] || {
    curl -sL -o "/tmp/voice-$v.zip" "https://github.com/marytts/voice-$v/releases/download/v5.2/voice-$v-5.2.zip"
    unzip -qjo "/tmp/voice-$v.zip" "*.jar" -d "$MARY/lib/"; }
done
pkill -f marytts.server || true
nohup "$MARY/bin/marytts-server" > /tmp/marytts.log 2>&1 &
for _ in $(seq 60); do curl -s --noproxy '*' localhost:59125/voices >/dev/null && break; sleep 2; done
mary() {  # $1 metin, $2 locale, $3 ses, $4 çıktı adı
  curl -sf --noproxy '*' -G localhost:59125/process --data-urlencode "INPUT_TEXT=$1" \
    --data-urlencode INPUT_TYPE=TEXT --data-urlencode OUTPUT_TYPE=AUDIO --data-urlencode AUDIO=WAVE_FILE \
    --data-urlencode "LOCALE=$2" --data-urlencode "VOICE=$3" -o "$OUT/marytts/$4.wav"
}
mary "$TR" tr dfki-ot-hsmm tr_dfki-ot
mary "$EN" en_US cmu-slt-hsmm en_cmu-slt
mary "$EN" en_US cmu-bdl-hsmm en_cmu-bdl

echo "Örnekler: $OUT"
