# Typst

Documentos con mucho texto o cuentas (trípticos, hoja membretada, recibos, cotizaciones, reconocimientos).
Typst se edita como texto en VS Code y compila a PDF al instante. Los machotes están en `machotes/impresos/`.

```
biaani.typ    estilo compartido: colores, fuentes, logo, íconos, cajas, CTA, tablas, tríptico, #dato(), #pend()
datos.typ     GENERADO: datos del central (python herramientas/datos.py --typst). No se edita a mano.
compilar.py   regenera datos.typ y compila todo a PDF
```

## Instalar (una vez)
1. VS Code → extensión **Tinymist Typst** (vista previa en vivo y exportar PDF).
2. Fuentes Nunito, Space Mono y Montserrat (ver `marca/tipografias.md`).
3. Opcional, para `compilar.py`: `brew install typst`.

Abre la carpeta **`marketing/` completa** en VS Code: las rutas que empiezan con `/` (`/biaani/kit-marca/…`)
son desde ahí. En terminal: `typst compile --root . machotes/impresos/tripticos/triptico-academia.typ`.

## Lo básico
```typst
#import "/impresos/typst/biaani.typ": *
#dato("whatsapp")              // dato del central; si falta sale [pendiente: whatsapp] en rojo
#pend("fecha")                 // [pendiente: fecha] en rojo
#acento[palabra]               // en azul
#caja(relleno: verde-tinte)[…] // caja tipo sticker
#cta("Escríbenos por WhatsApp", dato("whatsapp"))
#icono("fisica/atomo", tam: 1cm)
```
Ojo: en Typst el signo `$` abre fórmulas. Escribe precios fijos como `\$300` (mejor: usa `#dato(...)`).
