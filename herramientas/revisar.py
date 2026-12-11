"""Revisión rápida antes de publicar o hacer commit.

  python herramientas/revisar.py

Revisa todo el repositorio (sin entrar a los submódulos):
  1. Que no haya imágenes de pixeles (PNG, JPG…) guardadas: aquí solo va vector y texto.
  2. Que cada precio ($…) de una pieza exista en el repositorio central (biaani/base-conocimiento/).
  3. Que no queden datos [ PENDIENTE ] o [COMPLETAR] en piezas listas para publicar.
  4. Que cada pieza.svg esté al día con su pieza.json.
Termina con código 1 si encuentra un error (sirve como revisión antes del commit).
"""
import os, re, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from datos import BASE, PUBLICOS, _leer  # noqa: E402

RASTER = ('.png', '.jpg', '.jpeg', '.gif', '.webp', '.bmp', '.tif', '.tiff', '.heic')
SUBMODULOS = ('biaani', 'moodle', 'webpage')
errores, avisos = [], []

# 1. imágenes de pixeles en git
lista = subprocess.run(['git', '-C', RAIZ, 'ls-files'], capture_output=True, text=True).stdout.split()
for f in lista:
    if f.lower().endswith(RASTER):
        errores.append(f'imagen de pixeles en git: {f} (exporta a PNG solo en tu computadora; no se sube)')

# 2 y 3. precios y pendientes en piezas
central = ' '.join(_leer(a) for a in PUBLICOS)
precios_central = set(re.findall(r'\$[\d,]+', central))
for raiz, dirs, archivos in os.walk(RAIZ):
    dirs[:] = [d for d in dirs if d not in SUBMODULOS + ('node_modules', '.git')]
    if 'pieza.json' not in archivos:
        continue
    rel = os.path.relpath(raiz, RAIZ)
    textos = ''
    for a in ('pieza.svg', 'texto.md'):
        if os.path.exists(os.path.join(raiz, a)):
            textos += open(os.path.join(raiz, a), encoding='utf-8').read()
    if 'pieza.svg' not in archivos:
        errores.append(f'{rel}: falta pieza.svg → python herramientas/pieza.py {rel}')
        continue
    for precio in sorted(set(re.findall(r'\$[\d,]+', textos))):
        if precio.rstrip(',') not in precios_central:
            errores.append(f'{rel}: el precio {precio} no aparece en biaani/base-conocimiento (¿inventado o desactualizado?)')
    if re.search(r'PENDIENTE|COMPLETAR', textos, re.I) and not rel.startswith('machotes'):  # los machotes sí llevan [pendiente]
        avisos.append(f'{rel}: tiene datos [ PENDIENTE ]; no se publica hasta llenarlos (salen en rojo)')
    if os.path.getmtime(os.path.join(raiz, 'pieza.json')) > os.path.getmtime(os.path.join(raiz, 'pieza.svg')) + 1:
        avisos.append(f'{rel}: pieza.json es más nuevo que pieza.svg → python herramientas/pieza.py {rel}')

for a in avisos:
    print('⚠', a)
for e in errores:
    print('✗', e)
print('✓ Todo en orden' if not errores else f'\n{len(errores)} error(es)')
sys.exit(1 if errores else 0)
