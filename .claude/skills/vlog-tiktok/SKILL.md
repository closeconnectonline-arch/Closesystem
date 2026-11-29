---
name: vlog-tiktok
description: Corta un vlog horizontal de Close System en partes verticales para TikTok ("Parte 1, Parte 2…", máx. 60 s) con el formato aprobado — video completo al centro, capturas desenfocadas arriba y abajo, caption gancho de curiosidad, subtítulos palabra por palabra, etiquetas, zooms, efectos de sonido suaves y cierre "Sigue en la Parte N+1". Úsala para editar, continuar o rehacer partes de un vlog en este formato.
---

# Vlog → partes para TikTok (formato Close System)

Close System es la **productora audiovisual**; Close Connect es otra empresa. No mezcles marca ni archivos.
Habla en español con el usuario. Marca: `marca/logos/` y la tabla de `README.md` (negro `#0b0b0b`, blanco, plata `#c9c9c9`; Lilita One).

## Formato aprobado (no cambiar sin pedirlo)
- 1080×1920, 30 fps, ≤ 60 s. Video horizontal **completo** al centro (y 700–1308), sin recortar.
- Arriba y abajo: capturas del mismo tramo con **poco** desenfoque, una pareja por capítulo, con cross-fade y paneo lento.
- Arriba: pastilla "PARTE N" + **caption gancho** por capítulo (palabras que saltan). Abajo: logo flotando.
- Subtítulos en español palabra por palabra sobre la parte baja del video; la palabra activa va en blanco con texto negro. **Sin censura** (decisión del usuario, 2026-11-29): groserías tal cual, sin pitido.
- Etiquetas blancas sobre el video en tramos sin voz, zooms rápidos en frases fuertes, barra de progreso.
- Audio original + pocos efectos (pop en etiquetas/logo, whoosh en cambios de capítulo y cierre). No saturar, sin música salvo que la pidan.
- Cierre ≥ 2,4 s: "Sigue en la / PARTE N+1 👉" (en la última parte, otro cierre).

## Ganchos: que generen curiosidad
El usuario pidió ganchos que **abran una pregunta**, no que describan. Fórmulas que funcionan:
- Dato + misterio: "Así grabamos un comercial de 25K vistas 👀".
- Pregunta que la escena responde después: "¿5 veces la MISMA toma? 😳", "¿Para qué subimos? 👆".
- Revelación a medias: "Y luego sacamos ESTO… 🤫", "Nadie esperaba cómo quedó 😮".
- Una palabra en MAYÚSCULAS como máximo; ≤ 6 palabras; termina en emoji. Nunca inventes datos: usa solo lo que el usuario dijo o lo que se ve/escucha.
Contexto del primer vlog: Close System fue a Sakura Prints (imprenta) a grabarles un video; ese video llegó a ~25K vistas.

## Flujo por parte
Rutas: `S=.claude/skills/vlog-tiktok/scripts`, partes en `videos/<vlog>/parte-N/`. El video original y el trabajo pesado van en `/home/user/trabajo/` (fuera del repo).

1. **Original y transcripción (una vez por vlog).** Descarga el video (Drive público: `curl -L "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`; el entorno "Close Connect video" permite esos hosts). Audio: `ffmpeg -i original.mp4 -vn -ac 1 -ar 16000 audio16k.wav`. Modelo (una vez, con curl, no con la descarga automática): archivos `config.json tokenizer.json vocabulary.json preprocessor_config.json model.bin` de `https://huggingface.co/deepdml/faster-whisper-large-v3-turbo-ct2/resolve/main/` a `/home/user/trabajo/modelo-turbo/`. Luego `python3 -I $S/transcribir.py audio16k.wav transcripcion.json`.
2. **Ver el tramo:** `$S/hoja_contactos.sh original.mp4 <desde> <dur> 2 hoja.jpg` y léela; `python3 $S/palabras.py transcripcion.json <desde> <hasta>` da las palabras con tiempos relativos.
3. **Cortar con intención:** abre en algo visual o una frase fuerte; termina en un momento que deje pregunta para la siguiente parte. Corrige lo que Whisper escucha mal (p. ej. "clausistem" → Close System, "Sakura Prince" → Sakura Prints) y **omite** frases que no se entienden en lugar de adivinarlas.
4. **Recursos:** `$S/preparar_parte.sh original.mp4 videos/<vlog>/parte-N <desde> <dur> "<6 tiempos absolutos para capturas>"`.
5. **config.json:** copia el de la parte anterior y cambia todo lo específico (ver `referencias/config.md`). Tiempos **relativos** al inicio del tramo.
6. **Revisar antes de renderizar:** genera (`python3 $S/generar_parte.py config.json index.html`, `python3 $S/mezclar_audio.py …`), luego `npx hyperframes check --json` y `snapshot --at …` con el launcher de la skill hyperframes; mira la hoja de contacto. Los avisos `line_unread` del resaltado palabra por palabra son esperados.
7. **Render + entrega:** `$S/render_entrega.sh videos/<vlog>/parte-N /home/user/closesystem/entregas/<Nombre>_ParteN.mp4` (≈4 min por 50 s). Revisa cuadros y audio del archivo final y mándalo con SendUserFile (el usuario los quiere en el chat; Drive desde aquí solo acepta archivos de menos de 3 MB).
8. Actualiza la tabla de partes en `videos/<vlog>/README.md`, haz commit en español y push.

## Trampas conocidas
- `sine` de ffmpeg sale a 1/8 de amplitud: por eso el pitido usa `volume=1.5`.
- Emojis: la composición declara `@font-face` de Noto Color Emoji desde `assets/fonts/` (no se versiona; `preparar_parte.sh` la copia).
- Zona segura TikTok: el texto debe quedar entre x 120 y 888 arriba de y 840, y hasta x 780 abajo de y 840. El generador ya respeta esos anchos; títulos largos se parten en 3 líneas.
- Dos grupos de subtítulos no deben solaparse: el generador corta cada grupo 0,1 s antes del siguiente.
