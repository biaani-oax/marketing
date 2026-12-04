% biaani-impreso.cls: impresos de publicidad Biaani en CARTA (carteles, hojas de precios, volantes).
% Compilar con:  python impresos/latex/compilar.py impresos/latex/cartel-precios-entrada.tex
% (el script genera datos-central.tex y apunta a los logos e íconos del submódulo biaani/).
% Las guías de estudio NO van aquí: usan biaani-guia.cls (moodle/ y biaani/kit-marca/latex/).
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{biaani-impreso}[2026/12/04 v0.1 Impresos Biaani carta]
\LoadClass[11pt]{article}

\RequirePackage[letterpaper,margin=16mm,top=14mm,bottom=14mm]{geometry}
\RequirePackage{fontspec}
\IfFileExists{spanish.ldf}{\RequirePackage[spanish,es-noshorthands,es-nodecimaldot]{babel}}
  {\RequirePackage{polyglossia}\setdefaultlanguage{spanish}}
\RequirePackage{xcolor,graphicx,tikz,array,booktabs,colortbl,xparse}
\RequirePackage[most]{tcolorbox}
\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}

% ---------- Colores de marca (canon: biaani/kit-marca/marca/tokens.css) ----------
\definecolor{carbon}{HTML}{20201E}
\definecolor{hueso}{HTML}{F4EBDC}
\definecolor{azul}{HTML}{4B49E8}
\definecolor{verde}{HTML}{8AB801}
\definecolor{naranja}{HTML}{F16A3A}
\definecolor{azultinte}{HTML}{CFC7DF}
\definecolor{verdetinte}{HTML}{DDE0AC}
\definecolor{naranjatinte}{HTML}{F3CFB8}
\color{carbon}
\pagecolor{hueso}

% ---------- Tipografía (ver marca/tipografias.md) ----------
\IfFontExistsTF{Nunito}
  {\setmainfont{Nunito}[BoldFont={* ExtraBold}]\newfontfamily\titulos{Nunito}[UprightFont={* Black}]}
  {\setmainfont{Fira Sans}[BoldFont={* SemiBold}]\newfontfamily\titulos{Fira Sans}[UprightFont={* ExtraBold}]}
\IfFontExistsTF{Space Mono}{\setmonofont{Space Mono}[Scale=0.9]}{\setmonofont{DejaVu Sans Mono}[Scale=0.85]}
\newcommand\datos[1]{{\ttfamily #1}}  % fechas, horarios, precios chicos

% ---------- Datos del repositorio central ----------
\InputIfFileExists{datos-central.tex}{}{\ClassWarning{biaani-impreso}{Falta datos-central.tex: compila con compilar.py}}
\providecommand\dato[1]{[\,PENDIENTE: #1\,]}

% ---------- Piezas ----------
% \encabezado{Título}{*acento*}: logo + titular grande
\newcommand\encabezado[2]{%
  \includegraphics[width=58mm]{logo-claro}\par\vspace{6mm}
  {\titulos\fontsize{40}{42}\selectfont #1\par\color{azul}#2\par}\vspace{4mm}}
% \etiqueta{texto}: píldora verde con texto carbón (Space Mono)
\newcommand\etiqueta[1]{\tikz[baseline=(p.base)]\node[fill=verde,draw=carbon,line width=1.2pt,text=carbon,
  rounded corners=8pt,inner xsep=8pt,inner ysep=4pt,font=\ttfamily\bfseries\large,rotate=-1.5](p){\MakeUppercase{#1}};}
% caja sticker: \begin{caja}[color de fondo]{Título} … \end{caja}
\newtcolorbox{caja}[2][white]{enhanced,colback=#1,colframe=carbon,boxrule=1.2pt,arc=4mm,
  fonttitle=\titulos\Large,coltitle=carbon,colbacktitle=#1,title=#2,attach title to upper={\par\smallskip},
  left=5mm,right=5mm,top=4mm,bottom=4mm}
% \cta{Escríbenos por WhatsApp}{número}: bloque naranja con texto carbón (regla de contraste)
\newcommand\cta[2]{\begin{tcolorbox}[enhanced,colback=naranja,colframe=carbon,boxrule=1.2pt,arc=4mm,
  left=6mm,top=4mm,bottom=4mm]{\titulos\fontsize{24}{28}\selectfont #1}\par{\ttfamily\bfseries\fontsize{20}{24}\selectfont #2}\end{tcolorbox}}
% \icono{nombre}[alto]: cualquier ícono de biaani/kit-marca/latex/iconos (sin .pdf)
\NewDocumentCommand\icono{m O{9mm}}{\raisebox{-0.3\height}{\includegraphics[height=#2]{#1}}}
