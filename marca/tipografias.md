# Tipografías por uso

Basado en `../biaani/planes-y-guias/guia-tipografias.md` (ahí están las razones y las candidatas) y en
`reglas-de-marca.md`. Todas son gratuitas con licencia OFL. Regla: **máximo 2 familias por pieza** sin
contar el logo (3 solo en guías con código o matemáticas).

## La base (no cambia)
| Rol | Fuente | Grosores |
|---|---|---|
| Titulares | **Nunito** | 900 (Black) |
| Subtítulos y botones | **Nunito** | 800 (ExtraBold) |
| Texto | **Nunito** | 600 (SemiBold) |
| Datos: fechas, horarios, precios, "PASO 1", etiquetas | **Space Mono** | 700 / 400 |
| Descriptor del logo | Montserrat 800 | ya viene dentro del logo: no se usa en otro lado |
| Garabatos y ecuaciones decorativas | serif matemática en itálica (STIX Two Text itálica) | 400 itálica |

## Por tipo de pieza
| Pieza | Titular | Texto | Datos | Tamaños de referencia | Notas |
|---|---|---|---|---|---|
| Post de feed 1080×1350 / 1080×1080 | Nunito 900 | Nunito 600 | Space Mono 700 | titular 80–110 px · texto 40–46 px · dato 40–48 px | ≤ 25 palabras en la imagen |
| Historia, estado, portada de reel 1080×1920 | Nunito 900 | Nunito 600 | Space Mono 700 | titular 100–130 px · texto ≥ 46 px | ≤ 12 palabras; se lee en 3 s |
| Reel / TikTok (HyperFrames) | Nunito 900 | Nunito 800 | Space Mono 700 | ya definidos en las escenas | fuentes incluidas en `videos/hyperframes/biblioteca/fuentes/` |
| Carrusel educativo | Nunito 900 | Nunito 600 | Space Mono | igual que post | fórmulas en STIX Two itálica |
| Póster y flyer (carta / A4) | Nunito 900 | Nunito 600 | Space Mono 700 | titular 70–110 pt · texto ≥ 14 pt | se lee a 2 m: titular ≥ 70 pt |
| Tríptico | Nunito 900 | Nunito 600 o **Atkinson Hyperlegible Next** | Space Mono | texto 10–11 pt | Atkinson si hay mucho texto corrido |
| Tarjeta de presentación | Nunito 800 | Nunito 600 | Space Mono 400 | texto ≥ 7 pt | |
| Señalética y carteles de pared | Nunito 900 | Nunito 800 | **D-DIN** o Space Mono para números grandes | | las de emergencia siguen la NOM-003 |
| Cartel de precios (LaTeX) | Nunito Black | Nunito | Space Mono | ver `impresos/latex/` | respaldo: Fira Sans / DejaVu Sans Mono |
| Guías de primaria (moodle) | Nunito 900 | **Atkinson Hyperlegible Next** | Atkinson Hyperlegible Mono | | caligrafía: Playwrite MX Guides |
| Guías de secundaria y bachillerato | Nunito 900 | Nunito o Fira Sans | Space Mono | matemáticas: **Fira Math** | |
| Código en pantalla o guías | — | — | **JetBrains Mono** / Fira Code | | sin ligaduras para principiantes |
| Piezas de ingeniería (planos, etiquetas de proyectos) | Nunito 900 | Nunito 600 | **Osifont** (rotulación ISO) | | nunca para texto largo |
| Notas "a mano", globos de diálogo | — | **Playpen Sans** | — | | uso ocasional |
| Página web | Nunito (variable) | Nunito | Space Mono | | alojadas en `webpage/sitio/fuentes/` |

## Instalar (una vez por computadora)
Nunito, Space Mono y Montserrat son obligatorias para que los SVG y el LaTeX se vean bien. Después, según
lo que hagas: Fira Math (LaTeX), Atkinson Hyperlegible Next (guías y trípticos), Playwrite MX Guides (caligrafía).
- **macOS:** descarga de fonts.google.com, abre cada `.ttf` y pulsa *Instalar*. O con Homebrew:
  `brew install --cask font-nunito font-space-mono font-montserrat` (las demás, desde fonts.google.com o GitHub de cada fuente)
- **Windows:** clic derecho → *Instalar para todos los usuarios* (para que LaTeX las encuentre).
- Reinicia Inkscape después de instalar.

## Por qué no se cambia la fuente de marca todavía
La guía del central lo dice: no se cambia hasta tener 10 piezas publicadas. Probar fuentes es un pozo sin fondo.
