// BIAANI · estilo compartido para documentos en Typst (trípticos, hoja membretada, recibos, cotizaciones…)
//
// Úsalo al inicio de cada documento:
//   #import "/impresos/typst/biaani.typ": *
//
// Las rutas que empiezan con "/" son desde la raíz del repositorio marketing/. Abre la carpeta
// marketing/ completa en VS Code (extensión Tinymist) o compila con:
//   typst compile --root . machotes/impresos/tripticos/triptico-academia.typ
// o todo de una vez:  python impresos/typst/compilar.py
//
// Colores y fuentes: biaani/kit-marca/marca/tokens.css · reglas: biaani/planes-y-guias/reglas-de-marca.md

#import "datos.typ": datos

// ── paleta (modo claro) ──
#let carbon = rgb("#20201E")
#let hueso = rgb("#F4EBDC")
#let azul = rgb("#4B49E8")
#let verde = rgb("#8AB801")
#let naranja = rgb("#F16A3A")
#let azul-tinte = rgb("#CFC7DF")
#let verde-tinte = rgb("#DDE0AC")
#let naranja-tinte = rgb("#F3CFB8")
#let rojo = rgb("#D62828") // solo para marcar [pendiente]; no es color de marca

#let nunito = ("Nunito", "Montserrat", "Arial")
#let mono = ("Space Mono", "DejaVu Sans Mono")
#let mate = ("STIX Two Text", "STIX Two Math", "Cambria Math", "Georgia")

// ── datos del central ──
// [pendiente] en rojo. Úsalo para todo lo que falte: #pend() o #pend("fecha")
#let pend(..que) = {
  let t = que.pos()
  text(fill: rojo, weight: 800)[\[pendiente#if t.len() > 0 [: #t.at(0)]\]]
}
// Un dato del repositorio central: #dato("whatsapp"). Si no existe, sale [pendiente: clave].
// Las claves las lista `python herramientas/datos.py`; datos.typ se regenera con `--typst`.
#let dato(clave) = if clave in datos { datos.at(clave) } else { pend(clave) }

// ── recursos del kit de marca ──
#let logo(ancho: 5cm) = image("/biaani/kit-marca/logo/biaani-logo-claro.svg", width: ancho)
#let isotipo(ancho: 1cm) = image("/biaani/kit-marca/logo/biaani-isotipo.svg", width: ancho)
#let icono(nombre, tam: 1cm) = box(image("/biaani/kit-marca/iconos/svg/" + nombre + ".svg", width: tam))
#let qr(tam: 3cm) = image("/biaani/kit-marca/fisico/qr/qr-enlaces-biaani.svg", width: tam)
// Fondo con el patrón de ciencias: "carta-vertical-suave", "carta-horizontal-completa", etc.
// (marca/patron-ciencias/, se regenera con python herramientas/patron_ciencias.py)
#let fondo(nombre) = image("/marca/patron-ciencias/" + nombre + ".svg", width: 100%, height: 100%, fit: "cover")

// ── piezas de estilo sticker ──
#let caja(relleno: white, trazo: 1.2pt, body) = block(
  fill: relleno, stroke: trazo + carbon, radius: 9pt, inset: 9pt, width: 100%, body,
)
#let etiqueta(t, relleno: verde) = box(
  fill: relleno, stroke: 0.9pt + carbon, radius: 20pt, inset: (x: 7pt, y: 4pt),
  text(font: mono, weight: 700, size: 7.5pt, fill: carbon, upper(t)),
)
#let titular(t, tam: 22pt, color: carbon) = text(font: nunito, weight: 900, size: tam, fill: color, t)
#let acento(t) = text(fill: azul, t)
#let datos-txt(t, tam: 8.5pt) = text(font: mono, weight: 700, size: tam, t)
#let cta(titulo, sub) = rotate(-1.5deg, reflow: true, block(
  fill: naranja, stroke: 1.2pt + carbon, radius: 10pt, inset: (x: 11pt, y: 9pt), width: 96%,
)[
  #text(weight: 900, size: 13pt, fill: carbon, titulo) \
  #text(font: mono, weight: 700, size: 9pt, fill: carbon, sub)
])
#let paso(n, body, color: azul) = grid(
  columns: (20pt, 1fr), gutter: 7pt, align: horizon,
  circle(radius: 9pt, fill: color, stroke: 1pt + carbon, align(center + horizon, text(weight: 900, fill: hueso, str(n)))),
  body,
)
#let item-icono(nombre, titulo, sub: none, tam: 0.9cm) = grid(
  columns: (tam, 1fr), gutter: 7pt, align: horizon,
  icono(nombre, tam: tam),
  [#text(weight: 800, titulo)#if sub != none [ \ #text(size: 8.5pt, sub)]],
)
// tabla con encabezado azul y líneas finas
#let tabla(columnas, encabezado, ..celdas) = table(
  columns: columnas, stroke: 0.5pt + carbon, inset: 5pt, align: (x, y) => if x == 0 { left } else { center },
  fill: (x, y) => if y == 0 { azul } else if calc.even(y) { hueso.lighten(30%) } else { white },
  ..encabezado.map(e => text(fill: hueso, weight: 800, size: 8pt, e)),
  ..celdas.pos().map(c => text(size: 8.5pt, c)),
)

// bloque de contacto con datos del central
#let contacto(tam: 9pt) = {
  set text(size: tam)
  grid(
    columns: (0.7cm, 1fr), row-gutter: 7pt, column-gutter: 6pt, align: horizon,
    icono("academia/chat", tam: 0.6cm), [*WhatsApp* #dato("whatsapp")],
    icono("academia/ubicacion", tam: 0.6cm), [#dato("direccion")],
    icono("academia/reloj", tam: 0.6cm), [Atención: lunes a viernes de 10:00 a 18:00 h y sábados de 8:00 a 14:00 h],
    icono("academia/celular", tam: 0.6cm), [#dato("instagram") · Facebook: #dato("facebook")],
  )
}

// ── estilo base ──
#let estilo(doc) = {
  set text(font: nunito, weight: 600, size: 9.5pt, lang: "es", fill: carbon)
  set par(leading: 0.55em, justify: false)
  set list(marker: text(fill: azul, weight: 900, "•"))
  show strong: set text(weight: 800)
  show heading.where(level: 1): it => block(below: 8pt, titular(it.body, tam: 19pt))
  show heading.where(level: 2): it => block(above: 10pt, below: 5pt, text(weight: 900, size: 12.5pt, fill: azul, it.body))
  doc
}

// ── tríptico: carta horizontal, 3 paneles por cara ──
// exterior: (solapa que se ve al abrir, contraportada, portada) · interior: (izquierda, centro, derecha)
#let triptico(exterior: (), interior: (), patron: "suave", doc) = {
  set page(paper: "us-letter", flipped: true, margin: 0pt,
    background: fondo("carta-horizontal-" + patron))
  show: estilo
  set text(size: 10.5pt)
  let cara(paneles) = grid(
    columns: (1fr, 1fr, 1fr), rows: 100%,
    ..paneles.map(p => block(width: 100%, height: 100%, inset: (x: 0.33in, y: 0.36in), p)),
  )
  cara(exterior)
  pagebreak()
  cara(interior)
  doc
}
// panel con fondo hueso (para que el texto se lea sobre el patrón completo)
#let hoja(body, relleno: hueso) = block(
  fill: relleno, stroke: 1.2pt + carbon, radius: 12pt, inset: 11pt, width: 100%, height: 100%, body,
)
