"""Genera el index.html (HyperFrames) de una parte del vlog a partir de un JSON de configuración.

Uso: python3 generar_parte.py config.json salida/index.html
"""
import html
import json
import sys

cfg = json.load(open(sys.argv[1], encoding="utf-8"))
DUR = cfg["duracion"]

W, H = 1080, 1920
VID_Y, VID_H = 700, 608           # video horizontal completo, centrado
BOT_Y = VID_Y + VID_H             # 1308


def esc(t):
    return html.escape(t, quote=True)


# ---------- capítulos: fondo de arriba / abajo + título gancho ----------
fondos_top, fondos_bot, titulos = [], [], []
for i, c in enumerate(cfg["capitulos"]):
    fondos_top.append(f'<img id="ft{i}" class="fondo" src="assets/img/{c["fondo_arriba"]}" alt="" />')
    fondos_bot.append(f'<img id="fb{i}" class="fondo" src="assets/img/{c["fondo_abajo"]}" alt="" />')
    palabras = "".join(
        f'<span class="tw">{esc(p)}</span> ' for p in c["titulo"].split(" ")
    )
    titulos.append(f'<div id="t{i}" class="titulo">{palabras}</div>')

# ---------- subtítulos palabra por palabra ----------
subs = []
for gi, g in enumerate(cfg["subtitulos"]):
    ws = "".join(
        f'<span class="sw" id="s{gi}w{wi}">{esc(w["t"])}</span> ' for wi, w in enumerate(g["palabras"])
    )
    subs.append(f'<div class="sub" id="s{gi}">{ws}</div>')

# ---------- etiquetas sobre el video ----------
etiquetas = []
for ei, e in enumerate(cfg.get("etiquetas", [])):
    etiquetas.append(
        f'<div class="tag tag-{e.get("lado", "izq")}" id="e{ei}"><span>{esc(e["texto"])}</span></div>'
    )

data_js = json.dumps(cfg, ensure_ascii=False)

doc = f"""<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face {{
        font-family: "Lilita One";
        src: url("assets/fonts/lilita-one.woff2") format("woff2");
        font-weight: 400;
      }}
      @font-face {{
        font-family: "Noto Color Emoji";
        src: url("assets/fonts/noto-color-emoji.ttf") format("truetype");
      }}
      /* Marca Close System: monocromo (negro, blanco, plata), como el logo. */
      :root {{
        --cs-negro: #0b0b0b;
        --cs-blanco: #ffffff;
        --cs-plata: #c9c9c9;
        --cs-gris: #3a3a3a;
        --font-display: "Lilita One", "Noto Color Emoji", sans-serif;
      }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: var(--cs-negro); }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; font-family: var(--font-display); }}

      .banda {{ position: absolute; left: 0; width: {W}px; overflow: hidden; background: var(--cs-negro); }}
      #arriba {{ top: 0; height: {VID_Y}px; }}
      #abajo {{ top: {BOT_Y}px; height: {H - BOT_Y}px; }}
      .fondo {{ position: absolute; inset: -40px; width: calc(100% + 80px); height: calc(100% + 80px); object-fit: cover; opacity: 0; }}
      .velo {{ position: absolute; inset: 0; }}
      #arriba .velo {{ background: linear-gradient(180deg, rgba(0,0,0,.55) 0%, rgba(0,0,0,.15) 55%, rgba(0,0,0,.7) 100%); }}
      #abajo .velo {{ background: linear-gradient(0deg, rgba(0,0,0,.6) 0%, rgba(0,0,0,.2) 50%, rgba(0,0,0,.7) 100%); }}

      #marco {{ position: absolute; left: 0; top: {VID_Y}px; width: {W}px; height: {VID_H}px; overflow: hidden; background: #000; }}
      #zoom {{ position: absolute; inset: 0; transform-origin: 50% 50%; }}
      #v {{ position: absolute; left: 0; top: 0; width: {W}px; height: {VID_H}px; object-fit: cover; }}
      .filo {{ position: absolute; left: 0; width: {W}px; height: 6px; background: var(--cs-blanco); box-shadow: 0 0 0 3px var(--cs-negro); }}
      #filo-a {{ top: {VID_Y - 3}px; }}
      #filo-b {{ top: {BOT_Y - 3}px; }}
      #progreso {{ position: absolute; left: 0; top: {BOT_Y - 3}px; height: 6px; width: {W}px; background: var(--cs-plata); transform-origin: 0 50%; transform: scaleX(0); }}
      #oscuro {{ position: absolute; inset: 0; background: #000; opacity: 0; }}

      #parte {{ position: absolute; left: 0; top: 300px; width: {W}px; text-align: center; }}
      #parte span {{ display: inline-block; padding: 10px 30px 6px; background: var(--cs-negro); color: var(--cs-blanco);
        border: 5px solid var(--cs-blanco); border-radius: 999px; font-size: 46px; letter-spacing: .04em;
        box-shadow: 0 8px 0 var(--cs-negro); }}
      .titulo {{ position: absolute; left: 125px; width: 755px; top: 400px; height: 270px; display: flex; flex-wrap: wrap;
        align-content: center; justify-content: center; text-align: center; color: var(--cs-blanco); font-size: 78px; line-height: 1.06;
        -webkit-text-stroke: 12px var(--cs-negro); paint-order: stroke fill; text-shadow: 0 8px 0 var(--cs-negro); }}
      .tw {{ display: inline-block; opacity: 0; margin: 0 .14em; }}

      .sub {{ position: absolute; left: 120px; width: 655px; top: 1060px; height: 180px; display: flex; flex-wrap: wrap;
        align-content: flex-end; justify-content: center; text-align: center; font-size: 58px; line-height: 1.1;
        color: var(--cs-blanco); -webkit-text-stroke: 10px var(--cs-negro); paint-order: stroke fill; opacity: 0; }}
      .sw {{ display: inline-block; padding: 0 .12em; margin: 0 .04em; border-radius: 14px; opacity: .0; }}

      .tag {{ position: absolute; top: 760px; opacity: 0; }}
      .tag-izq {{ left: 130px; }}
      .tag-der {{ right: 200px; }}
      .tag span {{ display: inline-block; padding: 12px 26px 8px; background: var(--cs-blanco); color: var(--cs-negro);
        border: 5px solid var(--cs-negro); border-radius: 22px; font-size: 48px; box-shadow: 8px 8px 0 var(--cs-negro); }}

      #logo {{ position: absolute; left: 50%; top: {BOT_Y + 70}px; width: 420px; margin-left: -210px; }}
      #logo img {{ width: 100%; display: block; filter: drop-shadow(0 10px 18px rgba(0,0,0,.6)); }}

      #final {{ position: absolute; left: 0; top: {VID_Y}px; width: {W}px; height: {VID_H}px; display: flex; flex-direction: column;
        align-items: center; justify-content: center; text-align: center; color: var(--cs-blanco); opacity: 0; }}
      #final .f1 {{ font-size: 60px; -webkit-text-stroke: 10px var(--cs-negro); paint-order: stroke fill; }}
      #final .f2 {{ margin-top: 10px; font-size: 120px; padding: 6px 40px 0; background: var(--cs-blanco); color: var(--cs-negro);
        border: 7px solid var(--cs-negro); border-radius: 30px; box-shadow: 10px 10px 0 var(--cs-negro); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}"
         data-layout-allow-overlap data-layout-allow-overflow>
      <div class="banda" id="arriba">{''.join(fondos_top)}<div class="velo"></div></div>
      <div class="banda" id="abajo">{''.join(fondos_bot)}<div class="velo"></div></div>

      <div id="marco"><div id="zoom">
        <video id="v" class="clip" data-start="0" data-duration="{DUR}" data-track-index="0" src="assets/clip.mp4" muted playsinline></video>
      </div><div id="oscuro"></div></div>
      <audio id="mezcla" class="clip" data-start="0" data-duration="{DUR}" data-track-index="1" data-volume="1" src="assets/audio/mezcla.wav"></audio>
      <div class="filo" id="filo-a"></div>
      <div class="filo" id="filo-b"></div>
      <div id="progreso"></div>

      <div id="parte"><span>{esc(cfg["etiqueta_parte"])}</span></div>
      {''.join(titulos)}
      {''.join(etiquetas)}
      {''.join(subs)}
      <div id="logo"><img src="assets/img/logo.png" alt="Close System" /></div>
      <div id="final"><div class="f1">{esc(cfg["final"]["linea1"])}</div><div class="f2">{esc(cfg["final"]["linea2"])}</div></div>
    </div>
    <script>
      const CFG = {data_js};
      const DUR = CFG.duracion;
      const tl = gsap.timeline({{ paused: true }});

      // Progreso
      tl.fromTo("#progreso", {{ scaleX: 0 }}, {{ scaleX: 1, duration: DUR, ease: "none" }}, 0);

      // Logo: entra rebotando y flota
      tl.fromTo("#logo", {{ scale: 0.2, rotation: -14, opacity: 0 }}, {{ scale: 1, rotation: -4, opacity: 1, duration: 0.55, ease: "back.out(2.2)" }}, 0.15);
      tl.to("#logo", {{ y: -10, rotation: 3, duration: (DUR - 1) / 2, ease: "sine.inOut", yoyo: true, repeat: 1 }}, 0.7);

      // Etiqueta PARTE
      tl.fromTo("#parte span", {{ scale: 0, rotation: 8 }}, {{ scale: 1, rotation: -3, duration: 0.45, ease: "back.out(2.5)" }}, 0.1);

      // Capítulos: fondos (cross-fade + paneo lento) y título gancho (palabras que saltan)
      CFG.capitulos.forEach((c, i) => {{
        const ini = c.inicio, fin = (i + 1 < CFG.capitulos.length) ? CFG.capitulos[i + 1].inicio : DUR;
        const fade = i === 0 ? 0.01 : 0.5;
        ["#ft" + i, "#fb" + i].forEach((sel, k) => {{
          tl.fromTo(sel, {{ opacity: 0 }}, {{ opacity: 1, duration: fade, ease: "power1.inOut" }}, ini);
          tl.fromTo(sel, {{ scale: 1.0, xPercent: k ? 2 : -2 }}, {{ scale: 1.12, xPercent: k ? -2 : 2, duration: fin - ini + 0.6, ease: "none" }}, ini);
          if (i + 1 < CFG.capitulos.length) tl.to(sel, {{ opacity: 0, duration: 0.5 }}, fin + 0.5);
        }});
        const palabras = "#t" + i + " .tw";
        tl.fromTo(palabras, {{ opacity: 0, scale: 0.3, y: 40 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.42, ease: "back.out(2.4)", stagger: 0.09 }}, ini + (i === 0 ? 0.25 : 0.15));
        if (i + 1 < CFG.capitulos.length) {{
          tl.to(palabras, {{ opacity: 0, y: -30, scale: 0.8, duration: 0.2, ease: "power2.in", stagger: 0.03 }}, fin - 0.25);
        }} else {{
          tl.to("#t" + i, {{ scale: 1.04, duration: 0.6, ease: "sine.inOut", yoyo: true, repeat: 1 }}, ini + 1.2);
        }}
      }});

      // Subtítulos: grupo aparece, palabra activa en blanco con texto negro
      CFG.subtitulos.forEach((g, gi) => {{
        const ini = g.palabras[0].s - 0.08;
        const sigG = CFG.subtitulos[gi + 1];
        const fin = Math.min(g.palabras[g.palabras.length - 1].e + 0.35, sigG ? sigG.palabras[0].s - 0.1 : DUR);
        const grp = "#s" + gi;
        tl.set(grp, {{ opacity: 1, visibility: "visible" }}, ini);
        tl.fromTo(grp, {{ y: 24, scale: 0.92 }}, {{ y: 0, scale: 1, duration: 0.18, ease: "back.out(2)" }}, ini);
        g.palabras.forEach((w, wi) => {{
          const sel = grp + "w" + wi;
          tl.fromTo(sel, {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.14, ease: "back.out(3)" }}, Math.max(ini, w.s - 0.06));
          tl.set(sel, {{ backgroundColor: "#ffffff", color: "#0b0b0b", webkitTextStroke: "0px #0b0b0b" }}, w.s);
          const sig = wi + 1 < g.palabras.length ? g.palabras[wi + 1].s : fin - 0.12;
          tl.set(sel, {{ backgroundColor: "rgba(0,0,0,0)", color: "#ffffff", webkitTextStroke: "10px #0b0b0b" }}, Math.max(w.e, sig));
        }});
        tl.to(grp, {{ opacity: 0, duration: 0.12, ease: "power2.in" }}, fin - 0.12);
        tl.set(grp, {{ opacity: 0, visibility: "hidden" }}, fin);
      }});

      // Etiquetas sobre el video
      (CFG.etiquetas || []).forEach((e, ei) => {{
        const sel = "#e" + ei, dx = e.lado === "der" ? 120 : -120;
        tl.fromTo(sel, {{ opacity: 0, x: dx, rotation: e.lado === "der" ? 8 : -8 }}, {{ opacity: 1, x: 0, rotation: e.lado === "der" ? 3 : -3, duration: 0.4, ease: "back.out(2)" }}, e.inicio);
        tl.to(sel, {{ opacity: 0, x: -dx / 2, duration: 0.25, ease: "power2.in" }}, e.fin - 0.25);
        tl.set(sel, {{ opacity: 0 }}, e.fin);
      }});

      // Zoom (punch-in) en momentos clave
      (CFG.zooms || []).forEach((z) => {{
        tl.to("#zoom", {{ scale: z.escala, duration: 0.18, ease: "power3.out" }}, z.t);
        tl.to("#zoom", {{ scale: 1, duration: 0.5, ease: "power2.inOut" }}, z.t + z.dur);
      }});

      // Cierre: invitación a la siguiente parte
      const F = CFG.final.inicio;
      tl.to("#oscuro", {{ opacity: 0.62, duration: 0.35 }}, F);
      tl.fromTo("#final", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }}, F + 0.1);
      tl.to("#final .f2", {{ x: 14, duration: 0.25, ease: "sine.inOut", yoyo: true, repeat: 3 }}, F + 0.7);

      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
open(sys.argv[2], "w", encoding="utf-8").write(doc)
print("ok", sys.argv[2])
