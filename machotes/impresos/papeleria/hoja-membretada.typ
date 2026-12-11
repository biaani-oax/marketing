// Hoja membretada · carta vertical
// Escribe tu carta abajo, en "TEXTO DE LA CARTA". Compila: typst compile --root . machotes/impresos/papeleria/hoja-membretada.typ
// Para varias cartas, copia este archivo con otro nombre (ej. 2027-01-carta-escuela.typ).
#import "/impresos/typst/biaani.typ": *

#let membrete(doc) = {
  set page(paper: "us-letter", margin: (top: 1.45in, bottom: 1.05in, x: 0.95in),
    background: {
      // franja de patrón a la izquierda
      place(left + top, box(width: 0.42in, height: 100%, clip: true, fondo("carta-vertical-completa")))
      place(left + top, dx: 0.42in, line(start: (0pt, 0pt), end: (0pt, 11in), stroke: 1pt + carbon))
    },
    header: {
      v(0.35in)
      grid(columns: (1fr, auto), align: (left + horizon, right + horizon),
        logo(ancho: 2.1in),
        text(font: mono, size: 7.5pt, align(right)[WhatsApp #dato("whatsapp") \ #dato("correo") \ #dato("instagram")]),
      )
      v(2pt)
      line(length: 100%, stroke: 1pt + carbon)
    },
    footer: {
      line(length: 100%, stroke: 0.5pt + carbon)
      v(-4pt)
      text(size: 7.5pt)[#dato("direccion") #h(1fr) #context counter(page).display()]
    },
  )
  show: estilo
  set text(size: 11pt)
  set par(justify: true, leading: 0.7em)
  doc
}

#show: membrete

// ───────────── TEXTO DE LA CARTA ─────────────
#align(right)[Oaxaca de Juárez, Oaxaca, a #pend("fecha")]

#v(12pt)
*#pend("Nombre de la persona")* \
#pend("Cargo") \
#pend("Escuela o institución") \
Presente

#v(10pt)
#pend("Texto de la carta. Escribe aquí normalmente: cada línea en blanco es un párrafo nuevo.")

Biaani Academia STEAM y Maker Space es un espacio en Oaxaca donde niñas, niños, jóvenes y adultos aprenden ciencia, tecnología y fabricación digital creando proyectos reales.

#v(10pt)
Atentamente,

#v(40pt)
#line(length: 2.6in, stroke: 0.6pt + carbon)
*Edgardo #pend("apellido")* \
Fundador · Biaani Academia STEAM y Maker Space
