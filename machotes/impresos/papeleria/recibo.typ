// Recibo de pago · media carta (2 por hoja carta: original y copia)
// Llénalo aquí (cambia los campos de abajo) o imprímelo en blanco y llénalo a mano.
// Compila: typst compile --root . machotes/impresos/papeleria/recibo.typ
#import "/impresos/typst/biaani.typ": *

// ───────── CAMPOS (deja "" para imprimir en blanco) ─────────
#let folio = ""
#let fecha = ""
#let nombre = ""            // quien paga
#let alumno = ""            // alumno o pedido
#let concepto = ""          // ej. "Mensualidad de enero, membresía completa primaria"
#let monto = ""             // ej. "$1,000"
#let monto-letra = ""       // ej. "mil pesos 00/100 M.N."
#let forma = ""             // "Efectivo", "Transferencia SPEI" o "Tarjeta"
// ─────────────────────────────────────────────────────────────

#set page(paper: "us-letter", margin: 0.4in)
#show: estilo

#let campo(etiqueta, valor, ancho: 1fr) = box(width: ancho)[
  #text(size: 8pt, weight: 800, etiqueta) #box(width: 1fr, stroke: (bottom: 0.6pt + carbon), inset: (bottom: 2pt), outset: (bottom: 1pt), text(size: 10.5pt, valor))
]
#let casilla(t) = [#box(width: 9pt, height: 9pt, stroke: 0.8pt + carbon, radius: 2pt, if forma == t { align(center + horizon, text(size: 8pt, weight: 900, "✕")) }) #t]

#let recibo(tipo) = block(width: 100%, height: 4.85in, stroke: 1.2pt + carbon, radius: 12pt, clip: true)[
  #place(top + left, box(width: 100%, height: 0.55in, clip: true, fondo("carta-horizontal-completa")))
  #place(top + left, dy: 0.55in, line(length: 100%, stroke: 1pt + carbon))
  #pad(x: 0.25in, top: 0.72in, bottom: 0.2in)[
    #grid(columns: (auto, 1fr, auto), align: (left + horizon, center + horizon, right + horizon),
      logo(ancho: 1.8in),
      titular("Recibo de pago", tam: 20pt),
      [#etiqueta(tipo) \ #v(2pt) #text(font: mono, weight: 700)[Folio #if folio == "" [\_\_\_\_\_\_] else [#folio]]],
    )
    #v(10pt)
    #grid(columns: (1fr, 2.2in), gutter: 14pt, campo("Recibí de:", nombre), campo("Fecha:", fecha))
    #v(9pt)
    #campo("Alumno / pedido:", alumno)
    #v(9pt)
    #campo("Por concepto de:", concepto)
    #v(9pt)
    #grid(columns: (2.2in, 1fr), gutter: 14pt, campo("Cantidad:", monto), campo("Con letra:", monto-letra))
    #v(10pt)
    #text(size: 9pt)[*Forma de pago:* #h(6pt) #casilla("Efectivo") #h(10pt) #casilla("Transferencia SPEI") #h(10pt) #casilla("Tarjeta")]
    #v(1fr)
    #grid(columns: (1fr, 2.6in), align: (left + bottom, center + bottom),
      text(size: 7.5pt)[Este recibo no es un comprobante fiscal (CFDI). \ #dato("direccion") \ WhatsApp #dato("whatsapp")],
      [#line(length: 100%, stroke: 0.6pt + carbon) #text(size: 8pt)[Recibió (nombre y firma)]],
    )
  ]
]

#recibo("Original")
#v(1fr)
#align(center, text(size: 7pt, fill: carbon.lighten(40%))[✂ - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -])
#v(1fr)
#recibo("Copia")
