"""Transcribe un audio en español con palabras y tiempos (faster-whisper, modelo large-v3-turbo local).

Uso: python3 -I transcribir.py <audio.wav 16 kHz mono> <salida.json> [carpeta-modelo] [pista]
- Saca el audio antes:  ffmpeg -i video.mp4 -vn -ac 1 -ar 16000 audio16k.wav
- El modelo se descarga una vez con curl (ver SKILL.md); no uses la descarga automática de
  Hugging Face, el entorno bloquea su protocolo xet.
- Imprime una línea por frase: [inicio-fin] texto. El JSON guarda cada palabra con s/e en segundos.
"""
import json
import sys
import wave

import numpy as np
from faster_whisper import WhisperModel

audio_path, out_path = sys.argv[1], sys.argv[2]
modelo = sys.argv[3] if len(sys.argv) > 3 else "/home/user/trabajo/modelo-turbo"
pista = sys.argv[4] if len(sys.argv) > 4 else "Vlog de Close System. Güey, wey, qué pedo."

wf = wave.open(audio_path)
audio = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
m = WhisperModel(modelo, device="cpu", compute_type="int8", cpu_threads=4)
segs, _ = m.transcribe(audio, language="es", word_timestamps=True, vad_filter=False, initial_prompt=pista)
out = []
for s in segs:
    out.append({"start": s.start, "end": s.end, "text": s.text.strip(),
                "words": [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2), "p": round(w.probability, 2)} for w in s.words]})
    print(f"[{s.start:7.2f}-{s.end:7.2f}] {s.text.strip()}", flush=True)
json.dump(out, open(out_path, "w"), ensure_ascii=False, indent=1)
