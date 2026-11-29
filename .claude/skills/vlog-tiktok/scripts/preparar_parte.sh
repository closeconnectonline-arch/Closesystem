#!/usr/bin/env bash
# Prepara los recursos de una parte a partir del video original.
# Uso: preparar_parte.sh <video-original.mp4> <carpeta-parte> <desde-seg> <duracion-seg> "<capturas: tiempos absolutos separados por espacio>"
# Crea: assets/clip.mp4 (1080x608, 30 fps, sin audio), assets/audio/original.wav,
#       assets/img/fondo_<t>.jpg (capturas con poco desenfoque), assets/img/logo.png y las fuentes.
set -euo pipefail
SRC="$1"; P="$2"; DESDE="$3"; DUR="$4"; CAPTURAS="$5"
AQUI="$(cd "$(dirname "$0")" && pwd)"
SKILL="$(cd "$AQUI/.." && pwd)"
REPO="$(cd "$SKILL/../../.." && pwd)"
mkdir -p "$P/assets/img" "$P/assets/audio" "$P/assets/fonts"

# Video horizontal completo a 1080x608 / 30 fps, sin audio (el audio va en la mezcla)
ffmpeg -v error -y -ss "$DESDE" -t "$DUR" -i "$SRC" -an \
  -vf "fps=30,scale=1080:608:flags=lanczos,setsar=1" \
  -c:v libx264 -preset medium -crf 16 -g 15 -pix_fmt yuv420p -movflags +faststart "$P/assets/clip.mp4"

# Audio original del tramo
ffmpeg -v error -y -ss "$DESDE" -t "$DUR" -i "$SRC" -vn -ac 2 -ar 48000 -c:a pcm_s16le "$P/assets/audio/original.wav"

# Capturas del mismo video con un poco de desenfoque
for t in $CAPTURAS; do
  n=$(echo "$t" | tr . _)
  ffmpeg -v error -y -ss "$t" -i "$SRC" -frames:v 1 \
    -vf "scale=1080:-2,boxblur=7:2,eq=brightness=-0.06:saturation=0.95" -q:v 3 "$P/assets/img/fondo_$n.jpg"
done

# Logo y fuentes
cp "$REPO/marca/logos/logo-close-system-1200.png" "$P/assets/img/logo.png"
cp "$SKILL/recursos/lilita-one.woff2" "$P/assets/fonts/lilita-one.woff2"
cp /usr/share/fonts/truetype/noto/NotoColorEmoji.ttf "$P/assets/fonts/noto-color-emoji.ttf"  # emojis (no se versiona)

echo "Recursos listos en $P/assets"
