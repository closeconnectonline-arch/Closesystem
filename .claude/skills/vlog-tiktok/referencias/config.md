# config.json de una parte

Todos los tiempos son **segundos relativos al inicio del tramo** (0 = primer cuadro de la parte).

| Campo | Qué es |
|---|---|
| `duracion` | Largo de la parte (≤ 60). Igual a `<dur>` de `preparar_parte.sh`. |
| `fuente` | `{archivo, desde, hasta}` del original (solo documentación). |
| `etiqueta_parte` | Texto de la pastilla: `"PARTE 2"`. |
| `capitulos[]` | `{inicio, titulo, fondo_arriba, fondo_abajo}`. El primero empieza en 0. `titulo` es el gancho (ver SKILL.md). Los fondos son nombres de `assets/img/fondo_<t>.jpg`. |
| `subtitulos[]` | `{palabras: [{t, s, e}]}`. Un grupo = 2–6 palabras que se ven juntas. `t` es el texto ya corregido. |
| `etiquetas[]` | `{texto, inicio, fin, lado}`; `lado` = `izq` (usa `izq` por la zona segura). En tramos sin voz. |
| `zooms[]` | `{t, dur, escala}`; escala 1.08–1.12 en frases fuertes. |
| `final` | `{inicio, linea1, linea2}`; `inicio` = `duracion - 2.6` aprox. |
| `sonido.pitidos` | `[[inicio, fin], …]` para tapar palabras (vacío: sin censura). |
| `sonido.efectos[]` | `{tipo: pop|whoosh, t, nivel?}`. Whoosh 0,25 s antes de cada cambio de capítulo y del cierre; pop al entrar cada etiqueta y el logo (t 0.15). |

Ejemplo completo: `videos/sakura-vlog/parte-2/config.json`.
