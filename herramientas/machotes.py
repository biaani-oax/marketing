"""Machotes de papelería y portadas en SVG (editables en Inkscape) con el patrón de ciencias.

  python herramientas/machotes.py            → genera todos
  python herramientas/machotes.py tarjeta    → solo uno (tarjeta · portada · sobre · gafete)

Escribe en machotes/impresos/<machote>/ y machotes/redes/facebook-portada/.
Los datos (WhatsApp, correo, dirección, taller) vienen del central con herramientas/datos.py.
Lo que no existe en el central sale como "[pendiente: …]" en rojo: cámbialo en Inkscape o,
mejor, agrégalo al central y vuelve a correr este script.

Si editas un SVG a mano, guárdalo con otro nombre (…-final.svg): este script los sobrescribe.
"""
import os, re, sys
from xml.sax.saxutils import escape

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
KIT = os.path.join(RAIZ, 'biaani', 'kit-marca')
sys.path.insert(0, AQUI)
from datos import datos  # noqa: E402
from patron_ciencias import cubrir  # noqa: E402

_cwd = os.getcwd()
sys.path.insert(0, os.path.join(KIT, 'scripts'))
import comun  # noqa: E402  (logo e isotipo del kit; cambia el cwd a kit-marca/)
os.chdir(_cwd)

K, A, V, N, H = '#20201E', '#4B49E8', '#8AB801', '#F16A3A', '#F4EBDC'
ROJO = '#D62828'  # solo para marcar [pendiente]: no es color de marca
NUNITO = 'Nunito, Montserrat, Arial Rounded MT Bold, Arial, sans-serif'
MONO = 'Space Mono, DejaVu Sans Mono, monospace'
PT = 0.3528  # 1 pt en mm
PEND = re.compile(r'\[pendiente[^\]]*\]')
D = {}


def dato(clave):
    v = D.get(clave)
    return v if v and 'COMPLETAR' not in v and 'No disponible' not in v else f'[pendiente: {clave}]'


def t(x, y, s, tam, peso=700, color=K, ancla='start', fam=NUNITO, extra=''):
    """Texto; los [pendiente: …] dentro salen en rojo. tam en unidades del dibujo."""
    s = escape(s)
    s = PEND.sub(lambda m: f'<tspan fill="{ROJO}">{m.group(0)}</tspan>', s)
    return (f'<text x="{x:.2f}" y="{y:.2f}" font-family="{fam}" font-size="{tam:.2f}" font-weight="{peso}" '
            f'fill="{color}" text-anchor="{ancla}"{extra}>{s}</text>')


def panel(x, y, w, h, r, trazo, rot=0, fill=H, gid='panel'):
    cx, cy = x + w / 2, y + h / 2
    return (f'<rect id="{gid}" x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r:.2f}" fill="{fill}" '
            f'stroke="{K}" stroke-width="{trazo:.2f}" stroke-linejoin="round" transform="rotate({rot} {cx:.2f} {cy:.2f})"/>')


def logo(x, y, ancho, modo='claro', pid='logo'):
    antes = os.getcwd(); os.chdir(KIT)
    try:
        return comun.logo(x, y, ancho, modo=modo, descriptor=True, pid=pid)
    finally:
        os.chdir(antes)


def isotipo(x, y, tam):
    antes = os.getcwd(); os.chdir(KIT)
    try:
        return comun.isotipo(x, y, tam)
    finally:
        os.chdir(antes)


def qr(x, y, tam):
    s = open(os.path.join(KIT, 'fisico', 'qr', 'qr-enlaces-biaani.svg'), encoding='utf-8').read()
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    interior = re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1)
    return f'<g id="qr"><svg x="{x}" y="{y}" width="{tam}" height="{tam}" viewBox="{vb}">{interior}</svg></g>'


def direccion_corta():
    """La dirección del central en dos renglones cortos (abrevia Colonia y Agencia de)."""
    d = dato('direccion')
    m = re.match(r'(.+?), Colonia (.+?), Agencia de (.+?), (.+?), Oaxaca, (C\.P\. \d+)', d)
    if not m:
        return d, ''
    return f'{m.group(1)}, Col. {m.group(2)}', f'{m.group(3)}, {m.group(4)} · {m.group(5)}'


def doc(w, h, cuerpo, titulo, unidades=None):
    tam = f' width="{unidades[0]}" height="{unidades[1]}"' if unidades else ''
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<!-- BIAANI · {titulo} · editable en Inkscape · '
            f'generado por herramientas/machotes.py -->\n<svg xmlns="http://www.w3.org/2000/svg"{tam} '
            f'viewBox="0 0 {w} {h}"><title>{titulo}</title>\n{cuerpo}\n</svg>\n')


def guardar(ruta, contenido):
    ruta = os.path.join(RAIZ, ruta)
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    open(ruta, 'w', encoding='utf-8').write(contenido)
    print('✓', os.path.relpath(ruta, RAIZ))


# ───────────────────────── tarjeta de presentación ─────────────────────────
# 9 × 5 cm + 3 mm de rebase por lado = 96 × 56 mm. Unidades del dibujo = mm.
TW, TH, REB = 96, 56, 3
VARIANTES = {'suave': 0.24, 'completa': 1}


def guias_tarjeta():
    return (f'<g id="GUIAS-ocultar-al-exportar" style="display:none">'
            f'<rect x="{REB}" y="{REB}" width="90" height="50" fill="none" stroke="#ff00ff" stroke-width="0.2"/>'
            f'<rect x="{REB + 4}" y="{REB + 4}" width="82" height="42" fill="none" stroke="#00aaff" stroke-width="0.2" stroke-dasharray="1 1"/></g>')


def tarjeta_frente(op, semilla):
    p = [f'<rect id="fondo" width="{TW}" height="{TH}" fill="{H}"/>',
         cubrir(TW, TH, tam=7.4, opacidad=op, semilla=semilla),
         '<g id="centro">',
         panel(19, 13.5, 58, 29, 3.2, 0.55, -2),
         logo(23.5, 17, 49),
         t(TW / 2, 39.2, 'Aprender haciendo.', 9 * PT, 800, A, 'middle'),
         '</g>', guias_tarjeta()]
    return '\n'.join(p)


def tarjeta_reverso(op, semilla):
    d1, d2 = direccion_corta()
    x = 10.5
    p = [f'<rect id="fondo" width="{TW}" height="{TH}" fill="{H}"/>',
         cubrir(TW, TH, tam=7.4, opacidad=op, semilla=semilla + 1),
         '<g id="datos">', panel(6.5, 7, 55.5, 42, 3, 0.55, -1.2),
         isotipo(x, 10.3, 6.2),
         t(x + 7.6, 15.2, 'Edgardo [pendiente]', 10 * PT, 900),
         t(x, 20.8, 'Fundador · Biaani Academia STEAM', 6.5 * PT, 800, A),
         f'<path d="M{x},23.6 h4 m1.6,0 h4" stroke="{N}" stroke-width="0.9" stroke-linecap="round"/>',
         t(x, 28.6, f'WhatsApp {dato("whatsapp")}', 7.5 * PT, 800, K, fam=NUNITO),
         t(x, 32.6, dato('correo'), 6.5 * PT, 600),
         t(x, 36.4, f'{dato("instagram")} · Facebook: Biaani Academia', 6.5 * PT, 600),
         t(x, 41.2, d1, 6 * PT, 600),
         t(x, 44.3, d2, 6 * PT, 600),
         '</g>',
         '<g id="escaneame">', panel(64.5, 9, 25, 34, 3, 0.55, 1.5, fill='#FFFFFF'),
         qr(67, 11.2, 20),
         t(77, 35.6, 'Escanéame', 7 * PT, 900, K, 'middle'),
         t(77, 39.2, 'WhatsApp · redes · mapa', 5 * PT, 600, K, 'middle'),
         '</g>', guias_tarjeta()]
    return '\n'.join(p)


def tarjeta():
    for nombre, op in VARIANTES.items():
        guardar(f'machotes/impresos/tarjeta/tarjeta-frente-{nombre}.svg',
                doc(TW, TH, tarjeta_frente(op, 11), f'Tarjeta · frente · patrón {nombre}', ('96mm', '56mm')))
        guardar(f'machotes/impresos/tarjeta/tarjeta-reverso-{nombre}.svg',
                doc(TW, TH, tarjeta_reverso(op, 11), f'Tarjeta · reverso · patrón {nombre}', ('96mm', '56mm')))


# ───────────────────────── portada de Facebook ─────────────────────────
def portada():
    W, Hh = 1640, 624   # el celular recorta los lados: lo importante va en los 1100 px del centro
    for nombre, op in VARIANTES.items():
        p = [f'<rect id="fondo" width="{W}" height="{Hh}" fill="{H}"/>',
             cubrir(W, Hh, tam=74, opacidad=op if op < 1 else 1, semilla=21),
             '<g id="centro">', panel(470, 120, 700, 384, 34, 4, -1.5),
             logo(540, 165, 560),
             t(W / 2, 410, 'Aprender haciendo.', 54, 900, A, 'middle'),
             t(W / 2, 462, f'Sábados en Oaxaca · WhatsApp {dato("whatsapp")}', 26, 700, K, 'middle', fam=MONO),
             '</g>',
             f'<g id="zona-segura-guia" style="display:none"><rect x="270" y="0" width="1100" height="{Hh}" fill="none" stroke="#ff00ff" stroke-dasharray="12 12"/></g>']
        guardar(f'machotes/redes/facebook-portada/portada-{nombre}.svg',
                doc(W, Hh, '\n'.join(p), f'Portada de Facebook · 1640×624 · patrón {nombre}'))


# ───────────────────────── sobre DL (22 × 11 cm) ─────────────────────────
def sobre():
    W, Hh = 220, 110
    d1, d2 = direccion_corta()
    p = [f'<rect id="fondo" width="{W}" height="{Hh}" fill="#FFFFFF"/>',
         f'<g id="franja">{cubrir(46, Hh, tam=9, opacidad=0.9, semilla=5, x0=W - 46, gid="patron-franja")}</g>',
         f'<rect x="{W - 46}" y="0" width="0.8" height="{Hh}" fill="{K}"/>',
         '<g id="remitente">', logo(10, 9, 46),
         t(10, 31, d1, 7 * PT, 600), t(10, 34.6, d2, 7 * PT, 600),
         t(10, 38.2, f'WhatsApp {dato("whatsapp")} · {dato("correo")}', 7 * PT, 600), '</g>',
         '<g id="destinatario">',
         t(70, 62, 'Para:', 10 * PT, 900),
         *[f'<path d="M84,{y} H164" stroke="{K}" stroke-width="0.3"/>' for y in (62, 71, 80, 89)],
         '</g>']
    guardar('machotes/impresos/sobre/sobre-dl.svg', doc(W, Hh, '\n'.join(p), 'Sobre DL 22 × 11 cm', ('220mm', '110mm')))


# ───────────────────────── gafete de taller (9 × 13 cm) ─────────────────────────
def gafete():
    W, Hh = 90, 130
    p = [f'<rect id="fondo" width="{W}" height="{Hh}" fill="{H}"/>',
         cubrir(W, 46, tam=9, opacidad=1, semilla=8, gid='patron-arriba'),
         f'<rect x="0" y="46" width="{W}" height="0.8" fill="{K}"/>',
         f'<rect x="35" y="6" width="20" height="5" rx="2.5" fill="#FFFFFF" stroke="{K}" stroke-width="0.5"/>',
         '<g id="logo-centro">', panel(14, 22, 62, 22, 3, 0.55, -2), logo(18.5, 25.5, 53, pid='logo-g'), '</g>',
         t(W / 2, 60, 'PARTICIPANTE', 9 * PT, 700, A, 'middle', fam=MONO),
         f'<path d="M12,80 H78" stroke="{K}" stroke-width="0.4"/>',
         t(W / 2, 86, 'nombre', 7 * PT, 600, K, 'middle'),
         '<g id="taller">', panel(10, 94, 70, 24, 3, 0.55, 1, fill='#FFFFFF'),
         t(W / 2, 102.5, dato('taller.nombre'), 7.5 * PT, 900, K, 'middle'),
         t(W / 2, 108.5, dato('taller.fecha'), 7 * PT, 700, K, 'middle', fam=MONO),
         t(W / 2, 113.5, dato('taller.horario'), 7 * PT, 700, K, 'middle', fam=MONO),
         '</g>']
    guardar('machotes/impresos/gafete/gafete-taller.svg', doc(W, Hh, '\n'.join(p), 'Gafete de taller 9 × 13 cm', ('90mm', '130mm')))


TODOS = {'tarjeta': tarjeta, 'portada': portada, 'sobre': sobre, 'gafete': gafete}

if __name__ == '__main__':
    D.update(datos())
    for nombre in (sys.argv[1:] or TODOS):
        TODOS[nombre]()
