// Copy the finished front page into make.fun's offline grader output directory.
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const image = join(here, 'entry.png');
const bytes = readFileSync(image);
const output = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
if (bytes.length < 33 || !bytes.subarray(0, 8).equals(Buffer.from([137, 80, 78, 71, 13, 10, 26, 10])) ||
    bytes.readUInt32BE(8) !== 13 || bytes.toString('ascii', 12, 16) !== 'IHDR') {
  throw new Error('entry.png must have a PNG signature and IHDR');
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (bytes.length > 1_048_576 || width < 1 || height < 1 || width > 1024 || height > 1024) {
  throw new Error('entry.png exceeds make.fun image limits');
}
mkdirSync(output, { recursive: true });
writeFileSync(join(output, 'entry.png'), bytes);
