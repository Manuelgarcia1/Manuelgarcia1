#!/usr/bin/env python3
"""Genera los SVG del README (estética HUD) en modo oscuro y claro. Uso: python3 assets/gen.py"""
from pathlib import Path
from html import escape
import math

OUT = Path(__file__).parent
FONT = "'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"
THEMES = {
    "dark": dict(bg="#070b14", bg2="#0d1424", line="#1e2a3d", text="#e6edf3", muted="#8b98a9",
                 cyan="#22d3ee", violet="#a78bfa", green="#34d399", red="#fb7185", amber="#fbbf24", grid="#22d3ee"),
    "light": dict(bg="#f8fafc", bg2="#eef2f7", line="#cbd5e1", text="#0f172a", muted="#475569",
                  cyan="#0891b2", violet="#7c3aed", green="#059669", red="#e11d48", amber="#b45309", grid="#0891b2"),
}
CW = 0.6  # ancho de un carácter monoespaciado, en unidades de font-size


def T(x, y, s, fill, size=14, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def defs(t, uid):
    return (f'<defs><filter id="glow{uid}" x="-30%" y="-30%" width="160%" height="160%">'
            f'<feGaussianBlur stdDeviation="{3 if t["bg"].startswith("#07") else 0.8}" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
            f'<linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg"]}"/><stop offset="1" stop-color="{t["bg2"]}"/></linearGradient>'
            f'<linearGradient id="scan{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t["cyan"]}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{t["cyan"]}" stop-opacity=".18"/></linearGradient></defs>')


def frame(x, y, w, h, t, label=None, c=None):
    """Marco HUD: esquinas en L y una etiqueta arriba a la izquierda."""
    c = c or t["cyan"]
    L = 16
    p = (f'M{x} {y+L}V{y}H{x+L} M{x+w-L} {y}H{x+w}V{y+L} M{x+w} {y+h-L}V{y+h}H{x+w-L} M{x+L} {y+h}H{x}V{y+h-L}')
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{t["line"]}"/>'
         f'<path d="{p}" fill="none" stroke="{c}" stroke-width="2"/>')
    if label:
        s += (f'<rect x="{x+24}" y="{y-9}" width="{len(label)*11*CW+16}" height="18" fill="{t["bg"]}"/>'
              + T(x + 32, y + 4, label, c, 11, 700, extra='letter-spacing="1"'))
    return s


def scan(w, h, uid, dur=6):
    return (f'<rect x="0" y="-60" width="{w}" height="60" fill="url(#scan{uid})">'
            f'<animate attributeName="y" values="-60;{h}" dur="{dur}s" repeatCount="indefinite"/></rect>')


def blink(cx, cy, c, r=4):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"><animate attributeName="opacity" '
            f'values="1;.2;1" dur="1.4s" repeatCount="indefinite"/></circle>')


def chip(x, y, s, t, c=None, size=12):
    c = c or t["cyan"]
    w = len(s) * size * CW + 20
    return (f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="4" fill="{c}" fill-opacity=".1" stroke="{c}" stroke-opacity=".5"/>'
            + T(x + w / 2, y + 16, s, c, size, 600, "middle")), w


def doc(w, h, body, t, uid, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'font-family="{FONT}"><title>{escape(title)}</title>{defs(t, uid)}'
            f'<rect width="{w}" height="{h}" rx="16" fill="url(#bg{uid})"/>{body}</svg>')


def typed(x, y, s, fill, size, start, cps, uid):
    """Texto que se escribe solo, una vez."""
    w = len(s) * size * CW + 6
    return (f'<clipPath id="ty{uid}"><rect x="{x}" y="{y-size}" width="0" height="{size*1.6}">'
            f'<animate attributeName="width" from="0" to="{w}" begin="{start}s" dur="{len(s)/cps:.2f}s" fill="freeze"/></rect></clipPath>'
            + T(x, y, s, fill, size, 500, extra=f'clip-path="url(#ty{uid})"'))


# ---------- hero ----------
def hero(t, uid="h"):
    W, H = 1000, 380
    b = ""
    # piso de grilla en perspectiva, que avanza
    vx, hy = 780, 272
    floor = "".join(f'<line x1="{vx}" y1="{hy}" x2="{vx + (i*140)}" y2="{H}" stroke="{t["grid"]}" stroke-opacity=".22"/>'
                    for i in range(-9, 10))
    rows = "".join(f'<line x1="0" y1="{hy + d}" x2="{W}" y2="{hy + d}" stroke="{t["grid"]}" stroke-opacity=".22"/>'
                   for d in (6, 16, 30, 50, 78, 116))
    b += (f'<clipPath id="fl{uid}"><rect x="0" y="{hy}" width="{W}" height="{H-hy}" rx="16"/></clipPath>'
          f'<g clip-path="url(#fl{uid})">{floor}<g>{rows}'
          f'<animateTransform attributeName="transform" type="translate" values="0 0;0 12" dur="1.2s" repeatCount="indefinite"/></g></g>'
          f'<line x1="0" y1="{hy}" x2="{W}" y2="{hy}" stroke="{t["cyan"]}" stroke-opacity=".6"/>')
    # texto
    b += blink(54, 58, t["green"])
    b += T(66, 62, "SYS.ONLINE  //  perfil de Manuelgarcia1", t["muted"], 12, 600, extra='letter-spacing="1"')
    b += T(48, 122, "MANUEL GARCÍA", t["text"], 50, 800, extra=f'letter-spacing="2" filter="url(#glow{uid})"')
    b += T(50, 156, "SOFTWARE ENGINEER & AI ORCHESTRATOR", t["cyan"], 17, 700, extra='letter-spacing="3"')
    b += typed(50, 196, "> La IA me da velocidad. El control lo pongo yo.", t["text"], 16, 0.6, 22, uid)
    x = 50
    for s, c in [("● 2 productos en producción", t["green"]), ("20+ agentes", t["violet"]),
                 ("M0 → M5", t["cyan"]), ("motion 2D/3D", t["amber"])]:
        k, w = chip(x, 214, s, t, c)
        b += k
        x += w + 10
    # sistema orbital: el núcleo y los agentes
    cx, cy = 790, 152

    def orbit(r, names, dur, rev, col):
        g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-opacity=".45" stroke-dasharray="3 6"/>'
        nodes = ""
        for i, n in enumerate(names):
            a = 2 * math.pi * i / len(names) - math.pi / 2
            nx, ny = cx + r * math.cos(a), cy + r * math.sin(a)
            back = f"{'' if rev else '-'}360"  # contrarrota la etiqueta para que siga derecha
            nodes += (f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="5" fill="{col}" filter="url(#glow{uid})"/>'
                      f'<g><animateTransform attributeName="transform" type="rotate" from="0 {nx:.1f} {ny:.1f}" '
                      f'to="{back} {nx:.1f} {ny:.1f}" dur="{dur}s" repeatCount="indefinite"/>'
                      + T(nx, ny - 10, n, t["text"], 11, 600, "middle") + '</g>')
        spin = f"{'-' if rev else ''}360"
        return (g + f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" '
                f'to="{spin} {cx} {cy}" dur="{dur}s" repeatCount="indefinite"/>{nodes}</g>')

    b += orbit(106, ["seguridad", "interfaces", "motion", "revisor", "verificador", "arquitecto"], 48, True, t["violet"])
    b += orbit(62, ["backend", "datos", "tests"], 30, False, t["cyan"])
    b += (f'<circle cx="{cx}" cy="{cy}" r="30" fill="none" stroke="{t["cyan"]}">'
          f'<animate attributeName="r" values="30;56" dur="2.4s" repeatCount="indefinite"/>'
          f'<animate attributeName="stroke-opacity" values=".8;0" dur="2.4s" repeatCount="indefinite"/></circle>'
          f'<circle cx="{cx}" cy="{cy}" r="30" fill="{t["bg"]}" stroke="{t["cyan"]}" stroke-width="2" filter="url(#glow{uid})"/>'
          + T(cx, cy + 11, "M", t["cyan"], 30, 800, "middle", f'filter="url(#glow{uid})"'))
    b += scan(W, H, uid)
    b += frame(14, 14, W - 28, H - 28, t)
    return doc(W, H, b, t, uid, "Manuel García, Software Engineer & AI Orchestrator. La IA me da velocidad; el control lo pongo yo. Un núcleo con agentes de IA en órbita.")


# ---------- tarjetas de proyecto (van de a dos, lado a lado) ----------
def card(t, uid, label, status, title, lines, tags, color):
    W, H = 490, 250
    b = frame(14, 22, W - 28, H - 36, t, label, color)
    sw = len(status) * 11 * CW
    b += blink(W - 40 - sw, 38, t["green"], 3.5) + T(W - 32, 42, status, t["green"], 11, 700, "end")
    b += T(36, 82, title, t["text"], 24, 800, extra=f'filter="url(#glow{uid})"')
    for i, s in enumerate(lines):
        b += T(36, 110 + i * 20, s, t["muted"], 13)
    x, y = 36, 110 + len(lines) * 20 + 8
    for s in tags:
        w = len(s) * 11 * CW + 20
        if x + w > W - 34:
            x, y = 36, y + 30
        k, w = chip(x, y, s, t, color, 11)
        b += k
        x += w + 6
    b += scan(W, H, uid, 7)
    return doc(W, H, b, t, uid, f"{title}: {' '.join(lines)}")


def cachibache(t):
    return card(t, "c", "PROD://cachibache", "live · APK", "CachiBache",
                ["Reportá un bache con foto y GPS, seguilo en el",
                 "mapa y recibí un push cuando lo arreglan.",
                 "Panel admin, prioridades y reportes en PDF."],
                ["NestJS", "PostgreSQL", "JWT+refresh", "OAuth", "React Native", "Expo", "FCM", "Railway"],
                t["cyan"])


def ebooks(t):
    return card(t, "e", "PROD://fabrica-ebook", "4 tiendas live", "Fábrica de tiendas",
                ["Un agente propio levanta una tienda entera:",
                 "ebook, landing, cobro con Mercado Pago,",
                 "entrega automática, panel, CI/CD y campaña."],
                ["agente+skill", "Next.js", "Mercado Pago", "Webhooks", "Supabase", "Meta CAPI", "Vercel"],
                t["violet"])


# ---------- orquestador, en una sola línea ----------
def orquestador(t, uid="o"):
    W, H = 1000, 210
    b = frame(14, 22, W - 28, H - 36, t, "RUTEO.v1.3 // un modelo por tarea, el más bajo que la resuelve")
    y = 92
    k, w1 = chip(40, y - 12, "pedido", t, t["text"], 13)
    b += k
    k, w2 = chip(150, y - 12, "director", t, t["amber"], 13)
    b += k
    levels = [("M0", "haiku"), ("M1", "sonnet"), ("M2", "sonnet"), ("M3", "opus"), ("M4", "opus·x"), ("M5", "fable")]
    lx = 290
    for i, (lv, m) in enumerate(levels):
        c = t["red"] if lv == "M4" else (t["violet"] if lv == "M5" else t["cyan"])
        x = lx + i * 78
        b += (f'<rect x="{x}" y="{y-24}" width="66" height="44" rx="6" fill="{c}" fill-opacity=".08" stroke="{c}">'
              f'<animate attributeName="fill-opacity" values=".08;.4;.08" begin="{i*0.5}s" dur="3s" repeatCount="indefinite"/></rect>'
              + T(x + 33, y + 4, lv, c, 18, 800, "middle") + T(x + 33, y + 40, m, t["muted"], 11, 600, "middle"))
    k, w3 = chip(780, y - 12, "verificador ✓", t, t["green"], 13)
    b += k
    for x1, x2 in [(40 + w1, 150), (150 + w2, lx), (lx + 6 * 78 - 12, 780)]:
        b += f'<line x1="{x1+4}" y1="{y}" x2="{x2-4}" y2="{y}" stroke="{t["muted"]}" stroke-dasharray="2 4"/>'
    b += (f'<circle r="5" cy="{y}" fill="{t["cyan"]}" filter="url(#glow{uid})">'
          f'<animate attributeName="cx" values="60;{780+w3/2}" dur="3s" repeatCount="indefinite"/></circle>')
    b += T(40, 164, "FAIL → mismo agente · 2º FAIL → un nivel arriba · zona de riesgo → M4 escribe, M5 revisa, OK humano",
           t["muted"], 12)
    b += scan(W, H, uid, 5)
    return doc(W, H, b, t, uid, "Ruteo por capas: el director asigna a cada tarea un nivel de modelo de M0 a M5 y todo cierra con un verificador.")


if __name__ == "__main__":
    for old in OUT.glob("*.svg"):
        old.unlink()
    for name, fn in [("hero", hero), ("cachibache", cachibache), ("ebooks", ebooks), ("orquestador", orquestador)]:
        for theme, t in THEMES.items():
            (OUT / f"{name}-{theme}.svg").write_text(fn(t), encoding="utf-8")
    print("ok")
