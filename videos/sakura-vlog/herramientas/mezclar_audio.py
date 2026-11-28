"""Mezcla el audio de una parte: audio original + pitidos sobre groserías + efectos suaves.

Uso: python3 mezclar_audio.py config.json audio_original.wav salida.wav
Los efectos (pop, whoosh, pitido) se sintetizan con ffmpeg, sin bancos de sonido externos.
"""
import json
import subprocess
import sys

cfg = json.load(open(sys.argv[1], encoding="utf-8"))
orig, out = sys.argv[2], sys.argv[3]
dur = cfg["duracion"]
son = cfg.get("sonido", {})

SR = 48000
fuentes = {
    # chasquido corto con caída de tono
    "pop": "aevalsrc='0.55*sin(2*PI*t*(260+2200*exp(-t*45)))*exp(-t*28)':s=48000:d=0.16",
    # ráfaga de ruido filtrado
    "whoosh": "anoisesrc=color=pink:r=48000:d=0.55:a=0.5,highpass=f=500,lowpass=f=3800,"
              "afade=t=in:d=0.32:curve=exp,afade=t=out:st=0.32:d=0.23",
}

entradas = ["-i", orig]
filtros = []
etiquetas = []

# 1) original con silencios donde va el pitido
mute = "+".join(f"between(t,{a},{b})" for a, b in son.get("pitidos", []))
vol = f"volume=enable='{mute}':volume=0" if mute else "anull"
filtros.append(f"[0:a]aformat=sample_rates={SR}:channel_layouts=stereo,{vol},atrim=0:{dur}[base]")
etiquetas.append("[base]")

idx = 1
for i, (a, b) in enumerate(son.get("pitidos", [])):
    filtros.append(
        f"sine=f=1000:r={SR}:d={b - a},volume=0.22,afade=t=in:d=0.01,afade=t=out:st={b - a - 0.01}:d=0.01,"
        f"aformat=channel_layouts=stereo,adelay={int(a * 1000)}|{int(a * 1000)}[p{i}]"
    )
    etiquetas.append(f"[p{i}]")

for i, e in enumerate(son.get("efectos", [])):
    nivel = {"pop": 0.45, "whoosh": 0.5}[e["tipo"]] * e.get("nivel", 1.0)
    ms = int(e["t"] * 1000)
    filtros.append(
        f"{fuentes[e['tipo']]},volume={nivel},aformat=channel_layouts=stereo,adelay={ms}|{ms}[e{i}]"
    )
    etiquetas.append(f"[e{i}]")

filtros.append(
    f"{''.join(etiquetas)}amix=inputs={len(etiquetas)}:duration=first:normalize=0,"
    f"alimiter=limit=0.89,afade=t=out:st={dur - 0.4}:d=0.4[mix]"
)
cmd = ["ffmpeg", "-v", "error", "-y", *entradas, "-filter_complex", ";".join(filtros),
       "-map", "[mix]", "-ar", str(SR), "-c:a", "pcm_s16le", out]
subprocess.run(cmd, check=True)
print("ok", out)
