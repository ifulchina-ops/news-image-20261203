// news-image-20261203 entry (Node 22, standard library only).
// The entry image is entry.png beside this file: a drawn front page summing up
// Thursday 3 December 2026 world news. The program validates the PNG header
// and size limits, then copies the image to /output/entry.png. The judge sees
// exactly the bytes copied. Runs twice with identical output (pure copy).
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const MAX_BYTES = 1048576;
const MAX_W = 1024;
const MAX_H = 1024;

const png = readFileSync(src);
const head = png.subarray(0, 33);
// A whole PNG ends with the IEND chunk; a truncated file would fail the gate.
const iend = [0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4e, 0x44, 0xae, 0x42, 0x60, 0x82];
const tail = png.subarray(png.length - iend.length);
if (png.length < iend.length || !iend.every((v, i) => tail[i] === v)) {
  console.error('entry.png: missing IEND tail — not a whole PNG');
  process.exit(1);
}
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = head.length >= 24 && pngMagic.every((v, i) => head[i] === v)
  && String.fromCharCode(...head.subarray(12, 16)) === 'IHDR';
if (!isPng) {
  console.error('entry.png: not a PNG with a readable IHDR');
  process.exit(1);
}
const u32 = (at: number): number => ((head[at]! << 24) | (head[at + 1]! << 16) | (head[at + 2]! << 8) | head[at + 3]!) >>> 0;
const width = u32(16);
const height = u32(20);
const bytes = statSync(src).size;
if (width > MAX_W || height > MAX_H || width < 1 || height < 1) {
  console.error(`entry.png: ${width}x${height} pixels is past the ${MAX_W}x${MAX_H} gate`);
  process.exit(1);
}
if (bytes > MAX_BYTES) {
  console.error(`entry.png: ${bytes} bytes is past the ${MAX_BYTES}-byte gate`);
  process.exit(1);
}

copyFileSync(src, join(outDir, 'entry.png'));
console.log(`copied entry.png (${bytes} bytes, ${width}x${height}) to ${outDir}/entry.png`);
