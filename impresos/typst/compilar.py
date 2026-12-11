"""Compila los documentos Typst a PDF (el PDF queda junto al .typ y no se sube a git).

  python impresos/typst/compilar.py                         todos los .typ de machotes/ e impresos/
  python impresos/typst/compilar.py machotes/impresos/tripticos/triptico-academia.typ

Antes de compilar regenera impresos/typst/datos.typ con los datos del central (herramientas/datos.py --typst).
Necesitas Typst: en VS Code la extensión Tinymist ya lo trae (para el botón de vista previa), y para este
script `brew install typst` o `pip install typst`. Fuentes: Nunito, Space Mono y Montserrat instaladas
(ver marca/tipografias.md).
"""
import os, shutil, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(RAIZ, 'herramientas'))
from datos import typst as datos_typst  # noqa: E402

LIB = {'biaani.typ', 'datos.typ'}


def documentos():
    for base in ('machotes', 'impresos'):
        for raiz, dirs, archivos in os.walk(os.path.join(RAIZ, base)):
            for a in sorted(archivos):
                if a.endswith('.typ') and a not in LIB:
                    yield os.path.join(raiz, a)


def compilar(ruta):
    salida = ruta[:-4] + '.pdf'
    try:
        import typst  # pip install typst
        typst.compile(ruta, output=salida, root=RAIZ)
    except ImportError:
        if not shutil.which('typst'):
            sys.exit('No encuentro Typst: instala con "brew install typst" o "pip install typst".')
        subprocess.run(['typst', 'compile', '--root', RAIZ, ruta, salida], check=True)
    print('✓', os.path.relpath(salida, RAIZ))


if __name__ == '__main__':
    open(os.path.join(RAIZ, 'impresos', 'typst', 'datos.typ'), 'w', encoding='utf-8').write(datos_typst())
    for r in ([os.path.abspath(a) for a in sys.argv[1:]] or documentos()):
        compilar(r)
