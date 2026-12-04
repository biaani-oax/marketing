"""Compila un impreso LaTeX de marketing con los datos y la marca del repositorio central.

  python impresos/latex/compilar.py impresos/latex/cartel-precios-entrada.tex

1. Genera datos-central.tex (precios y contacto de biaani/base-conocimiento) junto al .tex.
2. Agrega a TEXINPUTS esta carpeta y los logos/íconos en PDF de biaani/kit-marca/latex/.
3. Corre latexmk con XeLaTeX (necesita TeX Live o MiKTeX, y las fuentes Nunito y Space Mono instaladas).
El PDF queda junto al .tex y no se sube a git.
"""
import os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ, 'herramientas'))
from datos import latex  # noqa: E402

if len(sys.argv) < 2:
    sys.exit(__doc__)
tex = os.path.abspath(sys.argv[1])
carpeta = os.path.dirname(tex)
open(os.path.join(carpeta, 'datos-central.tex'), 'w', encoding='utf-8').write(latex())

kit = os.path.join(RAIZ, 'biaani', 'kit-marca', 'latex')
rutas = [AQUI, os.path.join(kit, 'marca'), os.path.join(kit, 'iconos')]
env = dict(os.environ, TEXINPUTS=os.pathsep.join(rutas) + os.pathsep + os.environ.get('TEXINPUTS', ''))
r = subprocess.run(['latexmk', '-xelatex', '-interaction=nonstopmode', os.path.basename(tex)], cwd=carpeta, env=env)
sys.exit(r.returncode)
