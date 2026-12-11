// Tríptico · Talleres (próximo taller del quinto sábado y talleres de temporada)
// Carta horizontal, 2 caras. Compila: typst compile --root . machotes/impresos/tripticos/triptico-talleres.typ
// Cada mes: los datos del taller salen de biaani/base-conocimiento/02_talleres_mes.md (#dato("taller.…")).
#import "/impresos/typst/biaani.typ": *

#let patron = "completa" // o "suave"

#show: triptico.with(patron: patron,
  exterior: (
    hoja[
      = Talleres #acento[todo el año]
      #item-icono("academia/calendario", "Quinto sábado del mes", sub: "Taller especial de 11:00 a 14:00 h. Miembros de la academia: sin costo.")
      #v(7pt)
      #item-icono("arte/papel-picado", "Talleres de temporada", sub: "Navidad, Día de Muertos y más. Verano 2027: " + pend("fechas y precio"))
      #v(7pt)
      #item-icono("arte/pincel", "Pinta tu propia figura", sub: pend("detalles"))
      #v(7pt)
      #item-icono("academia/medalla", "Todo para tu cumpleaños", sub: pend("detalles"))
      #v(7pt)
      #item-icono("arte/paleta", "Decora tu cuarto o espacio", sub: pend("detalles"))
      #v(1fr)
      #caja(relleno: verde-tinte)[¿Quieres que te avisemos del próximo? Escríbenos por WhatsApp.]
    ],
    hoja[
      #align(center)[
        #isotipo(ancho: 1.3cm)
        #v(2pt)
        #titular("Aparta tu lugar", tam: 20pt)
        #v(4pt)
        #box(stroke: 1.2pt + carbon, radius: 9pt, inset: 6pt, fill: white, qr(tam: 3.4cm))
      ]
      #v(10pt)
      #contacto()
      #v(1fr)
      #text(size: 8pt)[Pagos: efectivo, transferencia SPEI o tarjeta.]
    ],
    hoja[
      #logo(ancho: 100%)
      #v(18pt)
      #titular([Talleres \ #acento[maker]], tam: 34pt)
      #v(6pt)
      #text(size: 12pt, weight: 800)[En 3 horas te llevas algo hecho por ti: impresión 3D, láser y Cricut.]
      #v(1fr)
      #align(center, icono("ilustraciones/laser-sticker", tam: 4cm))
      #v(1fr)
      #etiqueta("Niñas, niños, jóvenes y adultos")
    ],
  ),
  interior: (
    hoja[
      #etiqueta("Próximo taller")
      #v(4pt)
      = #dato("taller.nombre")
      #datos-txt(dato("taller.fecha")) \
      #datos-txt(dato("taller.horario"))
      #v(6pt)
      #tabla((1.2fr, 1fr, 1fr), ("", "Por persona", "En pareja"),
        [Hasta el #dato("taller.limite")], dato("taller.persona"), dato("taller.pareja"),
        "Después", dato("taller.persona_despues"), dato("taller.pareja_despues"),
      )
      #text(size: 8.5pt)[*En pareja:* una persona adulta + una niña o niño.]
      #v(6pt)
      #caja(relleno: azul-tinte)[*Miembros de la academia:* sin costo.]
      #v(1fr)
      #text(weight: 800)[Cupo: máximo #dato("taller.cupo") personas.]
    ],
    hoja[
      = ¿Qué #acento[haremos]?
      #pend("piezas que se hacen en el taller")
      #v(8pt)
      #item-icono("ingenieria/impresora-3d", "Impresión 3D", sub: pend())
      #v(6pt)
      #item-icono("ingenieria/cortadora-laser", "Grabado láser", sub: pend())
      #v(6pt)
      #item-icono("arte/tijeras", "Cricut", sub: pend())
      == Para quién
      Edad: #pend("edad mínima y si van con un adulto")
      == Qué traer
      #pend("ropa cómoda, foto para grabar…")
      #v(1fr)
      #align(center, icono("ilustraciones/microscopio-sticker", tam: 2.6cm))
    ],
    hoja[
      = ¿Cómo #acento[aparto]?
      #paso(1)[Escríbenos por WhatsApp con el nombre del taller y cuántas personas van.]
      #v(6pt)
      #paso(2, color: verde)[Te confirmamos lugar y te damos los datos de pago.]
      #v(6pt)
      #paso(3, color: naranja)[Con el *anticipo del 50%* queda apartado tu lugar.]
      #v(6pt)
      #paso(4)[Te mandamos un recordatorio antes de la fecha.]
      == Cambios y cancelaciones
      #pend("confirmar la política de este taller")
      #v(1fr)
      #cta("Aparta por WhatsApp", dato("whatsapp"))
    ],
  ),
)
