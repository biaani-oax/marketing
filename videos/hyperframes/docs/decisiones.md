# Decisiones y notas de la producción de video

Resumen de lo decidido al armar este flujo (noviembre–diciembre 2026), para no repetirlo en otros chats.

## Por qué un repositorio aparte (`marketing`)
- `biaani-oax/biaani` es el **central**: marca, íconos, datos de la academia. Se cambia con cuidado.
- `marketing` es donde se **produce** publicidad y se puede experimentar sin riesgo.
- `marketing` incluye el central como **submódulo** (`biaani/`) en una versión fija, solo para leer.
  `npm run preparar` bloquea el push dentro de `biaani/`. Para traer cambios del central: `npm run marca`.

## Por qué cada video copia la marca a `kit/`
HyperFrames no acepta archivos fuera de la carpeta del proyecto (rutas `../` fallan en el render).
`scripts/hf.mjs` copia en cada armado: `tokens.css` (sin las fuentes del sistema que el render no
tiene), fuentes, GSAP, imágenes, audio y un `marca.js` con los 110 íconos en modo oscuro, el logo y los
datos de contacto leídos del central.

## Por qué `video.json` y no editar el HTML
- HyperFrames permite escenas reutilizables (sub-composiciones) con variables, pero cada montaje
  necesita su propio id. Por eso el script copia la escena una vez por montaje (`compositions/<id>.html`).
- Así los textos de un video quedan en **un solo archivo legible** y la animación en la biblioteca.
- El Studio sirve para ver; lo que se edita a mano ahí se pierde al rearmar.

## Fuentes
Nunito (600/800/900), Space Mono (400/700), Montserrat 800 (descriptor del logo) y STIX Two Text
itálica (garabatos matemáticos). Todas OFL, en `biblioteca/fuentes/`. HyperFrames marca error si una
fuente no tiene `@font-face`; por eso `fuentes.css` se carga después de `tokens.css` y redefine las
variables `--fuente-*` solo con estas.

## Voz (pendiente: la persona lo investiga por su cuenta)
- La voz del primer demo pronunciaba mal: "Biaani" como bi-a-**a**-ni y "Oaxaca" como oa-**ks**-aca.
- Se probaron voces mexicanas de Piper (`es_MX-claude-high`, `es_MX-ald-medium`): pronuncian bien
  con la escritura fonética, pero no sonaron naturales.
- **Funciona con cualquier motor:** escribir el guion de voz como suena:

| texto en pantalla | guion de voz |
|---|---|
| Biaani | Biáni |
| Oaxaca | Oajáca |
| WhatsApp | guatsáp |
| STEAM | estim |
| Maker Space | méiker espéis |

- Cuando haya modelo: genera el audio en tu máquina (las RTX sirven para esto), guárdalo en
  `proyectos/<video>/assets/voz.wav` y agrégalo a la lista `audio` de `video.json`.

## Máquinas
- El render es un Chrome que graba cuadros + FFmpeg. No necesita GPU: en un servidor sin GPU, 15 s
  tardaron unos 40 s. La MacBook M2 alcanza.
- `--gpu` en `npm run render` usa codificación por hardware si está disponible.
- Las RTX 3060/4060 sirven para IA local (TTS, Whisper, ComfyUI). La RX 7600, con menos soporte.

## Versión de HyperFrames
Fija en `scripts/hf.mjs` (`HF_VERSION = "0.9.107"`) para que un video se re-renderice igual meses después.
Para actualizar: cambia ese número, corre `npm run check` en un par de proyectos y revisa con `npm run fotos`.

## Historial
- La primera plantilla se hizo en la rama `claude/videos-hyperframes` de `biaani-oax/biaani`
  (no unida a la principal). Este repositorio la reemplaza; esa rama se puede borrar.
