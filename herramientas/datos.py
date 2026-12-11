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
python herramientas/datos.py --typst     escribe impresos/typst/datos.typ (lo usan los .typ con dato("clave"))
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
    plano = general.replace('**', '')
    m = re.search(r'a más tardar el (\d+ de \w+ de \d{4})', plano)
    if m:
        d['apertura.limite'] = m.group(1)
    m = re.search(r'Desde el (\d+ de \w+ de \d{4}) la membresía completa tiene su precio regular: (\$[\d,]+) MXN en primaria, (\$[\d,]+) MXN en secundaria y (\$[\d,]+) MXN en bachillerato', plano)
    if m:
        d['regular.desde'], d['regular.primaria'], d['regular.secundaria'], d['regular.bachillerato'] = m.groups()
    m = re.search(r'Regularización en línea.*?(\$[\d,]+) MXN en primaria, (\$[\d,]+) MXN en secundaria y (\$[\d,]+) MXN en bachillerato', plano)
    if m:
        d['linea.primaria'], d['linea.secundaria'], d['linea.bachillerato'] = m.groups()
    m = re.search(r'recargo de (\$[\d,]+)', plano)
    if m:
        d['recargo'] = m.group(1)
    m = re.search(r'Descuento por hermanos:\s*(\d+%)', plano)
    if m:
        d['hermanos'] = m.group(1)
    m = re.search(r'Cupo:\s*máximo (\d+) alumnos', plano)
    if m:
        d['cupo.academia'] = m.group(1)
    # próximo taller del quinto sábado (02_talleres_mes.md)
    talleres = _leer('02_talleres_mes.md').replace('**', '')
    m = re.search(r'Próximo taller del quinto sábado: (sábado [^,]+), de ([\d:]+ a [\d:]+ h): "([^"]+)"(.*)', talleres)
    if m:
        d['taller.fecha'], d['taller.horario'], d['taller.nombre'] = m.group(1), m.group(2), m.group(3)
        resto = m.group(4)
        t = re.search(r'(\$[\d,]+) por persona o (\$[\d,]+) en pareja.*?a más tardar el (sábado \d+ de \w+); después, (\$[\d,]+) por persona o (\$[\d,]+) en pareja', resto)
        if t:
            (d['taller.persona'], d['taller.pareja'], d['taller.limite'],
             d['taller.persona_despues'], d['taller.pareja_despues']) = t.groups()
        t = re.search(r'Cupo máximo de (\d+) personas', resto)
        if t:
            d['taller.cupo'] = t.group(1)
    # cursos y grupos (04_eventos_especiales.md)
    eventos = _leer('04_eventos_especiales.md').replace('**', '')
    m = re.search(r'Costo: (\$[\d,]+) MXN por persona por el curso completo de (\d+) horas', eventos)
    if m:
        d['curso.docentes'], d['curso.docentes.horas'] = m.group(1), m.group(2)
    m = re.search(r'grupos de hasta (\d+) alumnos y 1 maestro por sesión \((\$[\d,]+) MXN por grupo, (\d+) horas\)', eventos)
    if m:
        d['grupo.escolar.cupo'], d['grupo.escolar'], d['grupo.escolar.horas'] = m.groups()
    return d


def precio(concepto):
    for f in filas():
        if len(f) >= 2 and f[0].lower() == concepto.lower():
            return f[-1]
    return None


def rellenar(texto, d=None):
    """Reemplaza {{clave}} por el dato del central. Si no existe, deja [pendiente: clave] visible (las piezas lo pintan en rojo)."""
    d = d if d is not None else datos()

    def uno(m):
        clave = m.group(1).strip()
        valor = precio(clave[7:]) if clave.startswith('precio:') else d.get(clave)
        if not valor or 'COMPLETAR' in valor or 'No disponible' in valor:
            print(f'  ⚠ sin dato en el central: {clave}', file=sys.stderr)
            return f'[pendiente: {clave}]'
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


def typst():
    """Los mismos datos como diccionario de Typst (impresos/typst/datos.typ)."""
    esc = lambda v: v.replace('\\', '\\\\').replace('"', '\\"')
    lineas = ['// GENERADO por `python herramientas/datos.py --typst` desde biaani/base-conocimiento. No lo edites:',
              '// cambia el dato en el repositorio central y vuelve a correr el comando.',
              '#let datos = (']
    for k, v in datos().items():
        if 'No disponible' not in v and 'COMPLETAR' not in v:
            lineas.append(f'  "{k}": "{esc(v)}",')
    lineas.append(')')
    return '\n'.join(lineas) + '\n'


if __name__ == '__main__':
    if sys.argv[1:] == ['--latex']:
        print(latex(), end='')
    elif sys.argv[1:] == ['--typst']:
        destino = os.path.join(RAIZ, 'impresos', 'typst', 'datos.typ')
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        open(destino, 'w', encoding='utf-8').write(typst())
        print('✓ impresos/typst/datos.typ')
    elif len(sys.argv) > 1:
        print(rellenar('{{' + sys.argv[1] + '}}'))
    else:
        for k, v in datos().items():
            print(f'{k:24} {v}')
