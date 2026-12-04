# Impresos en LaTeX

Para piezas con tablas y muchos datos (precios, horarios, listas), donde LaTeX acomoda mejor que un SVG.

```
biaani-impreso.cls          clase carta: colores, Nunito / Space Mono, encabezado con logo, cajas, CTA
cartel-precios-entrada.tex  cartel de horarios y precios para la entrada
compilar.py                 genera datos-central.tex y compila con XeLaTeX
```

```bash
python impresos/latex/compilar.py impresos/latex/cartel-precios-entrada.tex
```
Necesitas TeX Live o MiKTeX con `latexmk` y las fuentes Nunito y Space Mono (si faltan, usa Fira Sans y DejaVu Sans Mono).
El PDF queda junto al `.tex` y no se sube.

## Datos sin copiar
Los precios **no** se escriben en el `.tex`: `\dato{completa.primaria}` los trae del central al compilar
(`compilar.py` corre `herramientas/datos.py --latex`). Las claves son las mismas que en `pieza.json`:
`python herramientas/datos.py` las lista.

## Comandos de la clase
| Comando | Para qué |
|---|---|
| `\encabezado{Titular}{segunda línea en azul}` | logo + titular |
| `\etiqueta{texto}` | píldora verde con Space Mono |
| `\begin{caja}[color]{Título} … \end{caja}` | caja tipo sticker (colores: `white`, `verdetinte`, `azultinte`, `naranjatinte`) |
| `\cta{Escríbenos por WhatsApp}{\dato{whatsapp}}` | bloque naranja con texto carbón |
| `\icono{birrete}[9mm]` | cualquier ícono de `biaani/kit-marca/latex/iconos/` |
| `\datos{…}` | texto en Space Mono |

Las **guías de estudio** no van aquí: usan `biaani-guia.cls` de `../../moodle/materias/_comun/latex/`.
