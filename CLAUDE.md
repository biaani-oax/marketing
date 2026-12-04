# Biaani · marketing · instrucciones para Claude Code

- `biaani/`, `moodle/` y `webpage/` son **submódulos de solo lectura**. No edites ni hagas commit dentro de ellos; si falta algo, dilo y propón el cambio en su repositorio.
- Reglas de marca: `biaani/planes-y-guias/reglas-de-marca.md`. Tipografía por uso: `marca/tipografias.md`. Formatos: `marca/formatos.md`.
- Datos de la academia: `biaani/base-conocimiento/`. **Nunca inventes precios, fechas ni teléfonos.** En `pieza.json` usa `{{whatsapp}}`, `{{completa.primaria}}`, `{{precio:<concepto de una tabla>}}` (ver `herramientas/datos.py`); en LaTeX, `\dato{...}`. Si falta: `[ PENDIENTE: … ]`.
- Guías de estudio y temas educativos: `moodle/materias/`. Úsalas como fuente del pilar Educativo; no las copies.
- **Nada de imágenes de pixeles en git** (PNG, JPG…): solo SVG, HTML, LaTeX, Python y Markdown. Los PNG/PDF/MP4 los exporta la persona en su computadora.
- Piezas gráficas: carpeta `AAAA-MM-DD-tema/` con `pieza.json` → `python herramientas/pieza.py <carpeta>` → `pieza.svg` + `texto.md`. Antes de terminar: `python herramientas/revisar.py` debe decir "Todo en orden".
- Íconos: busca en `biaani/kit-marca/iconos/index.json` (se nombran `categoria/nombre`). No dibujes uno que ya exista.
- Videos: `videos/hyperframes/` (lee su README.md y CLAUDE.md). No generes MP4: los renderiza la persona en su computadora.
- LaTeX de impresos: `impresos/latex/` (clase `biaani-impreso`, compila con `impresos/latex/compilar.py`). Las guías de estudio usan la clase de `moodle/`.
