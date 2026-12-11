# Biaani · marketing

Aquí se **produce** la publicidad de Biaani: redes sociales, videos, carteles, trípticos y papelería.
Todo es **vector o texto** (SVG, Typst, HTML, LaTeX, Python, Markdown). Las imágenes de pixeles (PNG, JPG) y los
MP4 se generan en tu computadora y **no se suben**.

Los datos y la marca **no se copian aquí**: viven en sus repositorios y se enlazan como submódulos.

```
marketing/
├── biaani/      ← SUBMÓDULO biaani-oax/biaani: datos de la academia, marca, íconos, kit físico (solo lectura)
├── moodle/      ← SUBMÓDULO biaani-oax/moodle: materias y guías de estudio en LaTeX (solo lectura)
├── webpage/     ← SUBMÓDULO biaani-oax/webpage: página web de Biaani (solo lectura)
│
├── machotes/    ← PLANTILLAS listas: estados, publicaciones, Marketplace, portada, tarjeta, trípticos, papelería
├── marca/       ← atajos a la marca + tipografías por uso + formatos + patrón de ciencias
├── contenido/   ← dónde está cada dato, calendario editorial, frases, CTA y hashtags
├── redes/       ← una carpeta por red: instagram, facebook, tiktok, whatsapp, google-maps
├── impresos/    ← papelería: posters, flyers, trípticos, Typst (documentos) y LaTeX (carteles con precios)
├── videos/      ← reels y videos con HyperFrames (HTML → MP4 en tu Mac)
├── web/         ← atajos a la página web y a la página de enlaces
└── herramientas/← Python: genera piezas SVG desde los datos del central y revisa antes de publicar
```

## ¿Dónde está…?

| Busco… | Está en |
|---|---|
| precios, horarios, WhatsApp, dirección | `biaani/base-conocimiento/01_info_general.md` |
| talleres del mes | `biaani/base-conocimiento/02_talleres_mes.md` |
| catálogo de productos del Maker Space | `biaani/base-conocimiento/03_catalogo_productos.md` · tarjetas SVG: `biaani/kit-marca/catalogo/` |
| eventos, cursos, renta, alianzas | `biaani/base-conocimiento/04_eventos_especiales.md` |
| guías de estudio y materias | `moodle/materias/` (matemáticas) · `moodle/prompts/` (física, programación) |
| reglas de marca (colores, contraste, estilo) | `biaani/planes-y-guias/reglas-de-marca.md` |
| logo, íconos (110), patrón | `biaani/kit-marca/logo/` · `biaani/kit-marca/iconos/` · `biaani/kit-marca/patrones/` |
| plan de publicidad y de comunicación | `biaani/planes-y-guias/plan-publicidad.md` · `plan-comunicacion.md` |
| machotes para empezar (redes, tarjeta, trípticos, recibos…) | [`machotes/README.md`](machotes/README.md) |
| qué fuente uso para cada cosa | [`marca/tipografias.md`](marca/tipografias.md) |
| tamaños de cada red y de cada papel | [`marca/formatos.md`](marca/formatos.md) |
| qué publico esta semana | [`contenido/calendario-editorial.md`](contenido/calendario-editorial.md) |

Mapa completo con todos los enlaces: [`contenido/README.md`](contenido/README.md).

## Empezar en una computadora nueva
```bash
git clone --recurse-submodules https://github.com/biaani-oax/marketing.git
```
Si ya lo tenías clonado sin submódulos:
```bash
git submodule update --init --recursive
```
Para videos: `cd videos/hyperframes && npm run preparar` (ver `videos/hyperframes/README.md`).

## Hacer una pieza (post, historia, póster)
1. Copia una carpeta de ejemplo, por ejemplo `redes/instagram/publicaciones/2026-12-membresia/`, con la fecha y tema nuevos.
2. Edita su `pieza.json`: textos, íconos y datos como `{{whatsapp}}` o `{{completa.primaria}}` (se rellenan solos desde el central).
3. Genera el SVG y el copy:
   ```bash
   python herramientas/pieza.py redes/instagram/publicaciones/2027-01-mi-post
   ```
4. Revisa: `python herramientas/revisar.py` (precios que no existen en el central, datos pendientes, imágenes de pixeles).
5. Ajusta en Inkscape si quieres y exporta PNG **en tu computadora**: `inkscape pieza.svg --export-type=png --export-width=1080`.
6. Publica con el texto de `texto.md`.

Detalle: [`herramientas/README.md`](herramientas/README.md).

## Actualizar los submódulos
Cuando cambies algo en el central (un precio, un taller), tráelo aquí:
```bash
git submodule update --remote biaani
python herramientas/pieza.py --todas
git add biaani redes impresos && git commit -m "Actualiza datos del central"
```
Lo mismo con `moodle` y `webpage`. Para agregar otro repositorio después:
```bash
git submodule add ../nombre-del-repo.git nombre-del-repo
```
(La ruta `../` funciona porque todos están en `github.com/biaani-oax`.) Agrégalo a la tabla de arriba y a `CLAUDE.md`.

## Reglas generales
- **Nunca** se inventan precios, fechas ni teléfonos: se leen del central. Si falta un dato, queda `[pendiente: …]` en rojo y la pieza no se publica.
- Los submódulos son **solo lectura**: los cambios se hacen en su propio repositorio.
- Cada pieza vive en su carpeta `AAAA-MM-DD-tema/` (o `AAAA-MM-tema/`) dentro de la red o el impreso donde se publica primero.
