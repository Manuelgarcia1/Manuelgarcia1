#!/usr/bin/env python3
"""Genera los SVG del README en modo oscuro y claro. Uso: python3 assets/gen.py"""
from pathlib import Path
from html import escape

OUT = Path(__file__).parent
FONT = "'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"
THEMES = {
    "dark": dict(bg="#0d1117", panel="#161b22", line="#30363d", text="#e6edf3", muted="#8b949e",
                 green="#3fb950", blue="#58a6ff", amber="#e3b341", red="#f85149",
                 key="#21262d", keytop="#2d333b", keyside="#0b0e13"),
    "light": dict(bg="#ffffff", panel="#f6f8fa", line="#d0d7de", text="#1f2328", muted="#59636e",
                  green="#1a7f37", blue="#0969da", amber="#9a6700", red="#cf222e",
                  key="#eaeef2", keytop="#ffffff", keyside="#afb8c1"),
}
CHAR_W = 0.6  # ancho de un carácter monoespaciado, en unidades de font-size


def svg(w, h, body, t, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" font-family="{FONT}"><title>{escape(title)}</title>'
            f'<rect width="{w}" height="{h}" rx="14" fill="{t["bg"]}" stroke="{t["line"]}"/>{body}</svg>')


def txt(x, y, s, fill, size=15, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def key(x, y, label, t, w=None, h=44, size=14, color=None, press=None):
    """Una tecla con volumen. press=(delay, periodo) la anima como si se apretara."""
    w = w or max(44, int(len(label) * size * CHAR_W) + 28)
    anim = ""
    if press:
        d, p = press
        anim = (f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 3;0 0;0 0" '
                f'keyTimes="0;{d/p:.3f};{(d+0.12)/p:.3f};{(d+0.3)/p:.3f};1" dur="{p}s" repeatCount="indefinite"/>')
    return (f'<g><rect x="{x}" y="{y+4}" width="{w}" height="{h}" rx="8" fill="{t["keyside"]}"/>'
            f'<g>{anim}<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{t["key"]}" stroke="{t["line"]}"/>'
            f'<rect x="{x+4}" y="{y+3}" width="{w-8}" height="{h-10}" rx="6" fill="{t["keytop"]}"/>'
            + txt(x + w / 2, y + h / 2 + size * 0.2, label, color or t["text"], size, 600, "middle")
            + '</g></g>'), w


def window(x, y, w, h, t, title):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{t["panel"]}" stroke="{t["line"]}"/>'
            + "".join(f'<circle cx="{x+20+i*18}" cy="{y+18}" r="5.5" fill="{c}"/>'
                      for i, c in enumerate([t["red"], t["amber"], t["green"]]))
            + txt(x + w / 2, y + 23, title, t["muted"], 13, 400, "middle")
            + f'<line x1="{x}" y1="{y+36}" x2="{x+w}" y2="{y+36}" stroke="{t["line"]}"/>')


def typed(x, y, parts, start, size=16, cps=40, uid="l"):
    """Línea que se escribe sola: una máscara que se abre de izquierda a derecha, una sola vez."""
    n = sum(len(s) for s, _ in parts)
    width = n * size * CHAR_W + 4
    dur = max(n / cps, 0.15)
    spans = "".join(f'<tspan fill="{c}">{escape(s)}</tspan>' for s, c in parts)
    return (f'<clipPath id="{uid}"><rect x="{x}" y="{y-size}" width="0" height="{size*1.5}">'
            f'<animate attributeName="width" from="0" to="{width}" begin="{start}s" dur="{dur}s" fill="freeze"/>'
            f'</rect></clipPath><text x="{x}" y="{y}" font-size="{size}" clip-path="url(#{uid})" '
            f'xml:space="preserve">{spans}</text>'), start + dur


# ---------- hero ----------
def hero(t):
    W, H = 1000, 430
    b = window(24, 24, W - 48, 290, t, "manuel@dev: ~")
    lines = [
        [("$ ", t["green"]), ("whoami", t["text"])],
        [("Manuel García · software engineer & AI orchestrator", t["text"])],
        [("$ ", t["green"]), ("cat foco.txt", t["text"])],
        [("arquitectura · backend · apps · agentes de IA · motion 2D/3D", t["blue"])],
        [("$ ", t["green"]), ("ruta ", t["text"]), ('"feature nueva"', t["amber"])],
        [("→ arquitecto M5 · datos M2 · backend M2 · verificador ", t["muted"]), ("PASS ✓", t["green"])],
    ]
    clock, y = 0.4, 90
    for i, parts in enumerate(lines):
        is_cmd = parts[0][0] == "$ "
        s, clock = typed(52, y, parts, clock, 17, 28 if is_cmd else 90, f"h{i}")
        b += s
        clock += 0.35 if is_cmd else 0.6
        y += 36
    # cursor que titila al final
    b += (f'<rect x="52" y="{y-15}" width="10" height="19" fill="{t["green"]}" opacity="0">'
          f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.01;0.5;0.51;1" dur="1s" '
          f'begin="{clock}s" repeatCount="indefinite"/></rect>')
    # teclado: M A N U E L, apretándose en secuencia
    x, period = 24, 3.6
    for i, ch in enumerate("MANUEL"):
        k, w = key(x, 345, ch, t, 58, 52, 20, press=(i * 0.25, period))
        b += k
        x += w + 10
    x += 14
    for label, color in [("ctrl", t["muted"]), ("⇧", t["muted"]), ("⏎ deploy", t["green"])]:
        k, w = key(x, 345, label, t, h=52, size=15, color=color)
        b += k
        x += w + 10
    return svg(W, H, b, t, "Terminal: Manuel García, software engineer y AI orchestrator: arquitectura, backend, apps, agentes de IA y motion 2D/3D")


# ---------- orquestador ----------
def orquestador(t):
    W, H = 1000, 400
    b = window(24, 24, W - 48, H - 48, t, "ruteo · método v1.3")
    # fila de entrada
    nodes = [(60, "pedido", t["text"]), (250, "director", t["amber"]), (440, "clasifica", t["text"])]
    for x, label, c in nodes:
        k, _ = key(x, 84, label, t, 150, 46, 15, c)
        b += k
    for x in (210, 400):
        b += f'<path d="M{x+2} 107 h36" stroke="{t["muted"]}" stroke-width="2" marker-end="url(#a)"/>'
    b += (f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
          f'<path d="M0 0L10 5L0 10z" fill="{t["muted"]}"/></marker></defs>')
    b += txt(610, 103, "un nivel de modelo por tarea,", t["muted"], 14)
    b += txt(610, 123, "el más bajo que la resuelve", t["muted"], 14)
    # niveles
    levels = [("M0", "haiku", "mecánico"), ("M1", "sonnet", "chico"), ("M2", "sonnet", "normal"),
              ("M3", "opus", "difícil"), ("M4", "opus·xhigh", "riesgo"), ("M5", "fable", "plan/revisión")]
    x0, y0, w = 60, 178, 136
    for i, (lv, model, uso) in enumerate(levels):
        x = x0 + i * (w + 12)
        color = t["red"] if lv == "M4" else (t["amber"] if lv == "M5" else t["blue"])
        k, _ = key(x, y0, lv, t, w, 50, 20, color, press=(0.4 + i * 0.35, 4.2))
        b += k
        b += txt(x + w / 2, y0 + 78, model, t["text"], 13, 600, "middle")
        b += txt(x + w / 2, y0 + 97, uso, t["muted"], 12, 400, "middle")
    b += f'<path d="M515 132 V170" stroke="{t["muted"]}" stroke-width="2" marker-end="url(#a)"/>'
    # cierre
    y = 312
    b += txt(60, y, "$ verificar", t["green"], 15, 600)
    b += txt(178, y, "tests · tipos · lint · build vs. criterio de aceptación", t["text"], 15)
    b += txt(60, y + 28, "FAIL → mismo agente · 2º FAIL → un nivel arriba · zona de riesgo → OK humano", t["muted"], 13)
    # pulso que recorre la ruta
    b += (f'<circle r="5" fill="{t["green"]}"><animateMotion dur="4.2s" repeatCount="indefinite" '
          f'path="M135 107 H515 V203 H{x0 + 2*(w+12) + w/2}"/></circle>')
    return svg(W, H, b, t, "Ruteo de IA por capas: el director clasifica y asigna un nivel de modelo, de M0 a M5; todo cierra con un verificador")


# ---------- tarjetas de proyecto (de a dos, lado a lado) ----------
def card(t, path, status, title, desc, tags, uid):
    W, H = 490, 290
    b = window(14, 14, W - 28, H - 28, t, path)
    sx = W - 34 - len(status) * 12 * CHAR_W
    b += (f'<circle cx="{sx-10}" cy="32" r="4.5" fill="{t["green"]}"><animate attributeName="opacity" '
          f'values="1;.25;1" dur="1.6s" repeatCount="indefinite"/></circle>')
    b += txt(sx, 36, status, t["green"], 12, 600)
    b += txt(38, 88, title, t["text"], 24, 700)
    for i, line in enumerate(desc):
        b += txt(38, 116 + i * 20, line, t["muted"], 13)
    x, y = 38, 116 + len(desc) * 20 + 6
    for tag in tags:
        w = max(44, int(len(tag) * 11 * CHAR_W) + 28)
        if x + w > W - 36:
            x, y = 38, y + 36
        k, w = key(x, y, tag, t, h=26, size=11, color=t["blue"])
        b += k
        x += w + 7
    return svg(W, H, b, t, f"{title}: {' '.join(desc)}")


def cachibache(t):
    return card(t, "~/prod/cachibache", "live · APK", "CachiBache",
                ["Reporte ciudadano de baches con foto y GPS,",
                 "mapa, seguimiento por estados y push.",
                 "Panel de administración y reportes en PDF."],
                ["NestJS", "PostgreSQL", "TypeORM", "JWT + refresh", "OAuth", "React Native", "Expo", "Railway"],
                "cb")


def ebooks(t):
    return card(t, "~/prod/fabrica-ebook", "4 tiendas live", "Fábrica de tiendas",
                ["Un agente propio levanta una tienda entera:",
                 "ebook, landing, cobro con Mercado Pago,",
                 "entrega automática, panel, CI/CD y campaña."],
                ["agente + skill", "Next.js", "Mercado Pago", "Webhooks", "Supabase", "Meta CAPI", "Vercel"],
                "eb")


# ---------- teclado del stack ----------
def stack(t):
    W = 1000
    rows = [
        ("backend", ["TypeScript", "Node.js", "NestJS", "PostgreSQL", "TypeORM", "Prisma", "Redis", "Supabase"]),
        ("web/app", ["Next.js", "React", "React Native", "Expo", "Astro", "Tailwind", "Angular"]),
        ("ia", ["Claude Code", "subagentes", "hooks", "skills", "MCP", "memoria"]),
        ("ops", ["Docker", "GitHub Actions", "Vercel", "Railway", "Linux/VPS", "Playwright", "Jest"]),
        ("motion", ["Remotion", "Three.js", "R3F", "GSAP", "Framer Motion", "Figma"]),
    ]
    b, y = "", 34
    for label, keys in rows:
        k, w = key(30, y, label, t, 118, 46, 13, t["amber"])
        b += k
        x = 30 + w + 12
        for name in keys:
            k, w = key(x, y, name, t, h=46, size=14)
            b += k
            x += w + 9
        y += 62
    H = y + 14
    flat = ", ".join(", ".join(k) for _, k in rows)
    return svg(W, H, b, t, f"Stack en forma de teclado: {flat}")


if __name__ == "__main__":
    for old in OUT.glob("*.svg"):
        old.unlink()
    for name, fn in [("banner", hero), ("ruteo", orquestador), ("proyecto-cachibache", cachibache),
                     ("proyecto-ebooks", ebooks)]:
        for theme, t in THEMES.items():
            (OUT / f"{name}-{theme}.svg").write_text(fn(t), encoding="utf-8")
    print("ok")
