// news-image-20261206 entry: "The World in One Page" — Sunday 6 December 2026.
//
// The program does one thing: it copies the committed entry.png (drawn by
// draw.py from the 6 Dec 2026 research spec) to the grader's output
// directory. It never draws, never fetches, never reads anything else, so
// both grader runs write the same bytes.
//
// Run outside the grader with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const entry = new URL("./entry.png", import.meta.url);

copyFileSync(entry, join(outDir, "entry.png"));

// The gate refuses pictures over 1 MiB or over 1024x1024. Check the committed
// file here so a local run reports it on stderr before anyone submits.
import { closeSync, fstatSync, openSync, readSync } from "node:fs";

const fd = openSync(entry, "r");
let size = 0;
let head = Buffer.alloc(0);
try {
  size = fstatSync(fd).size;
  head = Buffer.alloc(Math.min(size, 33));
  head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
} finally {
  closeSync(fd);
}

const problems = [];
if (size > 1048576) {
  problems.push(`entry.png is ${size} bytes (max 1048576)`);
}
const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng =
  head.length >= 24 &&
  pngSig.every((v, i) => head[i] === v) &&
  head.toString("ascii", 12, 16) === "IHDR";
if (!isPng) {
  problems.push("entry.png is not a PNG file");
} else {
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (width > 1024 || height > 1024) {
    problems.push(`entry.png is ${width}x${height} pixels (max 1024x1024)`);
  }
}
for (const p of problems) console.error(`main.ts: gate would refuse: ${p}`);
