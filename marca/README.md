# Marca · atajos

La marca vive en el repositorio central (`../biaani/kit-marca/`). Aquí solo hay atajos y dos guías
pensadas para producir publicidad: [tipografías por uso](tipografias.md) y [formatos y zonas seguras](formatos.md).

| Necesito | Archivo (dentro de `../biaani/`) |
|---|---|
| reglas completas (contraste, estilo, pilares) | `planes-y-guias/reglas-de-marca.md` |
| colores y fuentes como variables (CSS, SVG, HTML) | `kit-marca/marca/tokens.css` ← **única fuente de colores** |
| hoja de paleta con contrastes | `kit-marca/paleta/hoja-paleta-biaani.svg` |
| logo claro, oscuro, sin descriptor, isotipo, avatar | `kit-marca/logo/` |
| logo e íconos en PDF para LaTeX | `kit-marca/latex/marca/` · `kit-marca/latex/iconos/` |
| 110 íconos (claro / oscuro) | `kit-marca/iconos/svg/` · `kit-marca/iconos/svg-oscuro/` |
| buscar un ícono por palabra | `kit-marca/iconos/index.json` o `cd biaani/kit-marca && python scripts/iconos.py buscar cohete` |
| íconos para HTML / HyperFrames | `kit-marca/iconos/sprite.svg` · `kit-marca/iconos/iconos.js` |
| patrón de fondo | `kit-marca/patrones/patron-biaani.svg` (`python scripts/patron.py <semilla>`) |
| fuentes web (woff2, OFL) | `../videos/hyperframes/biblioteca/fuentes/` y `../webpage/sitio/fuentes/` |

## Paleta en una línea
carbón `#20201E` · hueso `#F4EBDC` · azul `#4B49E8` · verde `#8AB801` · naranja `#F16A3A`
(modo oscuro: azul `#8393FF`, verde `#C7F000`, naranja `#FF7F53`). Texto sobre hueso: carbón o azul.
Sobre naranja o verde: carbón. Sobre azul: hueso. Nunca distingas dos cosas solo por verde contra naranja.
