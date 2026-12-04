#!/usr/bin/env node
// Preparación de una computadora nueva (tu MacBook, o una PC con las RTX).
// Uso: npm run preparar   (desde videos/hyperframes/)
//
// 1. Revisa Node.js y FFmpeg.
// 2. Descarga el submódulo biaani/ (repositorio central) si falta.
// 3. Bloquea el push desde biaani/ para no modificar el central por accidente.
// 4. Corre "hyperframes doctor" (revisa Chrome y dependencias del render).

import { spawnSync } from "node:child_process";
import { existsSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const RAIZ = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const REPO = resolve(RAIZ, "../..");
const correr = (cmd, args, opts = {}) => spawnSync(cmd, args, { encoding: "utf8", ...opts });
let problemas = 0;
const bien = (m) => console.log(`✓ ${m}`);
const mal = (m) => { problemas++; console.log(`✗ ${m}`); };

const mayor = Number(process.versions.node.split(".")[0]);
mayor >= 22 ? bien(`Node.js ${process.versions.node}`) : mal(`Node.js ${process.versions.node}: necesitas 22 o más nuevo (Mac: brew install node)`);

const ff = correr("ffmpeg", ["-version"]);
ff.status === 0 ? bien(ff.stdout.split("\n")[0]) : mal("FFmpeg no está instalado (Mac: brew install ffmpeg)");

if (!existsSync(resolve(REPO, "biaani/kit-marca"))) {
  console.log("… descargando el repositorio central (submódulo biaani/)");
  const r = correr("git", ["-C", REPO, "submodule", "update", "--init", "biaani"], { stdio: "inherit" });
  r.status === 0 ? bien("biaani/ descargado") : mal("No pude descargar biaani/. ¿Tienes acceso a github.com/biaani-oax/biaani?");
} else bien("biaani/ (repositorio central) presente");

if (existsSync(resolve(REPO, "biaani/.git"))) {
  correr("git", ["-C", resolve(REPO, "biaani"), "remote", "set-url", "--push", "origin", "NO-SE-SUBE-DESDE-MARKETING"]);
  bien("push bloqueado dentro de biaani/ (el central se edita en su propio repositorio)");
}

console.log("\n… hyperframes doctor");
correr("npx", ["--yes", "hyperframes@0.9.107", "doctor"], { cwd: RAIZ, stdio: "inherit", shell: process.platform === "win32" });

console.log(problemas ? `\n${problemas} cosa(s) por resolver arriba.` : "\nListo. Prueba: npm run dev -- 2026-12-que-hacemos-los-sabados");
