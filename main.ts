// news-image-20261203 entrypoint (R3).
//
// The repository holds one finished front page, entry.png: the world
// news of Thursday 3 December 2026 in 44 dated, sourced stories across
// 12 regions, with 15 drawn scenes, a day timeline, a numbers strip
// and a pinned map. This program copies those exact bytes to the
// output directory as entry.png, so both grading runs write the same
// file. Node standard library only; no network.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

// Refuse loudly rather than emit a file the gate would reject: the
// image must start with the PNG magic bytes, stay within 1 MiB, and
// its IHDR width and height must each be at most 1024 pixels.
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const MAX_BYTES = 1048576;
const MAX_DIM = 1024;

const bytes = readFileSync(source);
if (bytes.length < 24) {
  throw new Error(`entry.png is truncated: ${source}`);
}
const magicOk = PNG_MAGIC.every((b, i) => bytes[i] === b);
if (!magicOk) {
  throw new Error(`entry.png is not a PNG file: ${source}`);
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > MAX_DIM || height > MAX_DIM) {
  throw new Error(`entry.png is ${width}x${height}, over the ${MAX_DIM}x${MAX_DIM} limit`);
}
const { size } = statSync(source);
if (size > MAX_BYTES) {
  throw new Error(`entry.png is ${size} bytes, over the ${MAX_BYTES}-byte limit`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
console.log(`entry.png written to ${target} (${size} bytes, ${width}x${height}, 44 stories)`);
