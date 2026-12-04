// News-03 R3 entry program: validates the bundled front-page PNG and
// writes it to /output/entry.png. Deterministic: no network, no clock,
// no randomness. The image itself is produced by typeset.py (PIL).
// Runs under node22 (the grader executes `node /bot/main.ts`), so it
// uses node:fs APIs only.

import { chmod, mkdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";

const MAX_BYTES = 1024 * 1024; // 1 MiB
const MAX_DIM = 1024; // pixels per side
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const OUT_PATH = join(OUT_DIR, "entry.png");

function fail(message: string): never {
  console.error(`entry check failed: ${message}`);
  process.exit(1);
}

async function readEntryPng(): Promise<Uint8Array> {
  // Prefer the PNG sitting next to this module; fall back to the CWD.
  const candidates: Array<URL | string> = [
    new URL("./entry.png", import.meta.url),
    "entry.png",
  ];
  for (const candidate of candidates) {
    try {
      return await readFile(candidate);
    } catch {
      // try the next candidate
    }
  }
  fail("entry.png not found next to main.ts or in the working directory");
}

function checkPng(bytes: Uint8Array): { width: number; height: number } {
  if (bytes.length === 0) fail("entry.png is empty");
  if (bytes.length > MAX_BYTES) {
    fail(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
  }
  for (let i = 0; i < PNG_MAGIC.length; i++) {
    if (bytes[i] !== PNG_MAGIC[i]) fail("entry.png does not start with the PNG signature");
  }
  // IHDR is the first chunk: 8 magic + 4 length + 4 type, then width/height.
  if (bytes.length < 33) fail("entry.png is too short to hold an IHDR chunk");
  const view = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
  const ihdrType = String.fromCharCode(bytes[12], bytes[13], bytes[14], bytes[15]);
  if (ihdrType !== "IHDR") fail(`first PNG chunk is ${ihdrType}, expected IHDR`);
  const width = view.getUint32(16);
  const height = view.getUint32(20);
  if (width === 0 || height === 0) fail("entry.png declares a zero dimension");
  if (width > MAX_DIM || height > MAX_DIM) {
    fail(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
  }
  // A well-formed PNG ends with the 12-byte IEND chunk; a truncated file
  // would pass the header checks above but fail to render.
  const tail = bytes.subarray(bytes.length - 12);
  const iendType = String.fromCharCode(tail[4], tail[5], tail[6], tail[7]);
  if (iendType !== "IEND") fail("entry.png does not end with an IEND chunk (truncated?)");
  return { width, height };
}

async function main(): Promise<void> {
  const png = await readEntryPng();
  const { width, height } = checkPng(png);

  await mkdir(OUT_DIR, { recursive: true });
  await writeFile(OUT_PATH, png);
  await chmod(OUT_PATH, 0o644);

  // Read the output back and re-run the same checks, so a short write or a
  // wrong path can never report success.
  const written = await readFile(OUT_PATH);
  if (written.length !== png.length) {
    fail(`output is ${written.length} bytes, expected ${png.length}`);
  }
  checkPng(written);

  console.log(
    `wrote ${OUT_PATH} (${width}x${height}, ${png.length} bytes)`,
  );
}

await main();
