# Formatos y zonas seguras

Los que ya genera `herramientas/pieza.py` están marcados con ✓ (nombre del formato en `pieza.json`).
Las redes cambian sus medidas seguido: antes de una campaña grande revisa una guía actualizada
(por ejemplo [Buffer](https://buffer.com/resources/social-media-image-sizes/) o
[Hootsuite](https://blog.hootsuite.com/social-media-image-sizes-guide/)).

## Digital
| Uso | Tamaño (px) | Modo | `formato` | Zona segura |
|---|---|---|---|---|
| Post de feed Instagram / Facebook | 1080 × 1350 (4:5) | claro | ✓ `post` | 80 px en las orillas. La cuadrícula del perfil de Instagram recorta a 3:4: deja el titular lejos de arriba y abajo |
| Post cuadrado | 1080 × 1080 | claro | ✓ `cuadrado` | 70–80 px |
| Historia IG/FB, estado de WhatsApp, portada de reel | 1080 × 1920 (9:16) | oscuro | ✓ `historia` | 250 px arriba, 300 px abajo, 140 px a la derecha (botones de TikTok/Reels) |
| Reel / TikTok (video) | 1080 × 1920 | oscuro | `videos/hyperframes/` | igual que historia; titular visible en el primer cuadro |
| Portada de evento de Facebook | 1920 × 1005 | claro | — | texto al centro; el borde se recorta en el celular |
| Portada de página de Facebook | 1640 × 624 aprox. | claro | `machotes/redes/facebook-portada/` | el celular recorta los lados: lo importante al centro |
| Foto de perfil (todas) | 1080 × 1080 | — | `biaani/kit-marca/logo/biaani-avatar.svg` | círculo |
| Publicación de Google (Perfil de negocio) | 1200 × 900 (4:3) | claro | — | Google recorta al centro |
| Marketplace de Facebook | 1080 × 1080 | claro | ✓ `cuadrado` + `foto` | machotes en `machotes/redes/marketplace/` |
| Tarjetas del catálogo de WhatsApp | 1080 × 1350 | claro | `biaani/kit-marca/catalogo/digital/` | |

## Papel (96 px por pulgada en los SVG)
| Uso | Tamaño | viewBox | `formato` | Generador |
|---|---|---|---|---|
| Póster / cartel | carta 21.59 × 27.94 cm | 816 × 1056 | ✓ `poster` | `herramientas/pieza.py` |
| Cartel con tabla de precios | carta | — | LaTeX | `impresos/latex/` |
| Flyer | A4 (794 × 1123) o carta | | | `biaani/kit-marca/flyers/` |
| Tríptico | carta horizontal, 3 paneles | Typst | | `machotes/impresos/tripticos/*.typ` (el general del central: `biaani/kit-marca/scripts/triptico.py`) |
| Tarjeta de presentación | 9 × 5 cm + 3 mm de rebase | 96 × 56 mm | | `herramientas/machotes.py` → `machotes/impresos/tarjeta/` |
| Sobre DL / gafete de taller | 22 × 11 cm / 9 × 13 cm | mm | | `herramientas/machotes.py` |
| Hoja membretada, recibo, cotización, reconocimiento | carta | Typst | | `machotes/impresos/papeleria/*.typ` |
| Guía de estudio | media carta | | LaTeX | `moodle/materias/_comun/latex/` |
| Credencial PVC | CR80 | | | `biaani/kit-marca/scripts/credencial.py` |

## Exportar (en tu computadora, no se sube)
```bash
inkscape pieza.svg --export-type=png --export-width=1080      # redes
inkscape pieza.svg --export-type=pdf --export-text-to-path    # imprenta: textos a trayectos
```
Para imprenta: guarda una **copia** en PDF con *Objeto a trayecto* y pide prueba a tamaño real.
