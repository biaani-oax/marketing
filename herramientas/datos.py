r"""Datos de la academia leídos del repositorio central (submódulo biaani/), sin copiarlos.

Uso en textos de pieza.json:
  {{whatsapp}} {{correo}} {{instagram}} {{facebook}} {{direccion}}
  {{completa.primaria}}  {{examen.secundaria}}  {{media.bachillerato}}   (membresía mensual)
  {{muestra.primaria}}   {{inscripcion}}
  {{precio:Adorno de MDF con nombre}}   (cualquier fila de una tabla de base-conocimiento:
                                          busca la primera columna y devuelve la última)

python herramientas/datos.py            lista todas las claves con su valor
python herramientas/datos.py precio:"Paquete de 6 adornos"
python herramientas/datos.py --latex     macros \dato{...} para LaTeX (las usa impresos/latex/compilar.py)
"""
import os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(RAIZ, 'biaani', 'base-conocimiento')
PUBLICOS = ['01_info_general.md', '02_talleres_mes.md', '03_catalogo_productos.md', '04_eventos_especiales.md']


def _leer(nombre):
    ruta = os.path.join(BASE, nombre)
    if not os.path.exists(ruta):
        sys.exit('Falta biaani/ (submódulo). Corre: git submodule update --init --recursive')
    texto = open(ruta, encoding='utf-8').read()
    return re.sub(r'<!--.*?-->', '', texto, flags=re.S)


def _limpia(celda):
    return re.sub(r'\*\*|\s+MXN', '', celda).strip()


def filas(nombre=None):
    """Todas las filas de tabla (lista de celdas limpias) de uno o de todos los archivos públicos."""
    for archivo in ([nombre] if nombre else PUBLICOS):
        for linea in _leer(archivo).splitlines():
            if linea.startswith('|') and not re.match(r'^\|[\s:|-]+\|$', linea):
                yield [_limpia(c) for c in linea.strip().strip('|').split('|')]


def datos():
    d = {}
    general = _leer('01_info_general.md')
    claves = {'WhatsApp': 'whatsapp', 'Correo': 'correo', 'Instagram': 'instagram',
              'Facebook': 'facebook', 'Dirección': 'direccion', 'TikTok': 'tiktok', 'Sitio web': 'web'}
    for f in filas('01_info_general.md'):
        if len(f) == 2 and f[0] in claves:
            d[claves[f[0]]] = re.sub(r'\s*\(.*?\)', '', f[1]).strip()
        if len(f) == 4 and f[0] in ('Primaria', 'Secundaria', 'Bachillerato'):
            nivel = f[0].lower()
            for clave, celda in zip(('completa', 'examen', 'media'), f[1:]):
                d[f'{clave}.{nivel}'] = re.sub(r'\s*\(.*?\)', '', celda).strip()
    m = re.search(r'Cuesta \*\*(\$[\d,]+) MXN en primaria, (\$[\d,]+) MXN en secundaria y (\$[\d,]+) MXN en bachillerato', general)
    if m:
        d['muestra.primaria'], d['muestra.secundaria'], d['muestra.bachillerato'] = m.groups()
    for f in filas('01_info_general.md'):
        if f[0].startswith('Inscripción con kit'):
            d['inscripcion'] = f[-1]
    return d


def precio(concepto):
    for f in filas():
        if len(f) >= 2 and f[0].lower() == concepto.lower():
            return f[-1]
    return None


def rellenar(texto, d=None):
    """Reemplaza {{clave}} por el dato del central. Si no existe, deja [ PENDIENTE: clave ] visible."""
    d = d if d is not None else datos()

    def uno(m):
        clave = m.group(1).strip()
        valor = precio(clave[7:]) if clave.startswith('precio:') else d.get(clave)
        if not valor or 'COMPLETAR' in valor or 'No disponible' in valor:
            print(f'  ⚠ sin dato en el central: {clave}', file=sys.stderr)
            return f'[ PENDIENTE: {clave} ]'
        return valor
    return re.sub(r'\{\{([^}]+)\}\}', uno, texto)


def latex():
    """Los mismos datos como macros de LaTeX: \\dato{completa.primaria} → $1,000."""
    esc = lambda v: v.replace('\\', '').replace('$', r'\$').replace('#', r'\#').replace('&', r'\&').replace('%', r'\%').replace('_', r'\_')
    lineas = ['% GENERADO por herramientas/datos.py --latex desde biaani/base-conocimiento. No lo edites.',
              r'\providecommand\dato[1]{\ifcsname dato@#1\endcsname\csname dato@#1\endcsname\else[\,PENDIENTE: #1\,]\fi}']
    for k, v in datos().items():
        if 'No disponible' not in v and 'COMPLETAR' not in v:
            lineas.append(rf'\expandafter\def\csname dato@{k}\endcsname{{{esc(v)}}}')
    return '\n'.join(lineas) + '\n'


if __name__ == '__main__':
    if sys.argv[1:] == ['--latex']:
        print(latex(), end='')
    elif len(sys.argv) > 1:
        print(rellenar('{{' + sys.argv[1] + '}}'))
    else:
        for k, v in datos().items():
            print(f'{k:24} {v}')
