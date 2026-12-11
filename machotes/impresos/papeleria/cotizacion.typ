// Cotización del Maker Space · carta vertical
// Llena CLIENTE y CONCEPTOS; el total se calcula solo. Compila: typst compile --root . machotes/impresos/papeleria/cotizacion.typ
// Precios de referencia: biaani/base-conocimiento/03_catalogo_productos.md (no los inventes).
#import "/impresos/typst/biaani.typ": *

// ───────── CLIENTE ─────────
#let folio = pend("folio")
#let fecha = pend("fecha")
#let cliente = pend("nombre del cliente")
#let telefono = pend("teléfono")
#let entrega = pend("fecha de entrega")
// ───────── CONCEPTOS: (descripción, cantidad, precio unitario en pesos) ─────────
#let conceptos = (
  ("Rompecabezas de MDF 20×30 cm, 48 piezas, con foto", 1, 130),
  ("[pendiente: concepto]", 1, 0),
)
#let descuento = 0      // porcentaje: 20 (membresía completa), 10 (media membresía o mayoreo desde 20 piezas)
#let envio = 0          // envío a domicilio según zona (ver catálogo)
// ─────────────────────────────────────────────────────────────

#let pesos(n) = {
  let entero = int(calc.round(n))
  let s = str(entero)
  let partes = ()
  while s.len() > 3 { partes.insert(0, s.slice(s.len() - 3)); s = s.slice(0, s.len() - 3) }
  partes.insert(0, s)
  "$" + partes.join(",")
}
#let rojo-si-pend(t) = if t.starts-with("[pendiente") { text(fill: rojo, weight: 800, t) } else { t }

#set page(paper: "us-letter", margin: (top: 0.5in, bottom: 0.6in, x: 0.7in),
  background: place(top, box(width: 100%, height: 1.25in, clip: true, fondo("carta-vertical-completa"))))
#show: estilo
#set text(size: 10pt)

#block(fill: hueso, stroke: 1.2pt + carbon, radius: 12pt, inset: 12pt, width: 100%,
  grid(columns: (auto, 1fr, auto), align: (left + horizon, center + horizon, right + horizon),
    logo(ancho: 2in), titular("Cotización", tam: 24pt),
    text(font: mono, size: 8.5pt, align(right)[Folio #folio \ #fecha])))
#v(16pt)
#grid(columns: (1fr, 1fr), gutter: 10pt,
  caja[*Cliente:* #cliente \ *Teléfono:* #telefono],
  caja[*Entrega:* #entrega \ *Recoges en Biaani sin costo*; envío a domicilio con costo según zona.])
#v(12pt)

#let subtotal = conceptos.map(c => c.at(1) * c.at(2)).sum()
#let desc = subtotal * descuento / 100
#let total = subtotal - desc + envio
#table(
  columns: (1fr, 0.7in, 1in, 1in), stroke: 0.5pt + carbon, inset: 7pt,
  align: (x, y) => if x == 0 { left } else { right },
  fill: (x, y) => if y == 0 { azul } else if calc.even(y) { hueso.lighten(30%) } else { white },
  ..("Concepto", "Cant.", "P. unitario", "Importe").map(e => text(fill: hueso, weight: 800, e)),
  ..conceptos.map(c => (rojo-si-pend(c.at(0)), str(c.at(1)), pesos(c.at(2)), pesos(c.at(1) * c.at(2)))).flatten(),
)
#align(right, block(width: 3in, table(columns: (1fr, 1in), stroke: none, inset: 5pt, align: right,
  [Subtotal], pesos(subtotal),
  ..if descuento > 0 { ([Descuento #descuento%], "−" + pesos(desc)) } else { () },
  ..if envio > 0 { ([Envío], pesos(envio)) } else { () },
  table.hline(stroke: 1pt + carbon),
  text(weight: 900, size: 12pt)[Total], text(font: mono, weight: 700, size: 12pt, pesos(total)),
)))
#v(8pt)
== Condiciones
- *Anticipo del 50%* para iniciar; el resto al entregar. Pedidos menores a \$300 se pagan completos.
- El tiempo de entrega cuenta desde el anticipo y la vista previa aprobada.
- Si pides un cambio después de aprobar la vista previa, se cobra el material de la nueva pieza.
- Pagos: efectivo, transferencia SPEI o tarjeta. Por el momento no emitimos factura.
- Vigencia de esta cotización: #pend("días")
#v(1fr)
#line(length: 100%, stroke: 0.5pt + carbon)
#text(size: 8pt)[#dato("direccion") · WhatsApp #dato("whatsapp") · #dato("correo")]
