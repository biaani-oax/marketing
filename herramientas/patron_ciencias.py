"""Patrón de ciencias y matemáticas: cubre un área completa con los íconos del kit
(matemáticas, física, química, biología, astronomía, geometría) y ecuaciones en serif itálica.

Los íconos quedan sueltos (no como <pattern>), así en Inkscape puedes mover, cambiar o borrar
cualquiera. Se usa desde otros generadores:

    from patron_ciencias import cubrir
    cubrir(ancho, alto, tam=60, opacidad=0.22, modo='claro', semilla=3)

  opacidad 1      → versión "completa" (sin transparencia)
  opacidad ~0.2   → versión "suave" (marca de agua detrás del texto)

También genera las láminas sueltas para usarlas de fondo en Typst o Inkscape:

    python herramientas/patron_ciencias.py      → marca/patron-ciencias/*.svg
"""
import os, random, re

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
ICONOS = os.path.join(RAIZ, 'biaani', 'kit-marca', 'iconos')

CATEGORIAS = ['matematicas', 'fisica', 'quimica', 'biologia', 'astronomia', 'geometria']
QUITAR = {'calculadora'}  # íconos que se ven pesados en patrón chico
ECUACIONES = ['π', 'a²+b²=c²', 'E=mc²', 'Σ', '√2', '∫ f(x) dx', 'F=ma', 'H₂O', 'Δx', '∞',
              'y=mx+b', 'sen θ', 'PV=nRT', '½', 'v=d/t', 'x²', 'C₆H₁₂O₆', 'λ']
SERIF = 'STIX Two Text,STIX Two Math,Cambria Math,Georgia,serif'
COLORES = {'claro': ['#20201E', '#4B49E8', '#20201E', '#4B49E8', '#B83C00'],
           'oscuro': ['#F4EBDC', '#8393FF', '#C7F000', '#FF7F53']}

_cache = {}


def _iconos(modo):
    if modo in _cache:
        return _cache[modo]
    carpeta = os.path.join(ICONOS, 'svg-oscuro' if modo == 'oscuro' else 'svg')
    if not os.path.isdir(carpeta):
        raise SystemExit('Falta biaani/ (submódulo). Corre: git submodule update --init --recursive')
    lista = []
    for cat in CATEGORIAS:
        for archivo in sorted(os.listdir(os.path.join(carpeta, cat))):
            nombre = archivo[:-4]
            if nombre in QUITAR:
                continue
            s = open(os.path.join(carpeta, cat, archivo), encoding='utf-8').read()
            vb = re.search(r'viewBox="([^"]+)"', s).group(1)
            interior = re.search(r'<svg[^>]*>(.*)</svg>', re.sub(r'<title>.*?</title>', '', s, flags=re.S), re.S).group(1)
            lista.append((nombre, vb, interior))
    _cache[modo] = lista
    return lista


def cubrir(w, h, tam=60, opacidad=0.22, modo='claro', semilla=3, ecuaciones=0.22, x0=0, y0=0, gid='patron-ciencias'):
    """Grupo SVG que llena el rectángulo (x0, y0, w, h) con íconos de ciencias y ecuaciones.
    tam = tamaño de cada ícono; el paso de la cuadrícula es 1.45 × tam, con filas desfasadas."""
    rnd = random.Random(semilla)
    iconos = _iconos(modo)[:]
    rnd.shuffle(iconos)
    paso = tam * 1.45
    out = [f'<clipPath id="clip-{gid}"><rect x="{x0}" y="{y0}" width="{w}" height="{h}"/></clipPath>',
           f'<g id="{gid}" clip-path="url(#clip-{gid})" opacity="{opacidad}">']
    recientes = []
    fila = 0
    y = y0 - tam * 0.4
    while y < y0 + h:
        x = x0 - tam * 0.5 + (paso / 2 if fila % 2 else 0)
        while x < x0 + w:
            jx, jy = rnd.uniform(-0.12, 0.12) * tam, rnd.uniform(-0.12, 0.12) * tam
            rot = rnd.choice([-14, -9, -5, 0, 5, 9, 14])
            cx, cy = x + tam / 2 + jx, y + tam / 2 + jy
            if rnd.random() < ecuaciones:
                eq = rnd.choice(ECUACIONES)
                t = tam * (0.62 if len(eq) <= 2 else 0.34 if len(eq) <= 5 else 0.24)
                color = rnd.choice(COLORES[modo])
                out.append(f'<text x="{cx:.1f}" y="{cy + t * 0.35:.1f}" font-family="{SERIF}" font-style="italic" '
                           f'font-size="{t:.1f}" fill="{color}" text-anchor="middle" '
                           f'transform="rotate({rot} {cx:.1f} {cy:.1f})">{eq}</text>')
            else:
                # al azar, sin repetir ninguno de los últimos 20 (evita franjas repetidas)
                nombre, vb, interior = rnd.choice([i for i in iconos if i[0] not in recientes])
                recientes = (recientes + [nombre])[-20:]
                out.append(f'<g transform="rotate({rot} {cx:.1f} {cy:.1f})"><svg x="{cx - tam / 2:.1f}" y="{cy - tam / 2:.1f}" '
                           f'width="{tam:.1f}" height="{tam:.1f}" viewBox="{vb}">{interior}</svg></g>')
            x += paso
        y += paso * 0.86
        fila += 1
    out.append('</g>')
    return ''.join(out)


def lamina(w, h, tam, opacidad, modo, semilla=3, unidades=None, titulo=''):
    fondo = '#20201E' if modo == 'oscuro' else '#F4EBDC'
    tam_attr = f' width="{unidades[0]}" height="{unidades[1]}"' if unidades else ''
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<!-- BIAANI · patrón de ciencias y matemáticas · {titulo} · '
            f'generado por herramientas/patron_ciencias.py -->\n'
            f'<svg xmlns="http://www.w3.org/2000/svg"{tam_attr} viewBox="0 0 {w} {h}">'
            f'<rect id="fondo" width="{w}" height="{h}" fill="{fondo}"/>'
            f'{cubrir(w, h, tam, opacidad, modo, semilla)}</svg>\n')


LAMINAS = {  # nombre: (ancho, alto, tamaño del ícono, opacidad, modo, unidades físicas)
    'carta-vertical-suave':     (816, 1056, 54, 0.16, 'claro', ('8.5in', '11in')),
    'carta-vertical-completa':  (816, 1056, 54, 1, 'claro', ('8.5in', '11in')),
    'carta-horizontal-suave':   (1056, 816, 54, 0.16, 'claro', ('11in', '8.5in')),
    'carta-horizontal-completa': (1056, 816, 54, 1, 'claro', ('11in', '8.5in')),
    'cuadro-suave':             (1080, 1080, 96, 0.18, 'claro', None),
    'cuadro-oscuro':            (1080, 1080, 96, 0.22, 'oscuro', None),
}

if __name__ == '__main__':
    destino = os.path.join(RAIZ, 'marca', 'patron-ciencias')
    os.makedirs(destino, exist_ok=True)
    for nombre, (w, h, tam, op, modo, u) in LAMINAS.items():
        ruta = os.path.join(destino, f'{nombre}.svg')
        open(ruta, 'w', encoding='utf-8').write(lamina(w, h, tam, op, modo, unidades=u, titulo=nombre))
        print('✓', os.path.relpath(ruta, RAIZ))
