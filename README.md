# Biaani · marketing

Aquí se **produce** la publicidad de Biaani. Los datos y la marca viven en el repositorio central
[`biaani-oax/biaani`](https://github.com/biaani-oax/biaani), incluido aquí como submódulo de solo lectura.

```
marketing/
├── biaani/              ← submódulo: repositorio central (marca, íconos, datos). No se edita aquí.
└── videos/
    └── hyperframes/     ← reels y videos cortos con HyperFrames → ver videos/hyperframes/README.md
```

## Empezar en una computadora nueva
```bash
git clone --recurse-submodules https://github.com/biaani-oax/marketing.git
```
```bash
cd marketing/videos/hyperframes && npm run preparar
```

## Regla general
- Los **datos** (precios, horarios, WhatsApp) se cambian en el central y se traen con `npm run marca` (desde `videos/hyperframes/`).
- Lo generado (MP4, PNG de render) se queda en tu computadora: no se sube.
- Cada área nueva de publicidad (posts, flyers, campañas) va en su propia carpeta con su README.
