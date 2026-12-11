# Redes sociales

Una carpeta por red. Cada pieza va en `<red>/<tipo>/AAAA-MM-DD-tema/` con `pieza.json` → `pieza.svg` + `texto.md`
(ver `../herramientas/README.md`). Si una pieza se publica en varias redes, vive en la carpeta de la red
donde se publica **primero** y su `texto.md` dice en cuáles más va. Videos: `../videos/hyperframes/`.

| Red | Para quién | Rol (plan de comunicación) | Ritmo mínimo | Cuenta |
|---|---|---|---|---|
| [Instagram](instagram/) | alumnos 10–17 y familias jóvenes | lo visual: feed, carruseles educativos, reels | 2 posts + 1 reel por semana | `@biaaniacademia` |
| [Facebook](facebook/) | mamás y papás, adultos, escuelas | confianza, eventos, testimonios | 3 publicaciones por semana | "Biaani Academia STEAM y Maker Space" |
| [TikTok](tiktok/) | alumnos | el "wow" de las máquinas | 1 video por semana | ⚠ "No disponible por ahora" en `01_info_general.md` |
| [WhatsApp](whatsapp/) | quien ya preguntó | donde se cierra la venta: estados, catálogo, respuestas | estados cada sábado | WhatsApp Business |
| [Google Maps](google-maps/) | quien busca "academia Oaxaca" | que te encuentren; reseñas | fotos 1 vez al mes | ⚠ por crear (plan de comunicación §8) |

Las cuentas salen de `biaani/base-conocimiento/01_info_general.md`; en las piezas se escriben `{{instagram}}`, `{{facebook}}`, `{{whatsapp}}`.

## Antes de publicar
1. `python herramientas/revisar.py` → "Todo en orden".
2. Exporta el PNG en tu computadora (`inkscape pieza.svg --export-type=png --export-width=1080`).
3. Copia el texto y los hashtags de `texto.md`. Usa el texto alternativo si la red lo permite.
4. Niños siempre de espaldas, sin rostro. Fotos de alumnos solo con autorización por escrito.
