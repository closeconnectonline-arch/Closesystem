#!/usr/bin/env bash
# Genera la composición, la mezcla de audio, revisa, renderiza y comprime para TikTok.
# Uso: render_entrega.sh <carpeta-parte> <salida.mp4> [ruta-al-launcher-de-hyperframes]
# Requiere config.json y assets/ ya preparados (preparar_parte.sh).
set -euo pipefail
P="$(cd "$1" && pwd)"; SALIDA="$2"
HF="${3:-/home/user/Skills-video/.claude/skills/hyperframes/scripts/plugin-cli.mjs}"
AQUI="$(cd "$(dirname "$0")" && pwd)"
TMP="$(mktemp -d)"

python3 "$AQUI/mezclar_audio.py" "$P/config.json" "$P/assets/audio/original.wav" "$P/assets/audio/mezcla.wav"
python3 "$AQUI/generar_parte.py" "$P/config.json" "$P/index.html"

cd "$P"
node "$HF" check --json > "$TMP/check.json" 2>/dev/null || true
python3 - "$TMP/check.json" <<'EOF'
import json, sys
d = json.load(open(sys.argv[1]))
print("check ok:", d.get("ok"))
for k in ("lint", "runtime", "layout", "craft"):
    for f in d.get(k, {}).get("findings", []) if isinstance(d.get(k, {}).get("findings"), list) else []:
        print(" ", k, f.get("severity"), f.get("code"), str(f.get("message"))[:140])
if not d.get("ok"):
    sys.exit("La revisión tiene errores: corrígelos antes de renderizar.")
EOF

node "$HF" render -o "$TMP/master.mp4" --fps 30 --quality looks > "$TMP/render.log" 2>&1
# Compresión de entrega: H.264 CRF 20 + AAC 192k (unos 0,8 MB por segundo)
ffmpeg -v error -y -i "$TMP/master.mp4" -c:v libx264 -preset slow -crf 20 -profile:v high -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart "$SALIDA"
ls -l "$SALIDA"
rm -rf "$TMP"
