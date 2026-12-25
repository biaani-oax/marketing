# Propuesta de identidad · diciembre 2026

Estado: **aprobada** (2026-12-24): **Iris + Lavanda** ([`tokens-iris-lavanda.css`](tokens-iris-lavanda.css)). Página web = claro, plataforma = intermedio, Moodle = Aurora. Falta pasarla a `biaani/kit-marca`; hasta entonces las piezas siguen con `tokens.css`. Las variantes A/B/C de abajo fueron la ronda 1 y se descartaron.
no uses estos colores en piezas hasta que se elija una variante y se pase al repo central.

Vistas previas (lienzo con las 3 variantes, superficies y redes): https://claude.ai/artifact/UUebkTuSwGVvwE8xRoQ7R5

## Por qué hoy se ve infantil
1. Nunito 900 (redonda y muy gruesa) en todo.
2. Verde lima + naranja brillante + azul eléctrico juntos.
3. Estilo sticker: contorno grueso, rotaciones, garabatos.
4. Los cuatro colores en casi cada pieza.

## Variantes
| | A · Señal | B · Cuaderno | C · Cantera (recomendada) |
|---|---|---|---|
| Idea | tecnológica, nocturna, tipo Discord | editorial, académica | Oaxaca contemporánea |
| Violeta | `#5865F2` (noche `#8C95FF`) | `#4F46D8` (noche `#9C95FF`) | `#5D52E0` (noche `#A39BFF`) |
| Verde | menta `#1F9D74` | pino `#2E6B55` | cantera `#4E7D60` |
| Terroso | ladrillo `#D9603B` | barro `#B5532F` (+ ocre `#D49A3A`) | barro rojo `#BD522C` (+ cempasúchil `#E8A13A`) |
| Tinta / papel | `#14152B` / `#F6F5F1` | `#1C1B29` / `#F2EEE6` | `#1D1A21` / `#F3EDE3` |
| Fuentes | Space Grotesk + Inter | Fraunces + Manrope | Plus Jakarta Sans |
| Logo | misma forma, colores nuevos | **un solo color** (violeta) | misma forma, colores nuevos |
| Atrae | secundaria/prepa, TikTok | papás, exámenes, escuelas | ambos |

Space Mono se queda para datos en las tres. Tokens: [`tokens-variantes.css`](tokens-variantes.css).

## Superficies
- **Página web**: papel claro, violeta como acento, terroso para el botón de acción.
- **Plataforma** (clases en línea): barra lateral violeta, verde para progreso.
- **Moodle**: fondo tinta (noche) con violeta brillante.

## Nueva regla de color propuesta
Un color dominante por pieza (violeta, tinta o papel) y **un** acento. El estilo sticker se queda solo
para piezas de talleres infantiles.

## Contraste (WCAG, revisado)
- A: `#5865F2` con texto blanco 4.6:1; como texto sobre papel no alcanza 4.5 → `--violeta-texto #4752C4`.
  Verde y ladrillo llevan texto tinta.
- B y C: violeta, verde y terroso aguantan texto blanco (≥ 4.5:1). Ocre y cempasúchil nunca como texto sobre papel.
