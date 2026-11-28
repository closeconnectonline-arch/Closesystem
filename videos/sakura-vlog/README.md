# Sakura vlog → clips para TikTok

Vlog original: `Sakura vlog.mp4` (Google Drive, 1920×1080 a 60 fps, 5:00 min, 4,7 GB). Visita a Sakura Prints para producir la merch de Close System (parche, gorra bordada y playera).

## Formato de cada parte
- Vertical 1080×1920, 30 fps, H.264 + AAC, máximo 60 s.
- Video horizontal completo al centro, sin recortes (y 700–1308).
- Arriba y abajo: capturas del mismo tramo con un poco de desenfoque, que cambian por capítulo.
- Arriba: etiqueta "PARTE N" y caption gancho animado. Abajo: logo de Close System.
- Subtítulos en español palabra por palabra; groserías con asterisco en texto y pitido en el audio.
- Audio original + efectos suaves (pop, whoosh), sin música.
- Cierre: "Sigue en la PARTE N+1 👉".

## Partes
| Parte | Tramo original | Contenido | Estado |
|---|---|---|---|
| 1 | 0:00–0:46 | Parche, viaje y llegada a Sakura Prints | En revisión |
| 2 | 0:47–1:45 | Preparan la grabación y el parche terminado | Pendiente |
| 3 | 1:45–2:45 | Gorra en la bordadora, logo en pantalla | Pendiente |
| 4 | 2:45–3:45 | Bordado de la gorra y transfer en playera | Pendiente |
| 5 | 3:47–4:47 | Cierre del rodaje, stickers y resultado final | Pendiente |

## Cómo se genera una parte
1. `herramientas/preparar_parte.sh <original.mp4> parte-N <desde> <duración> "<capturas>"`
2. Editar `parte-N/config.json` (capítulos, subtítulos con tiempos, etiquetas, zooms, pitidos, efectos).
3. `python3 herramientas/mezclar_audio.py parte-N/config.json parte-N/assets/audio/original.wav parte-N/assets/audio/mezcla.wav`
4. `python3 herramientas/generar_parte.py parte-N/config.json parte-N/index.html`
5. En `parte-N/`: `npx hyperframes check`, luego `npx hyperframes render`, y comprimir para TikTok con ffmpeg (CRF 20, AAC 192k).

Los videos, audios y renders no se suben al repo (ver `.gitignore`); se regeneran con los pasos anteriores.
