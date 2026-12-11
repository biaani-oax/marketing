# Web

| Qué | Dónde |
|---|---|
| Página de inicio de Biaani (HTML + CSS, sin build) | submódulo [`../webpage/sitio/`](../webpage/sitio/) — repositorio `biaani-oax/webpage` |
| Página tipo Linktree para la bio de redes | `../biaani/kit-marca/web/enlaces/index.html` (se genera con `scripts/pagina_enlaces.py`) |
| QR hacia la página de enlaces | `../biaani/kit-marca/fisico/qr/qr-enlaces-biaani.svg` · guía: `../biaani/planes-y-guias/guia-qr.md` |

Ver la página en tu computadora: `cd webpage/sitio && python3 -m http.server 8000` y abre http://localhost:8000.
Los cambios a la página se hacen en `biaani-oax/webpage`, no aquí. Luego: `git submodule update --remote webpage`.

⚠ En `01_info_general.md` el sitio web dice "No disponible por ahora". Cuando se publique, cámbialo allá.
