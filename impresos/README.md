# Impresos (papelería)

Lo que ya existe en el kit del central **no se duplica**: se enlaza. Lo nuevo de publicidad va aquí.

| Carpeta | Qué va | Ya hecho en el central |
|---|---|---|
| `posters/` | carteles carta de campaña (`pieza.json`, formato `poster`) | — |
| `flyers/` | flyers de campaña | `../biaani/kit-marca/flyers/flyer-membresia-biaani-v3.svg` |
| `tripticos/` | trípticos de campaña (escuelas, verano…) | `../biaani/kit-marca/fisico/triptico/` (`scripts/triptico.py`) |
| `papeleria/` | tarjeta de lealtad, tarjeta de regalo, diplomas, etiquetas "Hecho en Biaani" | tarjeta `fisico/tarjeta/`, hoja membretada `fisico/word/`, credenciales `fisico/credenciales/`, libretas `fisico/libretas/`, señalética `fisico/senaletica/` |
| `latex/` | impresos con tablas y datos (carteles de precios, listas) | clase de guías: `../moodle/materias/_comun/latex/` |

Ejemplos listos:
- [`posters/2027-01-clase-muestra/`](posters/2027-01-clase-muestra/): póster carta de la clase muestra (SVG).
- [`latex/cartel-precios-entrada.tex`](latex/cartel-precios-entrada.tex): cartel de horarios y precios para la entrada.

Ideas pendientes del plan de comunicación §12 (B y C): tarjeta de lealtad con sellos, stickers del isotipo,
diploma por proyecto, etiqueta "Hecho en Biaani", tarjeta de bienvenida, cartel QR de reseñas, tarjeta de regalo,
calendario mensual imprimible, lona de fachada.

## Imprimir
1. Instala las fuentes (`../marca/tipografias.md`).
2. En Inkscape: *Edición › Seleccionar todo en todas las capas › Trayecto › Objeto a trayecto* y guarda una **copia** en PDF.
3. Imprime una prueba a tamaño real. Nada con `[ PENDIENTE ]` sale a imprenta.
