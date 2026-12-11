// Tríptico · Academia STEAM (membresía de los sábados)
// Carta horizontal, 2 caras. Compila: typst compile --root . machotes/impresos/tripticos/triptico-academia.typ
// Precios y contacto salen del central con #dato("…"); lo que falta va con #pend("…") en rojo.
#import "/impresos/typst/biaani.typ": *

// patron: "suave" (íconos transparentes) o "completa" (íconos a todo color, paneles hueso encima)
#let patron = "completa"

#show: triptico.with(patron: patron,
  // ───────── CARA EXTERIOR ─────────
  exterior: (
    // solapa (lo primero que se ve al abrir)
    hoja[
      = Lo que no sabías de #acento[Biaani]
      En el *Maker Space* también fabricamos para ti:
      #v(4pt)
      #item-icono("ingenieria/cortadora-laser", "Grabado láser en MDF", sub: "fotos familiares, imágenes y nombres")
      #v(5pt)
      #item-icono("ingenieria/impresora-3d", "Impresión 3D personalizada", sub: "llaveros, nombres, piezas a la medida")
      #v(5pt)
      #item-icono("arte/rompecabezas", "Rompecabezas de MDF", sub: "con tu foto o diseño")
      #v(5pt)
      #item-icono("arte/camara", "Restauración e impresión de fotos")
      #v(5pt)
      #item-icono("arte/papel-picado", "Papel picado con láser")
      #v(10pt)
      #caja(relleno: verde-tinte)[
        *Miembros de la academia:* 20% de descuento en el catálogo con membresía completa y 10% con media membresía.
      ]
      #v(1fr)
      #text(weight: 800)[Cotiza por WhatsApp: #dato("whatsapp")]
    ],
    // contraportada
    hoja[
      #align(center)[
        #isotipo(ancho: 1.3cm)
        #v(2pt)
        #titular("Escríbenos", tam: 22pt)
        #v(4pt)
        #box(stroke: 1.2pt + carbon, radius: 9pt, inset: 6pt, fill: white, qr(tam: 3.4cm))
        #v(2pt)
        #text(size: 8.5pt)[Escanea: WhatsApp, redes y ubicación]
      ]
      #v(10pt)
      #contacto()
      #v(1fr)
      #text(size: 8pt)[Pagos: efectivo, transferencia SPEI o tarjeta.]
    ],
    // portada
    hoja[
      #logo(ancho: 100%)
      #v(18pt)
      #titular([Aprender \ #acento[haciendo.]], tam: 34pt)
      #v(6pt)
      #text(size: 12pt, weight: 800)[Regularización y proyectos maker cada sábado.]
      #v(1fr)
      #align(center, icono("ilustraciones/robot", tam: 4cm))
      #v(1fr)
      #etiqueta("Primaria · Secundaria · Bachillerato")
      #v(6pt)
      #etiqueta("Precio de apertura hasta el " + dato("apertura.limite"), relleno: naranja)
    ],
  ),
  // ───────── CARA INTERIOR ─────────
  interior: (
    hoja[
      = Cada sábado, #acento[dos áreas]
      #caja(relleno: azul-tinte)[
        #item-icono("matematicas/fraccion-pastel", "Regularización", sub: "Matemáticas y física según el nivel escolar. Práctica, no memoria.")
      ]
      #v(4pt)
      #caja(relleno: verde-tinte)[
        #item-icono("ilustraciones/impresora-3d-ilustracion", "Maker y proyectos", sub: "Impresión 3D, láser, Cricut, sublimación, electrónica, programación, IA, robótica y drones.")
      ]
      #v(4pt)
      #caja(relleno: naranja-tinte)[
        #item-icono("tecnologia/control", "Tiempo libre", sub: "Opcional, en área vigilada: videojuegos, ajedrez, juegos de mesa o tarea.")
      ]
      == Horario
      #datos-txt("Sábados · 8:00 a 14:00 h") \
      Regularización: entrada de 8:00 a 10:00 h. \
      Maker: de 11:00 a 14:00 h. \
      Cupo: máximo #dato("cupo.academia") alumnos por sábado.
    ],
    hoja[
      = Membresía #acento[mensual]
      == Membresía completa
      #tabla((1.25fr, 1fr, 1fr), ("Nivel", "Apertura", "Regular"),
        "Primaria", dato("completa.primaria"), dato("regular.primaria"),
        "Secundaria", dato("completa.secundaria"), dato("regular.secundaria"),
        "Bachillerato", dato("completa.bachillerato"), dato("regular.bachillerato"),
      )
      #text(size: 8pt)[*Apertura:* si te inscribes a más tardar el #dato("apertura.limite"); lo conservas 12 meses. *Regular:* desde el #dato("regular.desde").]
      == Otras opciones
      #tabla((1.25fr, 1fr, 1fr), ("Nivel", "Con examen", "Media"),
        "Primaria", dato("examen.primaria"), dato("media.primaria"),
        "Secundaria", dato("examen.secundaria"), dato("media.secundaria"),
        "Bachillerato", dato("examen.bachillerato"), dato("media.bachillerato"),
      )
      #text(size: 8pt)[*Con examen:* preparación para el examen de ingreso al siguiente nivel. *Media:* solo regularización o solo maker. Regularización en línea desde #dato("linea.primaria").]
      #v(1fr)
      #caja(relleno: verde-tinte)[*#dato("hermanos") de descuento* para el segundo hermano.]
    ],
    hoja[
      = ¿Cómo me #acento[inscribo]?
      #paso(1)[*Ven a una clase muestra:* #dato("muestra.primaria") primaria, #dato("muestra.secundaria") secundaria, #dato("muestra.bachillerato") bachillerato. Se abona a tu primera mensualidad.]
      #v(6pt)
      #paso(2, color: verde)[*Inscripción con kit de bienvenida:* #dato("inscripcion") (libreta, lápiz grabado, goma, gafete y llavero).]
      #v(6pt)
      #paso(3, color: naranja)[*Paga tu primer mes* y ¡a crear! Tu fecha de pago es el día de tu ingreso.]
      == Necesitamos
      - Nombre, edad y grado del alumno.
      - Datos de la madre, padre o tutor.
      - Ficha de salud y contacto de emergencia.
      No necesitas laptop: el espacio tiene el equipo.
      #v(1fr)
      #cta("¡Inscríbete por WhatsApp!", dato("whatsapp"))
    ],
  ),
)
