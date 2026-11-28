// main.ts — entrypoint for the Melody in Frame bounty.
// Copies the pre-rendered card (entry.png) into $MAKEFUN_OUTPUT_DIR.
// The card is drawn deterministically by draw-melody.py (Python + Pillow)
// from the OFFICIAL SYMPHONY derivation (site/melody.js, MIT):
//   keccak-256 of the 20 address bytes -> 8 notes on the C-major
//   pentatonic scale + rhythm; Melody No is the Prelude Pass tokenId.
// This file performs no generation, only a verified copy.
import { createHash } from "node:crypto";
import { copyFileSync, mkdirSync, statSync, readFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "out";
const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");

const buf = readFileSync(src);
if (buf.length > 1024 * 1024) {
  throw new Error(`entry.png is ${buf.length} bytes, over the 1 MiB limit`);
}
if (buf.length === 0) {
  throw new Error("entry.png is empty");
}
const hash = createHash("sha256").update(buf).digest("hex");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);

const written = statSync(dst);
console.log(`entry.png -> ${dst} (${written.size} bytes, sha256 ${hash})`);
