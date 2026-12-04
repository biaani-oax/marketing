# Videos Biaani con HyperFrames

Reels y videos cortos de Biaani hechos con [HyperFrames](https://hyperframes.heygen.com):
cada video es una página web animada que HyperFrames graba como MP4 **en tu computadora**.

**La idea en una línea:** Claude hace lo creativo una vez (guion, escenas nuevas,
ilustraciones). Después tú cambias textos y dibujos y generas el video tú mismo, sin gastar tokens.

---

## 1. Cómo está organizado

```
marketing/
├── biaani/                     ← SUBMÓDULO: tu repositorio central (marca, íconos, datos). Solo se lee.
└── videos/hyperframes/         ← AQUÍ trabajas
    ├── package.json            ← todos los comandos (npm run …)
    ├── scripts/
    │   ├── hf.mjs              ← arma, previsualiza, revisa y renderiza
    │   └── preparar.mjs        ← prepara una computadora nueva
    ├── biblioteca/             ← piezas REUTILIZABLES por todos los videos
    │   ├── escenas/            ← escenas animadas: fondo, gancho, tarjeta, producto, cierre-whatsapp
    │   ├── imagenes/           ← tus SVG/PNG sin texto (de Inkscape), para cualquier video
    │   ├── audio/              ← música y efectos con licencia
    │   ├── fuentes/ + fuentes.css   ← Nunito, Space Mono, Montserrat, STIX (OFL)
    │   └── vendor/gsap.min.js  ← librería de animación
    ├── tipos/                  ← RECETAS: qué escenas lleva cada tipo de video
    │   ├── promo.json          ←   gancho + 2 tarjetas + cierre (15 s)
    │   └── producto.json       ←   gancho + producto + cierre (12 s)
    ├── proyectos/              ← cada VIDEO REAL, una carpeta por video
    │   └── 2026-12-que-hacemos-los-sabados/
    │       ├── video.json      ←   ★ lo que editas: escenas, textos, duraciones, audio
    │       ├── guion.md        ←   el guion en palabras
    │       ├── assets/         ←   imágenes o audio solo de este video
    │       └── escenas-propias/←   (opcional) escenas hechas solo para este video
    └── docs/decisiones.md      ← por qué está hecho así (voz, máquinas, límites de HyperFrames)
```

Las tres piezas, de lo general a lo particular:

| Pieza | Qué es | Ejemplo | Se reutiliza en |
|---|---|---|---|
| **escena** (`biblioteca/escenas/`) | una animación con huecos para texto | `tarjeta`: bloque de color + título + texto + 2 íconos | todos los videos |
| **tipo** (`tipos/`) | una receta: qué escenas, en qué orden, cuánto dura cada una | `promo` = gancho → tarjeta → tarjeta → cierre | cada video nuevo de ese tipo |
| **proyecto** (`proyectos/`) | un video concreto con sus textos | "¿Qué hacemos los sábados?" | — |

### Lo que se sube a git y lo que no
En cada proyecto **solo se guardan** `video.json`, `guion.md`, `assets/` y `escenas-propias/`.
El script **genera** `index.html`, `compositions/`, `kit/` y `renders/` cada vez que corres un comando,
y no se suben (están en `.gitignore`). **Los MP4 nunca se suben: viven en tu Mac.**

### El repositorio central (`biaani/`)
Es un submódulo: una copia de `biaani-oax/biaani` en una versión fija. Los videos leen de ahí:
- colores: `biaani/kit-marca/marca/tokens.css`
- íconos modo oscuro: `biaani/kit-marca/iconos/svg-oscuro/<categoria>/<nombre>.svg` (110)
- logo: `biaani/kit-marca/logo/`
- WhatsApp, Instagram y dirección: `biaani/base-conocimiento/01_info_general.md` (escribe `{{whatsapp}}` en un texto y se rellena solo)

Desde aquí **no se puede modificar el central**: `npm run preparar` bloquea el push dentro de `biaani/`.
Si cambias algo en el central (por ejemplo, un color), lo traes con `npm run marca` y haces commit.

---

## 2. Preparar tu MacBook (una sola vez)

```bash
brew install node ffmpeg
```
```bash
git clone --recurse-submodules https://github.com/biaani-oax/marketing.git
```
```bash
cd marketing/videos/hyperframes
```
```bash
npm run preparar
```
`preparar` revisa Node.js y FFmpeg, descarga `biaani/`, bloquea el push al central y corre
`hyperframes doctor`. La primera vez, HyperFrames descarga su Chrome para grabar (unos minutos).

Prueba que todo funciona:
```bash
npm run dev -- 2026-12-que-hacemos-los-sabados
```
Se abre el **Studio** de HyperFrames en el navegador con el reel de ejemplo.

---

## 3. Los comandos

Todos se corren desde `marketing/videos/hyperframes/`. El `--` separa el comando de lo que le pasas.

| Comando | Qué hace |
|---|---|
| `npm run lista` | lista tipos y proyectos |
| `npm run escenas` | lista las escenas y **qué textos acepta cada una** |
| `npm run nuevo -- promo 2027-01-taller-enero` | crea un proyecto desde un tipo |
| `npm run dev -- 2027-01-taller-enero` | arma y abre el Studio (vista previa en vivo) |
| `npm run check -- 2027-01-taller-enero` | arma y revisa: contraste, zona segura de TikTok/Reels, fuentes, textos tapados |
| `npm run fotos -- 2027-01-taller-enero 1,5,9` | guarda cuadros PNG en esos segundos (para revisar rápido o mandar a aprobar) |
| `npm run render -- 2027-01-taller-enero` | **genera el MP4** en `proyectos/2027-01-taller-enero/renders/` |
| `npm run render -- 2027-01-taller-enero --gpu` | igual, con aceleración por hardware para codificar |
| `npm run armar -- 2027-01-taller-enero` | solo regenera los archivos (lo hacen solos dev, check, fotos y render) |
| `npm run marca` | actualiza `biaani/` a la última versión del central |

---

## 4. Flujo para un video nuevo (ejemplo completo)

Ejemplo: un reel para el taller de enero.

### Paso 1 · Guion e idea (Claude, opcional)
En Claude Code, abierto en la carpeta `marketing/`:
> *"Lee videos/hyperframes/README.md. Quiero un reel tipo promo del taller de enero.
> Saca los datos de biaani/base-conocimiento/02_talleres_mes.md. Crea el proyecto
> 2027-01-taller-enero con npm run nuevo, escribe guion.md y llena video.json.
> No renderices."*

Claude crea `proyectos/2027-01-taller-enero/` con `guion.md` y `video.json` llenos. Aquí acaba el
gasto de tokens. Si prefieres hacerlo sin Claude:
```bash
npm run nuevo -- promo 2027-01-taller-enero
```
y llenas tú `video.json`.

### Paso 2 · Revisar y ajustar textos (tú, en `video.json`)
Abre `proyectos/2027-01-taller-enero/video.json`. Cada escena se ve así:
```json
{ "id": "punto-1", "escena": "tarjeta", "duracion": 4,
  "valores": { "paso": "ENERO", "titulo": "Robótica con *Arduino*", "texto": "Tres sábados para armar tu primer robot.",
               "color": "azul", "icono1": "tecnologia/arduino", "icono2": "ilustraciones/robot", "entrada": "izquierda" } }
```
- `*palabra*` entre asteriscos sale en color.
- `{{whatsapp}}` se rellena con el número del central.
- `duracion` en segundos. Las escenas van una tras otra; si alargas una, las demás se recorren solas.
- `"capa": "fondo"` hace que una escena dure todo el video, detrás de las demás.
- Para saber qué textos acepta cada escena: `npm run escenas`.
- Para elegir íconos: busca en `biaani/kit-marca/iconos/index.json` o mira `biaani/kit-marca/render/hoja-iconos.png`.

### Paso 3 · Ver el video (Studio)
```bash
npm run dev -- 2027-01-taller-enero
```
El Studio se abre en el navegador. Reproduce, adelanta y revisa el tiempo de cada escena.
**Cada vez que guardes `video.json`, para el Studio (Ctrl+C) y vuelve a correr `npm run dev`**,
así se rearma con tus cambios.

### Paso 4 · Revisión automática
```bash
npm run check -- 2027-01-taller-enero
```
Avisa si un texto se sale de la zona segura (donde TikTok y Reels ponen sus botones), si un color
no se lee bien o si falta una fuente. Debe terminar en **"Check passed"**.

### Paso 5 · Generar el MP4
```bash
npm run render -- 2027-01-taller-enero
```
Resultado: `proyectos/2027-01-taller-enero/renders/2027-01-taller-enero.mp4`.

### Paso 6 · Guardar
```bash
git add videos/hyperframes/proyectos/2027-01-taller-enero
```
```bash
git commit -m "Reel taller de enero"
```
Se guardan el guion, los textos y las imágenes propias. El MP4 no: lo vuelves a generar cuando quieras.

---

## 5. Rehacer un video con cambios

¿Cambió el precio, el horario o quieres otra frase? Edita `video.json` y renderiza otra vez:
```bash
npm run render -- 2026-12-que-hacemos-los-sabados
```
¿Quieres una variante (otro texto, misma estructura)? Copia la carpeta del proyecto con otro nombre,
cambia los textos y renderiza. Cero tokens.

## 6. Dónde se cambia cada cosa

| Quiero cambiar… | Archivo |
|---|---|
| un texto, un ícono, el color de una tarjeta, una duración | `proyectos/<video>/video.json` |
| el orden de las escenas o quitar o agregar una | `proyectos/<video>/video.json` (lista `escenas`) |
| cómo se anima o se ve una escena **en todos los videos** | `biblioteca/escenas/<escena>.html` |
| una escena **solo en un video** | copia la escena a `proyectos/<video>/escenas-propias/mi-escena.html` y usa `"escena": "propia:mi-escena"` |
| qué escenas trae un tipo nuevo | `tipos/<tipo>.json` (copia `promo.json` y edítalo) |
| colores o logo de la marca | en el **central** (`biaani-oax/biaani`), luego `npm run marca` |
| WhatsApp, Instagram, dirección | en el **central**: `base-conocimiento/01_info_general.md`, luego `npm run marca` |
| una ilustración | Inkscape → `biblioteca/imagenes/` (todos) o `proyectos/<video>/assets/` (uno) |
| música o voz | archivo en `biblioteca/audio/` o `assets/` y la lista `audio` de `video.json` |

**No edites** `index.html`, `compositions/` ni `kit/` dentro de un proyecto: se borran en cada armado.
Si cambias algo con el editor del Studio, se pierde al rearmar. **Lo que quieras conservar va en
`video.json` o en una escena.**

### Imágenes (tu forma de trabajar con Inkscape)
- Dibuja en Inkscape **sin texto**. El texto lo pone la escena, así se cambia sin abrir Inkscape.
- Guarda el SVG en `biblioteca/imagenes/` si se va a reutilizar, o en `proyectos/<video>/assets/` si es de un solo video.
- En `video.json`: `"imagen": "kit/imagenes/maceta.svg"` (de la biblioteca) o `"imagen": "assets/maceta.svg"` (del proyecto).
- ¿Necesitas muchas variantes de una imagen (20 productos, 12 meses…)? Eso sí conviene en un script
  de Python que genere los SVG, como los del kit (`biaani/kit-marca/scripts/`). Pídeselo a Claude una
  vez; luego lo corres tú.

### Audio
```json
"audio": [
  { "archivo": "biblioteca/audio/musica-alegre.mp3", "inicio": 0, "volumen": 0.4 },
  { "archivo": "assets/voz.wav", "inicio": 0.3, "volumen": 1 }
]
```
Para la voz escribe el guion **como suena**: *Biáni*, *Oajáca*, *guatsáp*, *estim*, *méiker espéis*
(ver `docs/decisiones.md`).

---

## 7. ¿Puedo trabajar todo dentro de HyperFrames?

Casi. HyperFrames tiene tres partes:
- **CLI** (los `npm run …`): arma, revisa y renderiza.
- **Studio**, en el navegador (`npm run dev`): vista previa con línea de tiempo.
- **App de escritorio** con un asistente propio (Framey): no hace falta para este flujo.

El MP4 se genera desde la terminal (`npm run render`). Para no saltar entre ventanas, usa
**una sola: VS Code** (o Cursor) con la carpeta `marketing/` abierta:
- a la izquierda editas `video.json` y `guion.md`;
- abajo, la terminal integrada (`npm run dev`, `npm run render`);
- el Studio en una pestaña del navegador (o en *Simple Browser* dentro de VS Code);
- la extensión de Claude Code en el panel lateral, solo cuando quieras guion o escenas nuevas.

No necesitas Python para nada de esto, solo Node.js. Python solo para los generadores de imágenes del kit.

## 8. Qué hace cada quien

| Tarea | Quién | Cuesta tokens |
|---|---|---|
| guion, textos e ideas de un video nuevo | Claude | sí, poco |
| escena nueva para la biblioteca (ej. "cuenta regresiva", "antes/después") | Claude | sí, una vez |
| tipo nuevo (ej. `evento.json`) | Claude o tú | poco o nada |
| script que genere imágenes en serie | Claude | sí, una vez |
| cambiar textos, duraciones, íconos | tú, en `video.json` | no |
| dibujar o ajustar ilustraciones | tú, en Inkscape | no |
| vista previa, revisión, MP4 | tú, en tu Mac (`npm run …`) | no |

Pedidos útiles a Claude Code (en la carpeta `marketing/`):
- *"Crea la escena `cuenta-regresiva` en biblioteca/escenas, con el mismo formato que tarjeta.html. Pruébala con npm run check en un proyecto de prueba, sin renderizar."*
- *"Crea el tipo `evento` con: gancho, una tarjeta para fecha y hora, otra para lugar y costo, y cierre."*
- *"En 2027-01-taller-enero, la tarjeta 2 dice demasiado: acórtala a 8 palabras."*

## 9. Tus máquinas

- **MacBook M2**: suficiente para todo este flujo (Studio y render). Un reel de 15 s tarda menos de un minuto.
- **RTX 3060 / 4060**: no hacen falta para el render. Sirven para IA local: voz (TTS), subtítulos
  automáticos (Whisper) e imágenes generadas (ComfyUI). Este mismo repositorio funciona en Windows o Linux con Node y FFmpeg.
- **RX 7600**: también puede, pero en IA el soporte de AMD es más limitado que el de NVIDIA.

## 10. Reglas de marca que ya cumplen las escenas
Vertical 1080 × 1920, modo oscuro, contornos de 3 px, giros de ±2°, tipografía Nunito / Space Mono,
zona segura (250 px arriba, 300 px abajo, margen derecho para TikTok) y titular visible en el cuadro 0
(la miniatura). Las reglas completas están en `biaani/planes-y-guias/reglas-de-marca.md`.
