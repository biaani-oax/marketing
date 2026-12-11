# Herramientas (Python 3, sin dependencias)

Se corren **desde la raíz** de `marketing/`. Solo necesitan Python 3 y el submódulo `biaani/` descargado.

| Script | Qué hace |
|---|---|
| `datos.py` | lee precios y contacto de `biaani/base-conocimiento/` y los da a las piezas como `{{clave}}` |
| `pieza.py` | `pieza.json` → `pieza.svg` (editable en Inkscape) + `texto.md` (copy para la red) |
| `patron_ciencias.py` | patrón de íconos de ciencias y matemáticas (completo o semitransparente) y láminas en `marca/patron-ciencias/` |
| `machotes.py` | tarjeta, portada de Facebook, sobre y gafete en SVG (`machotes/`) |
| `revisar.py` | antes de publicar: imágenes de pixeles en git, precios que no están en el central, datos pendientes, SVG desactualizados |

```bash
python herramientas/datos.py                          # lista las claves disponibles
python herramientas/pieza.py redes/instagram/publicaciones/2026-12-membresia
python herramientas/pieza.py --todas                  # regenera todo (después de actualizar biaani/)
python herramientas/revisar.py
```

## pieza.json
```json
{
  "nombre": "Membresía de los sábados",
  "formato": "post",                     // post 1080×1350 · cuadrado 1080×1080 · historia 1080×1920 · poster carta
  "modo": "claro",                       // claro (feed, papel) · oscuro (historias); historia es oscuro si no se dice
  "etiqueta": "Sábados · 8:00 a 14:00 h",// píldora verde en Space Mono
  "titulo": ["Regulariza y *crea* cosas reales"],   // *palabra* sale en azul; cada elemento es una línea (se parte sola si no cabe)
  "titulo_tam": 96,                      // opcional (px a 1080 de ancho)
  "texto": "…",                          // opcional, Nunito 600
  "lista": [ { "icono": "matematicas/fraccion-pastel", "texto": "Primaria", "sub": "opcional", "dato": "{{completa.primaria}}" } ],
  "lista_alto": 104,                     // alto de cada tarjeta
  "iconos": ["ilustraciones/robot"],     // decoración: llena el hueco que quede antes del CTA
  "fondo": "ciencias",                   // opcional: patrón de íconos de ciencias (si no, el patrón geométrico de marca)
  "fondo_opacidad": 0.13,                // opcional: 1 = completo, 0.13 = suave
  "foto": { "alto": 190, "texto": "[pendiente: foto del producto]" },  // hueco punteado para poner la foto en Inkscape
  "cta": { "titulo": "Escríbenos por WhatsApp", "texto": "{{whatsapp}}" },
  "pie": "{{instagram}} · Oaxaca de Juárez",
  "fuentes": ["biaani/base-conocimiento/01_info_general.md → Precios"],   // de dónde salen los datos
  "publicacion": { "redes": ["Instagram"], "texto": "copy…", "hashtags": ["Biaani"], "alt": "texto alternativo" }
}
```
(Los comentarios `//` son solo para esta guía: el JSON real no los lleva.)

### Datos que se rellenan solos
| Clave | Ejemplo |
|---|---|
| `{{whatsapp}}` `{{correo}}` `{{instagram}}` `{{facebook}}` `{{direccion}}` | contacto |
| `{{completa.primaria}}` `{{examen.secundaria}}` `{{media.bachillerato}}` … | membresía mensual por nivel |
| `{{muestra.primaria}}` … `{{inscripcion}}` | clase muestra e inscripción |
| `{{regular.primaria}}` `{{apertura.limite}}` `{{linea.secundaria}}` `{{hermanos}}` `{{recargo}}` | precio regular, fecha límite de apertura, regularización en línea |
| `{{taller.nombre}}` `{{taller.fecha}}` `{{taller.persona}}` `{{taller.pareja}}` `{{taller.limite}}` `{{taller.cupo}}` … | próximo taller del quinto sábado (`02_talleres_mes.md`) |
| `{{curso.docentes}}` `{{grupo.escolar}}` | cursos y grupos escolares (`04_eventos_especiales.md`) |
| `{{precio:Adorno de MDF con foto}}` | **cualquier** fila de una tabla de `01`–`04`: busca la primera columna y devuelve la última |

Si un dato no existe o dice `[COMPLETAR]` en el central, la pieza muestra `[pendiente: …]` en rojo y `revisar.py` avisa.

### Avisos de pieza.py
- *el contenido se encima con el CTA*: acorta el texto, quita una tarjeta o baja `titulo_tam` / `lista_alto`.
- *no hay espacio para los íconos decorativos*: quítalos o acorta el texto.
- El ancho del texto es aproximado (no mide la fuente): revisa siempre el SVG en Inkscape o en el navegador.

### Si editas el SVG en Inkscape
`pieza.py` **sobrescribe** `pieza.svg`. Si lo retocas a mano, guárdalo como `pieza-final.svg` en la misma carpeta.

## Cómo se arma (para Claude o para ti)
`pieza.py` reutiliza `biaani/kit-marca/scripts/comun.py` (logo, patrón, estilo) y los íconos del kit, así una
mejora en el central llega a todas las piezas. Los textos quedan como `<text>` y los grupos con `id` en español
(`titular`, `lista`, `cta`, `fondo`…), como piden las reglas de marca.
