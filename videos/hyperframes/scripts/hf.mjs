#!/usr/bin/env node
// Biaani · producción de videos HyperFrames
//
// Un video es una carpeta en proyectos/<slug>/ con:
//   video.json        ← LO QUE EDITAS: escenas, textos, duraciones, audio
//   guion.md          ← el guion en palabras (para ti y para Claude)
//   assets/           ← imágenes o audio solo de ese video
//   escenas-propias/  ← (opcional) escenas hechas solo para ese video
// Todo lo demás de esa carpeta (index.html, compositions/, kit/, renders/) lo GENERA
// este script y no se sube a git.
//
// Uso (desde videos/hyperframes/, con npm):
//   npm run nuevo -- <tipo> <slug>      crea proyectos/<slug>/ desde tipos/<tipo>.json
//   npm run armar -- <slug>             genera el proyecto HyperFrames desde video.json
//   npm run dev -- <slug>               arma + abre la vista previa (Studio)
//   npm run check -- <slug>             arma + revisa (textos, contraste, zona segura)
//   npm run fotos -- <slug> [1,5,9]     arma + guarda cuadros PNG en esos segundos
//   npm run render -- <slug> [--gpu]    arma + MP4 en proyectos/<slug>/renders/
//   npm run escenas                     lista las escenas y sus variables
//   npm run lista                       lista tipos y proyectos

import { spawnSync } from "node:child_process";
import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const HF_VERSION = "0.9.107"; // versión fija de HyperFrames: el mismo video se re-renderiza igual
const RAIZ = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const CENTRAL = resolve(RAIZ, "../../biaani"); // submódulo: repositorio central (solo lectura)
const KIT_MARCA = join(CENTRAL, "kit-marca");
const BIBLIOTECA = join(RAIZ, "biblioteca");
const PROYECTOS = join(RAIZ, "proyectos");
const TIPOS = join(RAIZ, "tipos");

const FORMATOS = {
  vertical: { ancho: 1080, alto: 1920 }, // reel, historia, estado
  cuadrado: { ancho: 1080, alto: 1080 },
  feed: { ancho: 1080, alto: 1350 },
  horizontal: { ancho: 1920, alto: 1080 },
};

// ───────────────────────── utilidades ─────────────────────────
const leer = (ruta) => readFileSync(ruta, "utf8");
const json = (ruta) => {
  try { return JSON.parse(leer(ruta)); }
  catch (e) { fallar(`${ruta} no es JSON válido: ${e.message}`); }
};
function fallar(msg) { console.error(`\n✗ ${msg}\n`); process.exit(1); }
const aviso = (msg) => console.warn(`⚠ ${msg}`);
const atributo = (obj) => JSON.stringify(obj).replace(/&/g, "&amp;").replace(/'/g, "&#39;");

function revisarCentral() {
  if (!existsSync(join(KIT_MARCA, "marca/tokens.css")))
    fallar("No encuentro el repositorio central en biaani/. Corre primero: npm run preparar");
}

function carpetaProyecto(slug) {
  if (!slug) fallar("Falta el nombre del proyecto. Ejemplo: npm run dev -- 2026-12-que-hacemos-los-sabados");
  const dir = join(PROYECTOS, slug);
  if (!existsSync(join(dir, "video.json"))) fallar(`No existe proyectos/${slug}/video.json  (ver: npm run lista)`);
  return dir;
}

// ─────────────── datos de la academia (del repositorio central) ───────────────
// Nunca se copian a mano: se leen de base-conocimiento/01_info_general.md en cada armado.
function datosAcademia() {
  const ruta = join(CENTRAL, "base-conocimiento/01_info_general.md");
  const texto = existsSync(ruta) ? leer(ruta) : "";
  const fila = (nombre) => {
    const m = texto.match(new RegExp(`^\\|\\s*${nombre}\\s*\\|\\s*([^|]+?)\\s*\\|`, "m"));
    return m ? m[1].trim() : `[ PENDIENTE: ${nombre} ]`;
  };
  return {
    whatsapp: fila("WhatsApp").replace(/\s*\(.*\)\s*$/, ""),
    instagram: fila("Instagram"),
    facebook: fila("Facebook"),
    direccion: fila("Dirección"),
  };
}

function rellenar(valor, datos) {
  if (typeof valor !== "string") return valor;
  return valor.replace(/\{\{\s*(\w+)\s*\}\}/g, (_, k) => (k in datos ? datos[k] : `[ PENDIENTE: ${k} ]`));
}

// ─────────────── íconos y logo → kit/marca.js ───────────────
// Cada SVG con <style> propio se aísla con una clase, para que sus reglas no pinten a otros.
function aislarSvg(svg, clase) {
  let s = svg.replace(/<\?xml.*?\?>/s, "").replace(/<!--.*?-->/gs, "").trim();
  // solo en la etiqueta <svg> de afuera: quitamos width/height fijos y ponemos la clase
  s = s.replace(/<svg\b[^>]*>/, (tag) => tag.replace(/\s(width|height)="[^"]*"/g, "").replace("<svg", `<svg class="${clase}"`));
  s = s.replace(/\sid="[^"]*"/g, ""); // los ids deben ser únicos en el video; los quitamos
  s = s.replace(/<style>(.*?)<\/style>/gs, (_, css) =>
    "<style>" + css.replace(/(^|})\s*([^{}]+)\{/g, (_m, cierre, sel) =>
      `${cierre} ${sel.split(",").map((x) => `.${clase} ${x.trim()}`).join(",")}{`) + "</style>");
  return s;
}

function generarMarcaJs(datos) {
  const iconos = {};
  const base = join(KIT_MARCA, "iconos/svg-oscuro");
  for (const cat of readdirSync(base)) {
    for (const archivo of readdirSync(join(base, cat))) {
      if (!archivo.endsWith(".svg")) continue;
      const nombre = `${cat}/${archivo.slice(0, -4)}`;
      iconos[nombre] = aislarSvg(leer(join(base, cat, archivo)), `ico-${cat}-${archivo.slice(0, -4)}`);
    }
  }
  const logo = {
    oscuro: aislarSvg(leer(join(KIT_MARCA, "logo/biaani-logo-oscuro.svg")), "logo-oscuro"),
    claro: aislarSvg(leer(join(KIT_MARCA, "logo/biaani-logo-claro.svg")), "logo-claro"),
    isotipo: aislarSvg(leer(join(KIT_MARCA, "logo/biaani-isotipo.svg")), "logo-isotipo"),
  };
  return `// GENERADO por scripts/hf.mjs desde el repositorio central. No lo edites.
window.BIAANI = {
  datos: ${JSON.stringify(datos)},
  iconos: ${JSON.stringify(iconos)},
  logo: ${JSON.stringify(logo)},
  icono(nombre) {
    if (!nombre) return "";
    const svg = this.iconos[nombre] || this.iconos[Object.keys(this.iconos).find((k) => k.endsWith("/" + nombre))];
    return svg || '<b style="color:#FF7F53;font:700 28px monospace">[ícono ' + nombre + '?]</b>';
  },
  // *palabra* → resaltada con la clase "acento"
  texto(el, valor) {
    el.textContent = "";
    String(valor || "").split(/(\\*[^*]+\\*)/).forEach((parte) => {
      if (/^\\*[^*]+\\*$/.test(parte)) {
        const s = document.createElement("span"); s.className = "acento"; s.textContent = parte.slice(1, -1); el.appendChild(s);
      } else if (parte) el.appendChild(document.createTextNode(parte));
    });
  },
};
`;
}

// ─────────────── escenas ───────────────
function rutaEscena(nombre, dirProyecto) {
  if (nombre.startsWith("propia:")) return join(dirProyecto, "escenas-propias", nombre.slice(7) + ".html");
  return join(BIBLIOTECA, "escenas", nombre + ".html");
}

function variablesDeEscena(html) {
  const m = html.match(/data-composition-variables='([^']*)'/);
  if (!m) return [];
  try { return JSON.parse(m[1].replace(/&#39;/g, "'").replace(/&amp;/g, "&")); } catch { return []; }
}

// ─────────────── armar ───────────────
function armar(slug) {
  revisarCentral();
  const dir = carpetaProyecto(slug);
  const video = json(join(dir, "video.json"));
  const formato = FORMATOS[video.formato || "vertical"] || fallar(`formato desconocido: ${video.formato}`);
  const datos = datosAcademia();

  // 1. kit/: copia de la marca (HyperFrames no lee archivos fuera de la carpeta del video)
  const kit = join(dir, "kit");
  rmSync(kit, { recursive: true, force: true });
  mkdirSync(kit, { recursive: true });
  const tokens = leer(join(KIT_MARCA, "marca/tokens.css")).replace(/^\s*--fuente-[\w-]+:.*\n/gm, "");
  writeFileSync(join(kit, "tokens.css"), tokens);
  cpSync(join(BIBLIOTECA, "fuentes.css"), join(kit, "fuentes.css"));
  cpSync(join(BIBLIOTECA, "fuentes"), join(kit, "fuentes"), { recursive: true });
  cpSync(join(BIBLIOTECA, "vendor/gsap.min.js"), join(kit, "gsap.min.js"));
  cpSync(join(BIBLIOTECA, "imagenes"), join(kit, "imagenes"), { recursive: true });
  cpSync(join(BIBLIOTECA, "audio"), join(kit, "audio"), { recursive: true });
  writeFileSync(join(kit, "marca.js"), generarMarcaJs(datos));
  writeFileSync(join(kit, "LEEME.txt"), "Generado por scripts/hf.mjs. No lo edites: se borra en cada armado.\n");

  // 2. escenas: cada una se copia con su propio id (HyperFrames pide ids únicos por montaje)
  const comps = join(dir, "compositions");
  rmSync(comps, { recursive: true, force: true });
  mkdirSync(comps, { recursive: true });

  const escenas = video.escenas || fallar("video.json no tiene \"escenas\"");
  let reloj = 0;
  const montajes = [];
  const ids = new Set();
  for (const e of escenas.filter((x) => x.capa !== "fondo")) {
    e._inicio = e.inicio ?? reloj;
    e._duracion = e.duracion ?? fallar(`la escena "${e.id}" no tiene duracion`);
    reloj = e._inicio + e._duracion;
  }
  const total = video.duracion ?? reloj;
  for (const e of escenas.filter((x) => x.capa === "fondo")) { e._inicio = 0; e._duracion = total; }

  escenas.forEach((e, i) => {
    if (!e.id || !/^[a-z][a-z0-9-]*$/.test(e.id)) fallar(`escena ${i + 1}: "id" en minúsculas con guiones, ej. "area-1"`);
    if (ids.has(e.id)) fallar(`id repetido: ${e.id}`);
    ids.add(e.id);
    const ruta = rutaEscena(e.escena, dir);
    if (!existsSync(ruta)) fallar(`la escena "${e.escena}" no existe (${ruta}). Ver: npm run escenas`);
    let html = leer(ruta).replaceAll("__ID__", e.id);
    const declaradas = variablesDeEscena(html).map((v) => v.id);
    const valores = { duracion: e._duracion };
    for (const [k, v] of Object.entries(e.valores || {})) {
      if (!declaradas.includes(k)) aviso(`${e.id}: la escena "${e.escena}" no tiene la variable "${k}" (tiene: ${declaradas.join(", ")})`);
      valores[k] = rellenar(v, datos);
    }
    writeFileSync(join(comps, `${e.id}.html`), html);
    montajes.push(
      `      <div id="${e.id}" class="clip" data-composition-id="${e.id}" data-composition-src="compositions/${e.id}.html"\n` +
      `           data-start="${e._inicio}" data-duration="${e._duracion}" data-track-index="${e.capa === "fondo" ? 0 : 1}"\n` +
      `           data-width="${formato.ancho}" data-height="${formato.alto}" style="z-index:${e.capa === "fondo" ? 0 : 10 + i}"\n` +
      `           data-variable-values='${atributo(valores)}'></div>`);
  });

  const audios = (video.audio || []).map((a, i) => {
    const src = a.archivo.startsWith("biblioteca/") ? "kit/" + a.archivo.slice("biblioteca/".length) : a.archivo;
    if (!existsSync(join(dir, src))) aviso(`audio no encontrado: ${a.archivo}`);
    return `      <audio id="audio-${i + 1}" class="clip" src="${src}" data-start="${a.inicio ?? 0}"` +
      `${a.duracion ? ` data-duration="${a.duracion}"` : ""} data-volume="${a.volumen ?? 1}" data-track-index="${2 + i}"></audio>`;
  });

  const index = `<!doctype html>
<!-- GENERADO por scripts/hf.mjs desde video.json — NO EDITES ESTE ARCHIVO: se reescribe en cada armado.
     Para cambiar textos, duraciones o escenas: proyectos/${slug}/video.json -->
<html lang="es" data-resolution="${video.formato || "vertical"}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=${formato.ancho}, height=${formato.alto}" />
    <title>${(video.titulo || slug).replace(/</g, "&lt;")}</title>
    <link rel="stylesheet" href="kit/tokens.css" />
    <link rel="stylesheet" href="kit/fuentes.css" />
    <script src="kit/gsap.min.js"></script>
    <script src="kit/marca.js"></script>
    <style>
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: ${formato.ancho}px; height: ${formato.alto}px; overflow: hidden; background: var(--fondo); color: var(--texto); font-family: var(--fuente-texto); }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; }
    </style>
  </head>
  <body data-modo="${video.modo || "oscuro"}">
    <div id="root" data-composition-id="main" data-start="0" data-duration="${total}" data-width="${formato.ancho}" data-height="${formato.alto}">
${montajes.join("\n")}
${audios.join("\n")}
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = gsap.timeline({ paused: true });
    </script>
  </body>
</html>
`;
  writeFileSync(join(dir, "index.html"), index);
  writeFileSync(join(dir, "meta.json"), JSON.stringify({ id: slug, name: video.titulo || slug }, null, 2) + "\n");
  writeFileSync(join(dir, "hyperframes.json"), JSON.stringify({
    $schema: "https://hyperframes.heygen.com/schema/hyperframes.json",
    paths: { blocks: "compositions", components: "compositions/components", assets: "assets" },
    media: { autoProxy: true },
  }, null, 2) + "\n");
  console.log(`✓ armado proyectos/${slug}/  (${escenas.length} escenas, ${total} s, ${formato.ancho}×${formato.alto})`);
  return dir;
}

// ─────────────── HyperFrames ───────────────
function hyperframes(dir, args) {
  const r = spawnSync("npx", ["--yes", `hyperframes@${HF_VERSION}`, ...args], { cwd: dir, stdio: "inherit", shell: process.platform === "win32" });
  process.exit(r.status ?? 1);
}

// ─────────────── nuevo / listas ───────────────
function nuevo(tipo, slug) {
  if (!tipo || !slug) fallar("Uso: npm run nuevo -- <tipo> <slug>   ej. npm run nuevo -- promo 2027-01-taller-enero");
  if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(slug)) fallar("El slug va en minúsculas y con guiones, ej. 2027-01-taller-enero");
  const plantilla = join(TIPOS, `${tipo}.json`);
  if (!existsSync(plantilla)) fallar(`No existe el tipo "${tipo}". Tipos: ${listaTipos().join(", ")}`);
  const dir = join(PROYECTOS, slug);
  if (existsSync(dir)) fallar(`Ya existe proyectos/${slug}/`);
  mkdirSync(join(dir, "assets"), { recursive: true });
  const video = json(plantilla);
  delete video.descripcion_tipo;
  video.titulo = slug;
  writeFileSync(join(dir, "video.json"), JSON.stringify(video, null, 2) + "\n");
  writeFileSync(join(dir, "guion.md"), `# ${slug}\n\nTipo: ${tipo}\n\n## Idea\n\n## Escenas\n\n## Voz (escrita como suena: Biáni, Oajáca, guatsáp)\n\n## Notas\n`);
  writeFileSync(join(dir, "assets/.gitkeep"), "");
  console.log(`✓ creado proyectos/${slug}/ desde tipos/${tipo}.json\n  1) edita proyectos/${slug}/video.json\n  2) npm run dev -- ${slug}`);
}

const listaTipos = () => readdirSync(TIPOS).filter((f) => f.endsWith(".json")).map((f) => f.slice(0, -5));

function lista() {
  console.log("TIPOS (npm run nuevo -- <tipo> <slug>)");
  for (const t of listaTipos()) console.log(`  ${t.padEnd(12)} ${json(join(TIPOS, t + ".json")).descripcion_tipo || ""}`);
  console.log("\nPROYECTOS (npm run dev -- <slug>)");
  for (const p of readdirSync(PROYECTOS).filter((p) => existsSync(join(PROYECTOS, p, "video.json"))).sort())
    console.log(`  ${p}`);
}

function escenas() {
  for (const f of readdirSync(join(BIBLIOTECA, "escenas")).filter((f) => f.endsWith(".html")).sort()) {
    const html = leer(join(BIBLIOTECA, "escenas", f));
    const desc = (html.match(/<!--\s*ESCENA:\s*(.*?)-->/s) || [])[1]?.trim().split("\n")[0] || "";
    console.log(`\n${desc}`);
    for (const v of variablesDeEscena(html))
      console.log(`   ${v.id.padEnd(12)} ${String(v.type).padEnd(7)} ${v.label}${v.options ? "  [" + v.options.map((o) => o.value).join("|") + "]" : ""}  (por defecto: ${JSON.stringify(v.default)})`);
  }
}

// ─────────────── main ───────────────
const [orden, slug, ...resto] = process.argv.slice(2);
switch (orden) {
  case "nuevo": nuevo(slug, resto[0]); break;
  case "armar": armar(slug); break;
  case "dev": hyperframes(armar(slug), ["preview", ...resto]); break;
  case "check": hyperframes(armar(slug), ["check", ...resto]); break;
  case "fotos": hyperframes(armar(slug), ["snapshot", "--at", resto[0] || "1,4,8,12", ...resto.slice(1)]); break;
  case "render": hyperframes(armar(slug), ["render", "--output", `renders/${slug}.mp4`, ...resto]); break;
  case "lista": lista(); break;
  case "escenas": escenas(); break;
  default:
    console.log(leer(fileURLToPath(import.meta.url)).split("\n").filter((l) => l.startsWith("//")).slice(0, 22).join("\n").replace(/^\/\/ ?/gm, ""));
}
