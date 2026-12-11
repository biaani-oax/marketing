# Contenido · de dónde sale cada cosa

Este repositorio no guarda datos propios: los **lee** de los submódulos. Esta tabla dice dónde buscar
antes de escribir una pieza. Si un dato no está, se agrega en su repositorio, no aquí.

## La academia (`../biaani/base-conocimiento/`)
| Archivo | Para qué pieza | Datos que trae |
|---|---|---|
| [`01_info_general.md`](../biaani/base-conocimiento/01_info_general.md) | Promo de membresía, clase muestra, contacto en todas | membresías y precios, clase muestra, inscripción y kit, horarios, dirección, WhatsApp, redes, formas de pago, misión y valores |
| [`02_talleres_mes.md`](../biaani/base-conocimiento/02_talleres_mes.md) | Eventos (pilar 2) | taller del mes con fecha, hora, costo, cupo; vacaciones y regreso a clases |
| [`03_catalogo_productos.md`](../biaani/base-conocimiento/03_catalogo_productos.md) | "Lo que no sabías" (pilar 3), catálogo de WhatsApp, Marketplace | productos del Maker Space con precios, pedido mínimo, fechas límite de temporada |
| [`04_eventos_especiales.md`](../biaani/base-conocimiento/04_eventos_especiales.md) | Eventos, cursos para adultos y docentes, escuelas | astronomía, videojuegos, cursos, renta de espacio, alianzas, grupos escolares |
| `05_alumnos_inscritos.md` | **No es publicidad** | guía para inscritos (solo el bot de inscritos) |

Para ver qué datos están pendientes: `grep -n COMPLETAR biaani/base-conocimiento/*.md`.
Para ver los datos que entienden las piezas: `python herramientas/datos.py`.

## Catálogo de productos y servicios
- Datos y precios: `03_catalogo_productos.md` (fuente de verdad).
- Tarjetas y páginas SVG ya hechas: `../biaani/kit-marca/catalogo/digital/` (1080×1350) y `impreso/`.
- Generador: `../biaani/kit-marca/scripts/catalogo.py` lee `../biaani/kit-marca/datos/catalogo.csv`.
  ⚠ El CSV todavía tiene precios `[ PENDIENTE ]` aunque `03` ya los tiene: hay que actualizarlo en el central.

## Talleres, cursos y eventos
- Del mes: `02_talleres_mes.md`. Próximos y recurrentes: `04_eventos_especiales.md` → *Calendario próximo*.
- Obligatorio en toda pieza de evento: **qué, fecha, hora, lugar, costo y cupo** (reglas de marca, pilar 2).

## Guías de estudio y temas educativos (`../moodle/`)
Fuente del pilar **Educativo** (40 % del contenido): un concepto por pieza, con dinámica o reto.
| Qué | Dónde |
|---|---|
| Mapa de matemáticas (10 áreas, base y avanzado) | [`moodle/materias/matematicas/docs/fase-1-mapa-completo.md`](../moodle/materias/matematicas/docs/fase-1-mapa-completo.md) |
| Ruta puente (14 módulos: fracciones, signos, proporcionalidad, despeje) | [`moodle/materias/matematicas/docs/fase-1-ruta-puente.md`](../moodle/materias/matematicas/docs/fase-1-ruta-puente.md) |
| Guías, ejercicios y exámenes (LaTeX) | `moodle/materias/matematicas/{guias,ejercicios,examenes}/` |
| Física y programación (por diseñar) | `moodle/prompts/prompt-fisica.md` · `prompt-programacion.md` |
| Guía de ejemplo con la marca (suma de fracciones) | `../biaani/kit-marca/latex/ejemplo-suma-fracciones.tex` |

Idea de uso: cada módulo de la ruta puente puede dar un carrusel ("3 errores al sumar fracciones") y un reel
de 15 s, que cierran con "esto lo vemos los sábados en Biaani". Ver [`calendario-editorial.md`](calendario-editorial.md).

## Planes y voz (`../biaani/planes-y-guias/`)
- `plan-publicidad.md`: fases, ritmo semanal y mezcla mensual de pilares.
- `plan-comunicacion.md`: posicionamiento, audiencias, eslogan, tono de voz, embudo y calendario de temporadas.
  ⚠ Es un borrador del 27 nov: dice "sábado suelto de $300", pero `01_info_general.md` (26 nov, decisiones de negocio) dice que **no hay sábados sueltos** y existe la **clase muestra**. Manda `01`.
- Frases, CTA y hashtags listos para usar: [`copys.md`](copys.md).

## Otros repositorios de Biaani que podrían sumarse
| Repo | Qué es | Estado |
|---|---|---|
| `biaani-oax/whatsapp-chatbot` | chatbot que usa `biaani/` como base de conocimiento | no es publicidad; no se enlazó |
| `biaani-oax/text-audio` | (vacío) | candidato para la voz de los reels cuando tenga contenido |
| `biaani-oax/text-to-svg` | LLM local para generar SVG desde texto (solo README) | candidato para `herramientas/` cuando tenga código |
| `biaani-oax/text-to-image` | generación de imágenes | genera pixeles: fuera de este repositorio por la regla de solo vector |
