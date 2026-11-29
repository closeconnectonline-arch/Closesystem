#!/usr/bin/env bash
# Hoja de contactos con tiempo impreso, para ver qué pasa en un tramo sin abrir el video.
# Uso: hoja_contactos.sh <video> <desde-seg> <duracion-seg> <cada-N-seg> <salida.jpg>
set -euo pipefail
ffmpeg -v error -y -ss "$2" -t "$3" -i "$1" \
  -vf "fps=1/$4,scale=300:-1,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=8x4" \
  -frames:v 1 "$5"
echo "$5 (los tiempos son relativos a $2 s)"
