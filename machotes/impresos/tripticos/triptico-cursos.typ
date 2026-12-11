// Tríptico · Cursos (docentes y administrativos, regularización en línea, escuelas y próximos cursos)
// Carta horizontal, 2 caras. Compila: typst compile --root . machotes/impresos/tripticos/triptico-cursos.typ
#import "/impresos/typst/biaani.typ": *

#let patron = "completa" // o "suave"

#show: triptico.with(patron: patron,
  exterior: (
    hoja[
      = Para #acento[escuelas]
      #item-icono("academia/birrete", "Visitas de grupos escolares", sub: [Hasta #dato("grupo.escolar.cupo") alumnos y 1 maestro, #dato("grupo.escolar.horas") horas: #dato("grupo.escolar") por grupo.])
      #v(8pt)
      #item-icono("academia/calendario", "Cursos a la medida", sub: "Cotizamos grupos y calendarios para tu institución.")
      #v(8pt)
      #item-icono("academia/ubicacion", "¿En tu escuela?", sub: pend("si se imparte fuera de Biaani"))
      #v(12pt)
      #caja(relleno: azul-tinte)[Escríbenos con el número de participantes y las fechas que te interesan, y te mandamos la cotización.]
      #v(1fr)
      #align(center, icono("ilustraciones/ninos-programando", tam: 4.2cm))
    ],
    hoja[
      #align(center)[
        #isotipo(ancho: 1.3cm)
        #v(2pt)
        #titular("Informes", tam: 22pt)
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
      #titular([Cursos de \ #acento[tecnología]], tam: 30pt)
      #v(6pt)
      #text(size: 12pt, weight: 800)[Práctica, sin tecnicismos y con ejercicios reales de trabajo.]
      #v(1fr)
      #align(center, icono("ilustraciones/chip-ia", tam: 4cm))
      #v(1fr)
      #etiqueta("Docentes · Administrativos · Estudiantes")
    ],
  ),
  interior: (
    hoja[
      = Computación e #acento[IA] para docentes
      #etiqueta("Curso de " + dato("curso.docentes.horas") + " horas")
      #v(4pt)
      #tabla((1fr, 1.7fr), ("Módulo", "Qué aprendes"),
        "Ofimática", "Documentos, hojas de cálculo y presentaciones para la escuela u oficina",
        "Inteligencia artificial", "Uso ético de la IA como asistente para planear clases y tareas",
        "Mantenimiento", "Cuidado del equipo y solución de problemas comunes",
        "Instalación", "Instalar y configurar software de trabajo",
      )
      == Horario
      #datos-txt("Martes y miércoles · 10:00 a 12:00 h") \
      Próximamente: lunes a viernes de 16:00 a 18:00 h.
      #v(1fr)
      #caja(relleno: verde-tinte)[
        *#dato("curso.docentes") por persona*, curso completo. \
        #text(size: 9pt)[Cupo: #pend() · Constancia: #pend() · Requisitos: #pend()]
      ]
    ],
    hoja[
      = Regularización #acento[en línea]
      Matemáticas y física desde casa: *1.5 h por semana*, entre semana por la tarde, en horario a acordar.
      #v(4pt)
      #tabla((1.3fr, 1fr), ("Nivel", "Al mes"),
        "Primaria", dato("linea.primaria"),
        "Secundaria", dato("linea.secundaria"),
        "Bachillerato", dato("linea.bachillerato"),
      )
      #text(size: 9pt)[Plataforma: #pend("Google Meet o Zoom")]
      #v(10pt)
      #caja(relleno: azul-tinte)[
        ¿Prefieres presencial? La *membresía de los sábados* incluye regularización y proyectos maker. Pide el tríptico de la academia.
      ]
      #v(1fr)
      #align(center, icono("tecnologia/laptop", tam: 3cm))
    ],
    hoja[
      = #acento[Próximamente]
      #item-icono("ilustraciones/robot", "Haz tu propio chatbot + robot", sub: "Crea un chatbot con IA y llévalo a un robot que construyes.")
      #v(7pt)
      #item-icono("ilustraciones/dron", "Drones: vuelo y procesamiento", sub: "Vuelo seguro, foto y video aéreo, fotogrametría y modelos 3D.")
      #v(7pt)
      #item-icono("tecnologia/terminal", "Ciberseguridad básica")
      #v(7pt)
      #item-icono("ilustraciones/chip-ia", "Herramientas de IA para adultos")
      #v(8pt)
      #text(size: 9pt)[Fechas, horarios y costos: #pend()]
      #v(1fr)
      #cta("Pide informes por WhatsApp", dato("whatsapp"))
    ],
  ),
)
