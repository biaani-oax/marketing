# Machotes

Plantillas listas para copiar y llenar. Usan la información real del repositorio central
(`biaani/base-conocimiento/`); lo que todavía no existe sale como **[pendiente]** en rojo.
**Nada con [pendiente] rojo se publica ni se imprime.**

## Qué formato usa cada cosa
| Para qué | Formato | Por qué | Se edita en |
|---|---|---|---|
| Publicaciones, estados, Marketplace, portadas | **SVG** (`pieza.json` → `pieza.svg`) | imagen exacta, se exporta a PNG | `pieza.json` en VS Code, o el SVG en Inkscape |
| Tarjeta, sobre, gafete (imprenta) | **SVG** en milímetros | la imprenta pide medidas exactas y rebase | Inkscape |
| Trípticos, hoja membretada, recibos, cotizaciones, reconocimientos | **Typst** (`.typ` → PDF) | mucho texto, tablas y cuentas; los datos se actualizan solos | VS Code con la extensión **Tinymist** |
| Página web y Moodle | HTML/CSS | — | se hará cuando toque la web (`webpage/`) |

## Catálogo
### Redes (`redes/`, SVG desde `pieza.json`)
| Carpeta | Tamaño | Machotes |
|---|---|---|
| `whatsapp-estado/` | 1080 × 1920, modo oscuro | `en-blanco`, `taller-30-enero`, `membresia-apertura` |
| `facebook-publicacion/` | 1080 × 1350 | `en-blanco`, `taller-30-enero`, `membresia-apertura`, `curso-docentes` |
| `marketplace/` | 1080 × 1080 + hueco punteado para la foto | `en-blanco`, `rompecabezas-mdf`, `placa-mascota` |
| `facebook-portada/` | 1640 × 624 | `portada-completa.svg`, `portada-suave.svg` |

Los **estados de Facebook e historias de Instagram** usan el mismo archivo que el estado de WhatsApp (mismo tamaño).
Cada carpeta trae `texto.md` con el copy para pegar (en Marketplace: título, precio, categoría y descripción).

### Impresos (`impresos/`)
| Archivo | Medida | Notas |
|---|---|---|
| `tarjeta/tarjeta-{frente,reverso}-completa.svg` | 9 × 5 cm + 3 mm de rebase | patrón de ciencias a todo color |
| `tarjeta/tarjeta-{frente,reverso}-suave.svg` | igual | patrón semitransparente |
| `sobre/sobre-dl.svg` | 22 × 11 cm | remitente y franja con patrón |
| `gafete/gafete-taller.svg` | 9 × 13 cm | para participantes de taller (los de alumnos y staff ya están en el central: `kit-marca/fisico/credenciales/`) |
| `tripticos/triptico-academia.typ` | carta horizontal, 2 caras | membresía, precios de apertura y regulares, inscripción |
| `tripticos/triptico-cursos.typ` | igual | curso para docentes, regularización en línea, escuelas, próximos cursos |
| `tripticos/triptico-talleres.typ` | igual | próximo taller del quinto sábado (se actualiza solo con el central) |
| `papeleria/hoja-membretada.typ` | carta | escribe la carta dentro del archivo |
| `papeleria/recibo.typ` | 2 por hoja carta | original y copia; llénalo en el archivo o imprímelo en blanco |
| `papeleria/cotizacion.typ` | carta | el total y el descuento se calculan solos |
| `papeleria/constancia.typ` | carta horizontal | reconocimiento de taller o curso |

## Cómo usar un machote
**Publicación:** copia la carpeta a su red con fecha, por ejemplo
`cp -r machotes/redes/facebook-publicacion/en-blanco redes/facebook/publicaciones/2027-01-15-mi-tema`,
edita `pieza.json` y corre `python herramientas/pieza.py redes/facebook/publicaciones/2027-01-15-mi-tema`.

**Typst:** abre la carpeta `marketing/` completa en VS Code (Tinymist muestra la vista previa al lado) o corre
`python impresos/typst/compilar.py`. El PDF queda junto al `.typ` (no se sube a git).

**Papelería SVG:** se regenera con `python herramientas/machotes.py`. Si la retocas en Inkscape, guárdala como
`…-final.svg` para que el script no la sobrescriba. Para imprenta: *Objeto a trayecto* y guarda una copia en PDF.

## Patrón de ciencias y matemáticas
Íconos del kit (matemáticas, física, química, biología, astronomía, geometría) y ecuaciones, sueltos para
moverlos en Inkscape. Versión **completa** (opacidad 1) y **suave** (semitransparente).
- En `pieza.json`: `"fondo": "ciencias"` (y `"fondo_opacidad": 0.13` si quieres otra intensidad).
- Láminas sueltas (carta, cuadro, oscuro) en `marca/patron-ciencias/`; se regeneran con `python herramientas/patron_ciencias.py`.

## Pendientes que hay que llenar en el central
Apellido para la tarjeta y firmas · qué se hace en el taller del 30 de enero, edad y política de cambios ·
cupo, constancia y requisitos del curso para docentes · plataforma de la regularización en línea ·
detalles de "Pinta tu figura", cumpleaños, "Decora tu cuarto" y verano · vigencia de las cotizaciones.
El QR apunta a `https://biaani-oax.github.io/`: funciona cuando se publique esa página (ver `biaani/planes-y-guias/guia-qr.md`).
