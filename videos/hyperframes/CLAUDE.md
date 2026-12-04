# Videos HyperFrames · instrucciones para Claude Code

Lee `README.md` (esta carpeta) antes de tocar nada. Reglas de marca: `../../biaani/planes-y-guias/reglas-de-marca.md`.

## Reglas de trabajo
- **No renderices MP4** (`npm run render`): los genera la persona en su Mac. Para verificar usa `npm run check -- <slug>` y, si hace falta ver, `npm run fotos -- <slug> <segundos>`.
- **No modifiques `../../biaani/`** (submódulo del repositorio central, solo lectura). Si falta algo en la marca o en los datos, dilo y propón el cambio para hacerlo en `biaani-oax/biaani`.
- **Nunca inventes precios, fechas ni teléfonos.** Léelos de `../../biaani/base-conocimiento/` (WhatsApp: escribe `{{whatsapp}}`). Si falta un dato: `[ PENDIENTE: … ]`.
- Lo editable de un video es `proyectos/<slug>/video.json`, `guion.md`, `assets/` y `escenas-propias/`. No edites `index.html`, `compositions/` ni `kit/` de un proyecto: los genera `scripts/hf.mjs`.
- Antes de dibujar, busca íconos en `../../biaani/kit-marca/iconos/index.json`. En video.json se nombran `categoria/nombre` (modo oscuro).
- Imágenes: SVG sin texto; el texto va en la escena.

## Escenas (`biblioteca/escenas/*.html`)
Formato de sub-composición de HyperFrames:
- Todo dentro de `<template>`. `__ID__` se reemplaza por el `id` del video.json (host, raíz de la escena y clave del timeline deben ser iguales).
- Variables declaradas en `data-composition-variables` de la raíz; se leen con `window.__hyperframes.getVariables()`. `duracion` la inyecta el script.
- Ids de elementos con prefijo `__ID__-`. Usa `fromTo` (no `from`). Timeline `{ paused: true }` en `window.__timelines["__ID__"]`.
- Íconos y logo: `window.BIAANI.icono("categoria/nombre")`, `window.BIAANI.logo.oscuro`; texto con `*acento*`: `window.BIAANI.texto(el, valor)`.
- Zona segura: padding `260px 210px 440px 120px` en 1080×1920.
- Al crear o cambiar una escena: pruébala en un proyecto con `npm run check -- <slug>` hasta "Check passed" y revisa cuadros con `npm run fotos`.
