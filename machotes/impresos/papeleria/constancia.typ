// Reconocimiento / constancia de participación · carta horizontal
// Cambia los campos. Para un grupo, repite #reconocimiento(...) con cada nombre (una hoja por persona).
// Compila: typst compile --root . machotes/impresos/papeleria/constancia.typ
#import "/impresos/typst/biaani.typ": *

#set page(paper: "us-letter", flipped: true, margin: 0.42in, background: fondo("carta-horizontal-completa"))
#show: estilo

#let reconocimiento(nombre: pend("nombre del participante"), actividad: dato("taller.nombre"),
                    tipo: "taller", fecha: dato("taller.fecha"), horas: none) = block(
  fill: hueso, stroke: 1.5pt + carbon, radius: 16pt, width: 100%, height: 100%, inset: 0.45in,
)[
  #set align(center)
  #logo(ancho: 3.2in)
  #v(1fr)
  #etiqueta("Reconocimiento")
  #v(8pt)
  #text(size: 13pt)[Biaani Academia STEAM y Maker Space reconoce a]
  #v(6pt)
  #text(weight: 900, size: 34pt, nombre)
  #v(-6pt)
  #line(length: 70%, stroke: 1pt + carbon)
  #v(6pt)
  #text(size: 13pt)[por su participación en el #tipo]
  #v(2pt)
  #text(weight: 900, size: 20pt, fill: azul, actividad)
  #v(2pt)
  #text(font: mono, weight: 700, size: 10pt)[#fecha#if horas != none [ · #horas horas]]
  #v(1fr)
  #grid(columns: (1fr, 1fr), gutter: 1in,
    [#line(length: 100%, stroke: 0.7pt + carbon) Edgardo #pend("apellido") \ #text(size: 9pt)[Fundador]],
    [#line(length: 100%, stroke: 0.7pt + carbon) #pend("instructor o instructora") \ #text(size: 9pt)[Instructor]],
  )
  #v(4pt)
  #text(size: 8pt)[Aprender haciendo. · Oaxaca de Juárez, Oaxaca]
]

#reconocimiento()
