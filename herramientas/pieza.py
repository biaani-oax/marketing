"""Genera una pieza gráfica en SVG (editable en Inkscape) a partir de su pieza.json.

  python herramientas/pieza.py redes/instagram/publicaciones/2026-12-membresia
  python herramientas/pieza.py --todas            (regenera todas las piezas del repositorio)

Escribe, junto al pieza.json:
  pieza.svg   la imagen vectorial (textos como <text>, grupos con id en español, colores por clase)
  texto.md    el copy para pegar en la red social (con hashtags y texto alternativo)

Formatos: post (1080×1350) · cuadrado (1080×1080) · historia (1080×1920) · poster (carta, 816×1056)
Datos: los {{...}} se rellenan con el repositorio central (ver herramientas/datos.py).
Reglas de marca: biaani/planes-y-guias/reglas-de-marca.md
"""
import json, os, re, sys
from xml.sax.saxutils import escape

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
KIT = os.path.join(RAIZ, 'biaani', 'kit-marca')
sys.path.insert(0, AQUI)
from datos import datos, rellenar  # noqa: E402

if not os.path.isdir(os.path.join(KIT, 'scripts')):
    sys.exit('Falta biaani/ (submódulo). Corre: git submodule update --init --recursive')
_cwd = os.getcwd()
sys.path.insert(0, os.path.join(KIT, 'scripts'))
import comun  # noqa: E402  (reutiliza logo, patrón y estilo del kit; cambia el cwd a kit-marca/)
os.chdir(_cwd)
from patron_ciencias import cubrir  # noqa: E402
PENDIENTE = re.compile(r'\[ ?(?:pendiente|PENDIENTE)[^\]]*\]')

FORMATOS = {  # ancho, alto, margen arriba, abajo, izquierda, derecha (zona segura de cada red)
    'post':     (1080, 1350, 80, 80, 80, 80),
    'cuadrado': (1080, 1080, 70, 70, 80, 80),
    'historia': (1080, 1920, 250, 300, 90, 140),
    'poster':   (816, 1056, 56, 48, 56, 56),
}
PALETA = {
    'claro':  dict(fondo='#F4EBDC', texto='#20201E', azul='#4B49E8', verde='#8AB801', naranja='#F16A3A',
                   sup='#FFFFFF', sup_op='.6', contorno='#20201E', sobre_azul='#F4EBDC', pend='#D62828'),
    'oscuro': dict(fondo='#20201E', texto='#F4EBDC', azul='#8393FF', verde='#C7F000', naranja='#FF7F53',
                   sup='#2C2C29', sup_op='1', contorno='#F4EBDC', sobre_azul='#20201E', pend='#FF6B6B'),
}
NUNITO = '"Nunito","Montserrat",Arial,sans-serif'
MONO = '"Space Mono","DejaVu Sans Mono",monospace'


def ancho_aprox(t, tam, peso):
    """Ancho aproximado de un texto (sin medir la fuente): suficiente para partir líneas."""
    t = t.replace('*', '')
    f = 0.6 if peso == 'mono' else (0.53 if peso >= 800 else 0.48)
    return len(t) * tam * f


def partir(t, tam, peso, ancho):
    lineas = []
    for parrafo in str(t).split('\n'):
        actual = ''
        for palabra in parrafo.split():
            prueba = f'{actual} {palabra}'.strip()
            if actual and ancho_aprox(prueba, tam, peso) > ancho:
                lineas.append(actual); actual = palabra
            else:
                actual = prueba
        lineas.append(actual)
    # un *acento* partido en dos líneas: se cierra y se reabre
    abierto = False
    for i, l in enumerate(lineas):
        if abierto:
            l = '*' + l
        abierto = l.count('*') % 2 == 1
        lineas[i] = l + ('*' if abierto else '')
    return lineas


def tspans(linea, clase_acento='az'):
    """'Aprende *haciendo*' → texto normal + <tspan> de color."""
    partes = linea.split('*')
    return ''.join(escape(p) if i % 2 == 0 else f'<tspan class="{clase_acento}">{escape(p)}</tspan>'
                   for i, p in enumerate(partes) if p)


def icono(nombre, x, y, tam, modo, rot=0):
    carpeta = 'svg-oscuro' if modo == 'oscuro' else 'svg'
    ruta = os.path.join(KIT, 'iconos', carpeta, nombre + '.svg')
    if not os.path.exists(ruta):
        sys.exit(f'No existe el ícono "{nombre}". Busca en biaani/kit-marca/iconos/index.json (formato categoria/nombre).')
    s = open(ruta, encoding='utf-8').read()
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    interior = re.search(r'<svg[^>]*>(.*)</svg>', re.sub(r'<title>.*?</title>', '', s, flags=re.S), re.S).group(1)
    t = f' transform="rotate({rot} {x + tam / 2:.0f} {y + tam / 2:.0f})"' if rot else ''
    return (f'<g id="icono-{nombre.split("/")[-1]}"{t}><svg x="{x:.0f}" y="{y:.0f}" width="{tam:.0f}" '
            f'height="{tam:.0f}" viewBox="{vb}">{interior}</svg></g>')


def fondo(W, H, modo, c, semilla, tipo='marca', opacidad=None):
    if tipo == 'ciencias':  # patrón de íconos de ciencias y matemáticas (herramientas/patron_ciencias.py)
        op = opacidad if opacidad is not None else (0.13 if modo == "claro" else 0.2)
        return (f'<g id="fondo"><rect width="{W}" height="{H}" class="fondo"/>'
                f'{cubrir(W, H, tam=96 * W / 1080, opacidad=op, modo=modo, semilla=semilla)}</g>')
    if modo == 'claro':
        return comun.fondo_patron(W, H, opacidad=0.16, semilla=semilla, pid='pieza')
    # oscuro: manchas orgánicas en tintes oscuros (sin patrón: una cosa u otra)
    return (f'<g id="fondo"><rect width="{W}" height="{H}" class="fondo"/>'
            f'<circle cx="{W * 0.92:.0f}" cy="{H * 0.12:.0f}" r="{W * 0.42:.0f}" fill="#282E4C"/>'
            f'<circle cx="{W * 0.05:.0f}" cy="{H * 0.9:.0f}" r="{W * 0.36:.0f}" fill="#384225"/></g>')


def construir(p):
    formato = p.get('formato', 'post')
    W, H, mt, mb, ml, mr = FORMATOS[formato]
    modo = p.get('modo', 'oscuro' if formato == 'historia' else 'claro')
    c = PALETA[modo]
    s = W / 1080  # escala: todo está pensado para 1080 de ancho
    ancho = W - ml - mr
    avisos = []
    css = (f'<style>.f{{font-family:{NUNITO}}} .m{{font-family:{MONO}}} .fondo{{fill:{c["fondo"]}}} '
           f'.tx{{fill:{c["texto"]}}} .az{{fill:{c["azul"]}}} .vd{{fill:{c["verde"]}}} .na{{fill:{c["naranja"]}}} '
           f'.k{{fill:#20201E}} .h{{fill:#F4EBDC}} .sup{{fill:{c["sup"]};fill-opacity:{c["sup_op"]}}} '
           f'.o{{stroke:{c["contorno"]};stroke-width:3;stroke-linejoin:round}} .pend{{fill:{c["pend"]}}}</style>')
    out = [css, fondo(W, H, modo, c, p.get('semilla', 7), p.get('fondo', 'marca'), p.get('fondo_opacidad'))]

    # logo
    y = mt
    alto_logo = 0
    if p.get('logo', True):
        ancho_logo = (300 if formato != 'poster' else 330) * s
        out.append(comun.logo(ml, y, ancho_logo, modo=modo, descriptor=True, pid='logo'))
        alto_logo = ancho_logo * 560 / 1600
    y += alto_logo + 40 * s

    # etiqueta (Space Mono, en píldora verde con texto carbón)
    if p.get('etiqueta'):
        t = p['etiqueta'].upper(); tam = 30 * s
        w = ancho_aprox(t, tam, 'mono') + 48 * s; h = tam * 1.9
        out.append(f'<g id="etiqueta" transform="rotate(-2 {ml + w / 2:.0f} {y + h / 2:.0f})">'
                   f'<rect x="{ml}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{h / 2:.0f}" class="vd o"/>'
                   f'<text x="{ml + 24 * s:.0f}" y="{y + h * 0.66:.0f}" class="m k" font-size="{tam:.0f}" font-weight="700">{escape(t)}</text></g>')
        y += h + 34 * s

    # titular (Nunito 900)
    if p.get('titulo'):
        tam = p.get('titulo_tam', 104) * s
        lineas = []
        for l in (p['titulo'] if isinstance(p['titulo'], list) else [p['titulo']]):
            lineas += partir(l, tam, 900, ancho)
        out.append('<g id="titular">')
        for l in lineas:
            y += tam * 1.0
            out.append(f'<text x="{ml}" y="{y:.0f}" class="f tx" font-size="{tam:.0f}" font-weight="900">{tspans(l)}</text>')
            y += tam * 0.08
        out.append('</g>')
        y += 26 * s

    # texto (Nunito 600)
    if p.get('texto'):
        tam = p.get('texto_tam', 42) * s
        out.append('<g id="texto">')
        for l in partir(p['texto'], tam, 600, ancho):
            y += tam * 1.25
            out.append(f'<text x="{ml}" y="{y:.0f}" class="f tx" font-size="{tam:.0f}" font-weight="600">{tspans(l)}</text>')
        out.append('</g>')
        y += 30 * s

    # lista: tarjetas tipo sticker con ícono, texto y dato
    if p.get('lista'):
        out.append('<g id="lista">')
        alto = p.get('lista_alto', 132) * s
        for i, it in enumerate(p['lista']):
            rot = (-1, 1)[i % 2] * 0.8
            cx, cy = ml + ancho / 2, y + alto / 2
            out.append(f'<g id="item-{i + 1}" transform="rotate({rot} {cx:.0f} {cy:.0f})">')
            out.append(f'<rect x="{ml}" y="{y:.0f}" width="{ancho}" height="{alto:.0f}" rx="{26 * s:.0f}" class="sup o"/>')
            x_txt = ml + 28 * s
            if it.get('icono'):
                ti = alto - 36 * s
                out.append(icono(it['icono'], ml + 18 * s, y + 18 * s, ti, modo))
                x_txt = ml + ti + 40 * s
            dato_w = 0
            if it.get('dato'):
                tam_d = p.get('dato_tam', 44) * s
                dato_w = ancho_aprox(it['dato'], tam_d, 'mono')
                out.append(f'<text x="{ml + ancho - 28 * s:.0f}" y="{y + alto / 2 + tam_d * 0.35:.0f}" class="m az" '
                           f'font-size="{tam_d:.0f}" font-weight="700" text-anchor="end">{escape(it["dato"])}</text>')
            tam_t = 38 * s
            if it.get('sub'):
                out.append(f'<text x="{x_txt:.0f}" y="{y + alto * 0.45:.0f}" class="f tx" font-size="{tam_t:.0f}" font-weight="800">{tspans(it["texto"])}</text>')
                out.append(f'<text x="{x_txt:.0f}" y="{y + alto * 0.45 + tam_t * 1.05:.0f}" class="f tx" font-size="{tam_t * 0.72:.0f}" font-weight="600">{tspans(it["sub"])}</text>')
            else:
                out.append(f'<text x="{x_txt:.0f}" y="{y + alto / 2 + tam_t * 0.35:.0f}" class="f tx" font-size="{tam_t:.0f}" font-weight="800">{tspans(it["texto"])}</text>')
            if ancho_aprox(it['texto'], tam_t, 800) + (x_txt - ml) + dato_w + 60 * s > ancho:
                avisos.append(f'el texto "{it["texto"]}" puede encimarse con su dato: acórtalo')
            out.append('</g>')
            y += alto + 22 * s
        out.append('</g>')
        y -= 22 * s

    # foto: hueco punteado para poner la foto del producto en Inkscape (no se guardan pixeles en git)
    if p.get('foto'):
        f = p['foto'] if isinstance(p['foto'], dict) else {'texto': p['foto']}
        alto = f.get('alto', 420) * s
        y += 10 * s
        out.append(f'<g id="foto"><rect x="{ml}" y="{y:.0f}" width="{ancho}" height="{alto:.0f}" rx="{26 * s:.0f}" '
                   f'class="sup" stroke="{c["contorno"]}" stroke-width="{4 * s:.1f}" stroke-dasharray="{18 * s:.0f} {12 * s:.0f}"/>'
                   f'<text x="{ml + ancho / 2:.0f}" y="{y + alto / 2 + 12 * s:.0f}" class="f tx" font-size="{34 * s:.0f}" '
                   f'font-weight="800" text-anchor="middle">{escape(f.get("texto", "[pendiente: foto]"))}</text></g>')
        y += alto + 10 * s

    # llamado a la acción (abajo, bloque naranja con texto carbón)
    pie_h = 0
    if p.get('pie'):
        pie_h = 30 * s * 1.6
    cta_top = H - mb - pie_h
    if p.get('cta'):
        cta = p['cta'] if isinstance(p['cta'], dict) else {'titulo': p['cta']}
        tam1, tam2 = 50 * s, 40 * s
        h = 40 * s + tam1 * 1.15 + (tam2 * 1.3 if cta.get('texto') else 0) + 28 * s
        cta_top -= h
        out.append(f'<g id="cta" transform="rotate(-1.5 {W / 2:.0f} {cta_top + h / 2:.0f})">'
                   f'<rect x="{ml}" y="{cta_top:.0f}" width="{ancho}" height="{h:.0f}" rx="{26 * s:.0f}" class="na o"/>'
                   f'<text x="{ml + 36 * s:.0f}" y="{cta_top + 34 * s + tam1:.0f}" class="f k" font-size="{tam1:.0f}" font-weight="900">{escape(cta["titulo"])}</text>')
        if cta.get('texto'):
            out.append(f'<text x="{ml + 36 * s:.0f}" y="{cta_top + 34 * s + tam1 + tam2 * 1.3:.0f}" class="m k" font-size="{tam2:.0f}" font-weight="700">{escape(cta["texto"])}</text>')
        out.append('</g>')
        cta_top -= 30 * s

    # íconos decorativos en el hueco que quede
    if p.get('iconos'):
        hueco = cta_top - y
        n = len(p['iconos'])
        tam = min(220 * s, hueco - 20 * s, (ancho - (n - 1) * 30 * s) / n)
        if tam < 70 * s:
            avisos.append('no hay espacio para los íconos decorativos: quita texto o íconos')
        else:
            x0 = ml + (ancho - (n * tam + (n - 1) * 30 * s)) / 2
            out.append('<g id="iconos">')
            for i, nombre in enumerate(p['iconos']):
                out.append(icono(nombre, x0 + i * (tam + 30 * s), y + (hueco - tam) / 2, tam, modo, rot=(-4, 3, -2, 4)[i % 4]))
            out.append('</g>')
    if y > cta_top + 30 * s:
        avisos.append('el contenido se encima con el CTA: acorta textos o la lista')

    if p.get('pie'):
        tam = 26 * s
        out.append(f'<text id="pie" x="{ml}" y="{H - mb:.0f}" class="m tx" font-size="{tam:.0f}">{escape(p["pie"])}</text>')
    if formato == 'historia':
        out.append(f'<g id="zona-segura-guia" style="display:none"><rect x="{ml}" y="{mt}" width="{ancho}" height="{H - mt - mb}" '
                   f'fill="none" stroke="#ff00ff" stroke-dasharray="12 12"/></g>')

    titulo = p.get('nombre', 'pieza')
    out = [PENDIENTE.sub(lambda m: f'<tspan class="pend">{m.group(0)}</tspan>', o) if '<text' in o else o for o in out]
    return comun.doc(W, H, '\n'.join(out), f'{titulo} · {formato} {W}×{H} · modo {modo}'), avisos


def texto_md(p):
    pub = p.get('publicacion', {})
    if not pub:
        return None
    lineas = [f'# {p.get("nombre", "Pieza")}', '',
              f'**Dónde:** {", ".join(pub.get("redes", []))}  ', f'**Formato:** {p.get("formato", "post")}', '',
              '## Texto de la publicación', '', pub.get('texto', '').strip(), '']
    if pub.get('hashtags'):
        lineas += [' '.join('#' + h.lstrip('#') for h in pub['hashtags']), '']
    if pub.get('alt'):
        lineas += ['## Texto alternativo (accesibilidad)', '', pub['alt'], '']
    if p.get('fuentes'):
        lineas += ['## De dónde salen los datos', ''] + [f'- `{f}`' for f in p['fuentes']] + ['']
    lineas += ['---', '_Generado por `herramientas/pieza.py` desde `pieza.json`. Edita el JSON, no este archivo._', '']
    return '\n'.join(lineas)


def generar(carpeta):
    ruta = os.path.join(carpeta, 'pieza.json')
    crudo = open(ruta, encoding='utf-8').read()
    p = json.loads(rellenar(crudo, DATOS))
    antes = os.getcwd(); os.chdir(KIT)  # comun.py lee logo y patrón con rutas relativas a kit-marca/
    try:
        svg, avisos = construir(p)
    finally:
        os.chdir(antes)
    open(os.path.join(carpeta, 'pieza.svg'), 'w', encoding='utf-8').write(svg)
    md = texto_md(p)
    if md:
        open(os.path.join(carpeta, 'texto.md'), 'w', encoding='utf-8').write(md)
    print(f'✓ {os.path.relpath(carpeta, RAIZ)}/pieza.svg' + (' + texto.md' if md else ''))
    for a in avisos:
        print(f'  ⚠ {a}')
    if PENDIENTE.search(svg):
        print('  ⚠ tiene datos [pendiente] (en rojo): no se publica así')


def todas():
    for raiz, dirs, archivos in os.walk(RAIZ):
        dirs[:] = [d for d in dirs if d not in ('biaani', 'moodle', 'webpage', 'node_modules', '.git')]
        if 'pieza.json' in archivos:
            yield raiz


if __name__ == '__main__':
    DATOS = datos()
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    objetivos = sorted(todas()) if sys.argv[1] == '--todas' else [os.path.abspath(a) for a in sys.argv[1:]]
    for c in objetivos:
        generar(c)
