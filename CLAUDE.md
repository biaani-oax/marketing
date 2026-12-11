# Biaani · marketing · instrucciones para Claude Code

- `biaani/`, `moodle/` y `webpage/` son **submódulos de solo lectura**. No edites ni hagas commit dentro de ellos; si falta algo, dilo y propón el cambio en su repositorio.
- Reglas de marca: `biaani/planes-y-guias/reglas-de-marca.md`. Tipografía por uso: `marca/tipografias.md`. Formatos: `marca/formatos.md`.
- Datos de la academia: `biaani/base-conocimiento/`. **Nunca inventes precios, fechas ni teléfonos.** En `pieza.json` usa `{{whatsapp}}`, `{{completa.primaria}}`, `{{precio:<concepto de una tabla>}}` (ver `herramientas/datos.py`); en LaTeX, `\dato{...}`; en Typst, `#dato("...")`. Si falta: `[pendiente: …]` en rojo (`#pend()` en Typst).
- Guías de estudio y temas educativos: `moodle/materias/`. Úsalas como fuente del pilar Educativo; no las copies.
- **Nada de imágenes de pixeles en git** (PNG, JPG…): solo SVG, Typst, HTML, LaTeX, Python y Markdown. Los PNG/PDF/MP4 los exporta la persona en su computadora.
- Piezas gráficas: carpeta `AAAA-MM-DD-tema/` con `pieza.json` → `python herramientas/pieza.py <carpeta>` → `pieza.svg` + `texto.md`. Antes de terminar: `python herramientas/revisar.py` debe decir "Todo en orden".
- Íconos: busca en `biaani/kit-marca/iconos/index.json` (se nombran `categoria/nombre`). No dibujes uno que ya exista.
- Videos: `videos/hyperframes/` (lee su README.md y CLAUDE.md). No generes MP4: los renderiza la persona en su computadora.
- LaTeX de impresos: `impresos/latex/` (clase `biaani-impreso`, compila con `impresos/latex/compilar.py`). Las guías de estudio usan la clase de `moodle/`.
- Formato por uso: **SVG** para publicaciones e impresos de medida exacta (tarjeta, sobre, gafete); **Typst** (`impresos/typst/biaani.typ`) para documentos con mucho texto (trípticos, hoja membretada, recibos, cotizaciones); **HTML/CSS** solo para la web y Moodle. No hagas los tres si no hace falta.
- Machotes: `machotes/` (catálogo en su README). Papelería SVG: `python herramientas/machotes.py`. Typst: `python impresos/typst/compilar.py`. Fondo con íconos de ciencias: `"fondo": "ciencias"` en `pieza.json` o `herramientas/patron_ciencias.py`.
