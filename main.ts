// news-image-20261203 entrypoint (R2).
//
// The repository ships one finished front page, entry.png, which sums up
// the world news of Thursday 3 December 2026 in 32 dated, sourced
// stories across 12 regions. This program copies those exact bytes to
// the output directory as entry.png, so every run writes the same file.
// No network, no dependencies: Node standard library only.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

// Fail loudly rather than write a file the gate would refuse: the image
// must be a PNG (checked by magic bytes) of at most 1 MiB, and its IHDR
// width and height must each be at most 1024 pixels.
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1048576;
const MAX_DIM = 1024;

const bytes = readFileSync(source);
if (!bytes.subarray(0, PNG_MAGIC.length).equals(PNG_MAGIC)) {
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
console.log(`entry.png written to ${target} (${size} bytes, ${width}x${height}, 32 stories)`);
